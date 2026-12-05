-- Ray Saber : insérer / retirer la cellule du sabre (actions avec une barre de progression).
--
-- Même schéma que les actions du jeu en Build 42 (ex. ISConnectCarBatteryToChargerAction) :
--   start / update / perform : chez le joueur (animation, son) ;
--   complete : là où le jeu décide (en solo, ou sur le serveur en multijoueur), qui modifie les
--   objets puis prévient les clients (sendAddItemToContainer ; la charge, au seul porteur : PSB.sendCharge).
-- Le sabre et la cellule doivent être dans l'inventaire principal (le menu les y met d'abord).

require "TimedActions/ISBaseTimedAction"
require "TimedActions/ISConnectCarBatteryToChargerAction"
require "PlasmaSaber/PSB_Core"

local function findItem(character, item)
    if not item then return nil end
    local inv = character:getInventory()
    if isClient() or isServer() then
        return inv:getItemById(item:getID())
    end
    if inv:contains(item) then return item end
    return nil
end

-- ---------------------------------------------------------------- insérer

PSB_InsertCellAction = ISBaseTimedAction:derive("PSB_InsertCellAction")

function PSB_InsertCellAction:isValid()
    local saber = findItem(self.character, self.saber)
    return saber ~= nil and findItem(self.character, self.cell) ~= nil and not PlasmaSaber.hasCell(saber)
end

function PSB_InsertCellAction:start()
    self.saber:setJobType(getText("ContextMenu_PSB_InsertCell"))
    self.saber:setJobDelta(0.0)
    self:setActionAnim(CharacterActionAnims.Craft)
end

function PSB_InsertCellAction:update()
    self.saber:setJobDelta(self:getJobDelta())
end

function PSB_InsertCellAction:stop()
    self.saber:setJobDelta(0.0)
    ISBaseTimedAction.stop(self)
end

function PSB_InsertCellAction:perform()
    self.saber:setJobDelta(0.0)
    self.character:playSound("PSB_CellIn")
    ISBaseTimedAction.perform(self)
end

function PSB_InsertCellAction:complete()
    local saber = findItem(self.character, self.saber)
    local cell = findItem(self.character, self.cell)
    if not saber or not cell or PlasmaSaber.hasCell(saber) then return false end
    PlasmaSaber.settleGround(self.character, saber)   -- efface une heure de pose restée (rien à retirer sans cellule)
    local inv = self.character:getInventory()
    saber:getModData().PSB_cell = { type = cell:getFullType(), charge = PlasmaSaber.cellCharge(cell) }
    inv:Remove(cell)
    sendRemoveItemFromContainer(inv, cell)
    PlasmaSaber.sendCharge(self.character, saber)   -- au porteur seulement (0.2.6)
    PlasmaSaber.log("cell in, charge " .. PlasmaSaber.percent(PlasmaSaber.getCharge(saber)) .. "%")
    return true
end

function PSB_InsertCellAction:getDuration()
    if self.character:isTimedActionInstant() then return 1 end
    return 60
end

function PSB_InsertCellAction:new(character, saber, cell)
    local o = ISBaseTimedAction.new(self, character)
    o.saber = saber
    o.cell = cell
    o.stopOnWalk = false
    o.stopOnRun = true
    o.maxTime = o:getDuration()
    return o
end

-- ---------------------------------------------------------------- retirer

PSB_RemoveCellAction = ISBaseTimedAction:derive("PSB_RemoveCellAction")

function PSB_RemoveCellAction:isValid()
    local saber = findItem(self.character, self.saber)
    return saber ~= nil and PlasmaSaber.hasCell(saber)
end

function PSB_RemoveCellAction:start()
    self.saber:setJobType(getText("ContextMenu_PSB_RemoveCell"))
    self.saber:setJobDelta(0.0)
    self:setActionAnim(CharacterActionAnims.Craft)
end

function PSB_RemoveCellAction:update()
    self.saber:setJobDelta(self:getJobDelta())
end

function PSB_RemoveCellAction:stop()
    self.saber:setJobDelta(0.0)
    ISBaseTimedAction.stop(self)
end

function PSB_RemoveCellAction:perform()
    self.saber:setJobDelta(0.0)
    self.character:playSound("PSB_CellOut")
    ISBaseTimedAction.perform(self)
end

function PSB_RemoveCellAction:complete()
    local saber = findItem(self.character, self.saber)
    if not saber or not PlasmaSaber.hasCell(saber) then return false end
    -- ramassé après avoir été posé allumé : d'abord la charge usée au sol (sinon on la récupérerait en
    -- retirant la cellule avant le passage de la minute)
    PlasmaSaber.settleGround(self.character, saber)
    local data = PlasmaSaber.getCell(saber)
    if saber:isActivated() then
        PlasmaSaber.setLit(self.character, saber, false, false, "cell removed")
    end
    local cell = instanceItem(data.type or PlasmaSaber.CELL)
    local charge = math.max(0, math.min(1, tonumber(data.charge) or 0))
    if cell then
        cell:setCurrentUsesFloat(charge)
        PlasmaSaber.markCell(cell)
        local inv = self.character:getInventory()
        inv:AddItem(cell)
        sendAddItemToContainer(inv, cell)
    end
    saber:getModData().PSB_cell = nil
    PlasmaSaber.sendCharge(self.character, saber)   -- au porteur seulement (0.2.6)
    PlasmaSaber.log("cell out, charge " .. PlasmaSaber.percent(charge) .. "%")
    return true
end

function PSB_RemoveCellAction:getDuration()
    if self.character:isTimedActionInstant() then return 1 end
    return 50
end

function PSB_RemoveCellAction:new(character, saber)
    local o = ISBaseTimedAction.new(self, character)
    o.saber = saber
    o.stopOnWalk = false
    o.stopOnRun = true
    o.maxTime = o:getDuration()
    return o
end

-- ---------------------------------------------------------------- chargeur du jeu
-- Une cellule d'avant la 0.1.6 branchée sur le chargeur : on la convertit d'abord, sinon elle
-- repartirait de presque 0 %. Puis on la marque : une cellule branchée depuis la 0.1.6 n'est jamais
-- prise pour une ancienne quand sa case est rechargée (PSB_Core.lua, LoadGridsquare).
-- On enveloppe l'action du jeu (ISConnectCarBatteryToChargerAction) sans rien changer d'autre :
-- complete() est appelé là où le jeu décide (solo ou serveur).
local vanillaConnectComplete = ISConnectCarBatteryToChargerAction.complete

function ISConnectCarBatteryToChargerAction:complete()
    local battery = self.battery
    if battery and battery:getFullType() == PlasmaSaber.CELL and self.charger and not self.charger:getBattery() then
        PlasmaSaber.convertOldCell(battery)
        PlasmaSaber.markCell(battery)
        PlasmaSaber.log("cell on charger, charge " .. PlasmaSaber.percent(battery:getCurrentUsesFloat()) .. "%")
    end
    return vanillaConnectComplete(self)
end
