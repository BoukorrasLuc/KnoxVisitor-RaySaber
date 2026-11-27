-- Plasma Saber : tout ce qui se passe chez le joueur.
--
-- 1. Allumer / éteindre :
--    - le menu « Allumer / Éteindre » du jeu (clic droit sur le sabre tenu en main) ;
--    - une touche du clavier, réglable dans Options > Mods > Sabre à plasma (par défaut : la touche
--      à droite de M sur un clavier AZERTY, celle de l'apostrophe en QWERTY).
--    Sans cellule chargée, la lame ne s'allume pas (grésillement + message).
-- 2. Clic droit sur le sabre : insérer une cellule (choix parmi celles de l'inventaire, avec leur
--    charge) ou retirer la cellule (avec sa charge).
-- 3. Surveillance (quelques fois par seconde) : modèle 3D et dégâts à jour, extinction quand la
--    cellule est vide ou quand le sabre quitte les mains, bourdonnement de la lame, messages
--    « cellule faible » / « cellule épuisée ».

require "PlasmaSaber/PSB_Core"
require "TimedActions/PlasmaSaber/PSB_CellActions"
require "ISUI/ISInventoryPaneContextMenu"
require "PZAPI/ModOptions"

local PSB = PlasmaSaber

local function halo(player, key, good, extra)
    local text = getText(key) .. (extra or "")
    if good then
        HaloTextHelper.addGoodText(player, text)
    else
        HaloTextHelper.addBadText(player, text)
    end
end

-- ---------------------------------------------------------------- allumer / éteindre

function PSB.toggle(player, saber)
    if saber:isActivated() then
        PSB.setLit(player, saber, false, true, "player")
        return
    end
    if not player:isHandItem(saber) then
        PSB.log("ignite refused: not in hand")
        halo(player, "IGUI_PSB_NotInHand", false)
        return
    end
    if not PSB.hasCell(saber) then
        PSB.log("ignite refused: no cell")
        player:playSound("PSB_Fizzle")
        halo(player, "IGUI_PSB_NoCell", false)
        return
    end
    local charge = PSB.getCharge(saber)
    if charge <= 0 then
        PSB.log("ignite refused: cell empty")
        player:playSound("PSB_Fizzle")
        halo(player, "IGUI_PSB_EmptyCell", false)
        return
    end
    PSB.setLit(player, saber, true, true, "player")
    halo(player, "IGUI_PSB_Charge", true, " " .. PSB.percent(charge) .. " %")
    if player:isInvisible() then
        PSB.log("note: player invisible, the game mutes the character's sounds (debug cheat)")
    end
end

-- Le menu « Allumer / Éteindre » du jeu appelle cette fonction pour tout objet allumable :
-- pour le sabre, on passe par nos vérifications (cellule, charge).
local vanillaActivate = ISInventoryPaneContextMenu.onActivateItem
ISInventoryPaneContextMenu.onActivateItem = function(light, player)
    if PSB.isSaber(light) then
        return PSB.toggle(getSpecificPlayer(player), light)
    end
    return vanillaActivate(light, player)
end

-- Touche du clavier (joueur 1).
local options = PZAPI.ModOptions:create("PlasmaSaber", getText("UI_PSB_ModOptions"))
PSB.keyToggle = options:addKeyBind("toggle", getText("UI_PSB_KeyToggle"), Keyboard.KEY_APOSTROPHE, getText("UI_PSB_KeyToggle_tooltip"))

local function onKeyPressed(key)
    if not PSB.keyToggle or key ~= PSB.keyToggle:getValue() or key == 0 then return end
    local player = getSpecificPlayer(0)
    if not player or player:isDead() or player:isAsleep() then return end
    local saber = PSB.handSabers(player)[1]
    PSB.log("toggle key pressed, saber in hand: " .. tostring(saber ~= nil))
    if saber then PSB.toggle(player, saber) end
end

-- ---------------------------------------------------------------- menu clic droit

local function onInsert(player, saber, cell)
    ISInventoryPaneContextMenu.transferIfNeeded(player, saber)
    ISInventoryPaneContextMenu.transferIfNeeded(player, cell)
    ISTimedActionQueue.add(PSB_InsertCellAction:new(player, saber, cell))
end

local function onRemove(player, saber)
    ISInventoryPaneContextMenu.transferIfNeeded(player, saber)
    ISTimedActionQueue.add(PSB_RemoveCellAction:new(player, saber))
end

local function onFillInventoryMenu(playerNum, context, items)
    local player = getSpecificPlayer(playerNum)
    local saber
    for _, entry in ipairs(items) do
        local item = entry
        if type(entry) == "table" and entry.items then item = entry.items[1] end
        if PSB.isSaber(item) then saber = item break end
    end
    if not saber or not saber:isInPlayerInventory() then return end

    if PSB.hasCell(saber) then
        local label = getText("ContextMenu_PSB_RemoveCell") .. " (" .. PSB.percent(PSB.getCharge(saber)) .. " %)"
        local opt = context:addOption(label, player, onRemove, saber)
        opt.iconTexture = getTexture("Item_PSB_SaberCell")
        return
    end

    local cells = player:getInventory():getAllTypeRecurse(PSB.CELL)
    local opt = context:addOption(getText("ContextMenu_PSB_InsertCell"))
    opt.iconTexture = getTexture("Item_PSB_SaberCell")
    if cells:isEmpty() then
        opt.notAvailable = true
        local tip = ISInventoryPaneContextMenu.addToolTip()
        tip.description = getText("Tooltip_PSB_NeedCell")
        opt.toolTip = tip
        return
    end
    local sub = ISContextMenu:getNew(context)
    context:addSubMenu(opt, sub)
    for i = 0, cells:size() - 1 do
        local cell = cells:get(i)
        local label = cell:getDisplayName() .. " (" .. PSB.percent(cell:getCurrentUsesFloat()) .. " %)"
        local o = sub:addOption(label, player, onInsert, saber, cell)
        o.itemForTexture = cell
    end
end

-- ---------------------------------------------------------------- surveillance

local CHECK_EVERY = 10          -- ticks (~6 fois par seconde)
local tick = {}
local lastLit = {}              -- par joueur : sabres allumés vus au dernier passage
local lastCharge = {}           -- par sabre (ID) : charge vue au dernier passage
local humStarts = {}            -- par joueur : nombre de (re)lancements du bourdonnement
local humNote = {}              -- par joueur : nil, "invisible" ou "failed" (voir plus bas)

local function watchCharge(player, saber)
    local id = saber:getID()
    local now = PSB.hasCell(saber) and PSB.getCharge(saber) or nil
    local before = lastCharge[id]
    lastCharge[id] = now
    if not now or not before then return end
    if before > 0 and now <= 0 then
        halo(player, "IGUI_PSB_Depleted", false)
        player:playSound("PSB_Fizzle")
    elseif before > PSB.LOW_CHARGE and now <= PSB.LOW_CHARGE then
        halo(player, "IGUI_PSB_LowCell", false)
        player:playSound("PSB_LowCell")
    end
end

local function checkPlayer(player)
    local num = player:getPlayerNum()
    local inHands = PSB.handSabers(player)
    local litNow = {}
    for _, saber in ipairs(inHands) do
        watchCharge(player, saber)
        if saber:isActivated() and PSB.getCharge(saber) <= 0 then
            PSB.setLit(player, saber, false, true, "no charge")   -- cellule vide ou retirée
        end
        PSB.applyState(saber, player)
        if saber:isActivated() then table.insert(litNow, saber) end
    end

    -- un sabre allumé qui a quitté les mains (rangé, posé, lâché) s'éteint
    for _, saber in ipairs(lastLit[num] or {}) do
        if saber:isActivated() and not player:isHandItem(saber) then
            PSB.setLit(player, saber, false, true, "left hands")
        end
    end
    lastLit[num] = litNow

    -- bourdonnement tant qu'une lame est allumée en main (le son boucle tout seul : loop = true ;
    -- relancé s'il s'arrête).
    -- Personnage invisible (triche « Invisible » du mode debug) : le jeu coupe tous ses sons, on
    -- n'essaie donc pas (sinon on relancerait le son dans le vide plusieurs fois par seconde).
    -- Si le jeu refuse le son pour une autre raison, on ne réessaie qu'au prochain allumage.
    local emitter = player:getEmitter()
    if #litNow > 0 then
        if player:isInvisible() then
            if humNote[num] ~= "invisible" then
                PSB.log("hum skipped: player invisible (the game mutes the character's sounds)")
                humNote[num] = "invisible"
            end
        elseif humNote[num] ~= "failed" and not emitter:isPlaying("PSB_Hum") then
            humStarts[num] = (humStarts[num] or 0) + 1
            local id = emitter:playSound("PSB_Hum")
            if not id or id == 0 then
                PSB.log("hum start #" .. humStarts[num] .. " FAILED (sound id 0)")
                humNote[num] = "failed"
            else
                PSB.log("hum start #" .. humStarts[num])
                humNote[num] = nil
            end
        end
    else
        humStarts[num] = 0
        humNote[num] = nil
        if emitter:isPlaying("PSB_Hum") then
            PSB.log("hum stop")
            emitter:stopSoundByName("PSB_Hum")
        end
    end
end

local function onPlayerUpdate(player)
    if not player:isLocalPlayer() then return end
    local num = player:getPlayerNum()
    tick[num] = (tick[num] or 0) + 1
    if tick[num] < CHECK_EVERY then return end
    tick[num] = 0
    checkPlayer(player)
end

local function onEquip(character, item)
    if instanceof(character, "IsoPlayer") and character:isLocalPlayer() then
        checkPlayer(character)
    end
end

Events.OnKeyPressed.Add(onKeyPressed)
Events.OnFillInventoryObjectContextMenu.Add(onFillInventoryMenu)
Events.OnPlayerUpdate.Add(onPlayerUpdate)
Events.OnEquipPrimary.Add(onEquip)
Events.OnEquipSecondary.Add(onEquip)
