-- Plasma Saber : la cellule sur le chargeur de batterie du jeu (menu du clic droit).
--
-- 1. Le nom des choix. La cellule se recharge sur le chargeur de batterie du jeu, qui l'accepte comme une
--    batterie de voiture (étiquette CarBattery, PSB_Items.txt). Le menu du jeu
--    (ISWorldObjectContextMenu.handleCarBatteryCharger, jeu 42.22.2) la range donc sous « Brancher une batterie
--    de voiture », et une fois branchée, propose « Retirer la batterie ». Après le jeu (événement
--    OnFillWorldObjectContextMenu, lancé quand le menu est fait), on renomme :
--      - seulement des cellules dans la liste : « Brancher une cellule de sabre à plasma » ;
--      - des cellules ET des batteries de voiture : les cellules sortent de la liste des batteries, dans leur
--        propre choix « Brancher une cellule de sabre à plasma » (mêmes actions que le jeu) ;
--      - une cellule sur le chargeur : « Retirer la cellule (81 %) ».
--    Les actions ne changent pas : ce sont celles du jeu (ISConnectCarBatteryToChargerAction…), seulement
--    mieux nommées.
--
-- 2. Une erreur du jeu. Le chargeur posé par terre est un objet sans image propre (IsoCarBatteryCharger est
--    créé avec un sprite nil, il se dessine lui-même ; jeu 42.22.2, vérifié dans le code). Au clic droit, le
--    menu des « entités » du jeu (ISContextEntity.lua:18 → ISEntityUI.CanOpenWindowFor, ISEntityUI.lua:342)
--    lit _entity:getSprite():getName() pour chaque objet de la case : sur le chargeur, getSprite() est nil →
--    « attempted index: getName of non-table: null » à chaque clic droit près d'un chargeur (test en jeu du
--    2026-11-29), avec ou sans ce mod. On ne change rien d'autre : un objet sans image ne peut pas ouvrir de
--    fenêtre d'entité (le jeu plantait de toute façon sur lui), on répond « non » avant le jeu.

require "PlasmaSaber/PSB_Core"

local PSB = PlasmaSaber

-- ---------------------------------------------------------------- 1. nom des choix du chargeur
-- addGetUpOption(étiquette, chargeur, action, joueur, batterie) range : param1 = action, param2 = chargeur,
-- param3 = joueur, param4 = batterie (ISContextMenu.addGetUpOption → addOption(…, onGetUpAndThen, …)).
local function isCell(item)
    return item ~= nil and item.getFullType ~= nil and item:getFullType() == PSB.CELL
end

function PSB.renameChargerMenu(context)
    local chargerOpt = context:getOptionFromName(getText("ContextMenu_CarBatteryCharger"))
    if not (chargerOpt and chargerOpt.subOption) then return nil end
    local sub = context:getSubMenu(chargerOpt.subOption)
    if not sub then return nil end
    -- une cellule sur le chargeur : « Retirer la cellule (81 %) »
    local fetch = ISWorldObjectContextMenu and ISWorldObjectContextMenu.fetchVars
    local charger = fetch and fetch.carBatteryCharger
    local removeText = getText("ContextMenu_CarBatteryCharger_RemoveBattery")
    if charger and isCell(charger:getBattery()) then
        for _, o in ipairs(sub.options) do
            if o.name and o.name:sub(1, #removeText) == removeText then
                o.name = getText("ContextMenu_PSB_RemoveCell") .. o.name:sub(#removeText + 1)
                return "remove"
            end
        end
    end
    -- des cellules dans la liste « Brancher une batterie de voiture »
    local connectText = getText("ContextMenu_CarBatteryCharger_ConnectBattery")
    local connect = sub:getOptionFromName(connectText)
    if not (connect and connect.subOption) then return nil end
    local list = sub:getSubMenu(connect.subOption)
    if not list then return nil end
    local cells, others = {}, 0
    for _, o in ipairs(list.options) do
        if isCell(o.param4) then table.insert(cells, o) else others = others + 1 end
    end
    if #cells == 0 then return nil end
    local cellText = getText("ContextMenu_PSB_ConnectCell")
    if others == 0 then
        connect.name = cellText
        return "rename"
    end
    local cellOpt = sub:insertOptionAfter(connectText, cellText)
    local cellMenu = sub:getNew(sub)
    sub:addSubMenu(cellOpt, cellMenu)
    local names = {}
    for _, o in ipairs(cells) do
        local n = cellMenu:addOption(o.name, o.target, o.onSelect, o.param1, o.param2, o.param3, o.param4,
            o.param5, o.param6, o.param7, o.param8, o.param9, o.param10)
        n.iconTexture = o.iconTexture
        table.insert(names, o.name)
    end
    -- (après la copie : une option retirée retourne dans la réserve du menu et sera vidée à la prochaine)
    for _, name in ipairs(names) do list:removeOptionByName(name) end
    return "split"
end

local function onFillWorldMenu(playerNum, context, worldobjects, test)
    if test then return end
    local ok, err = pcall(PSB.renameChargerMenu, context)
    if not ok then PSB.log("charger menu: " .. tostring(err)) end
end
Events.OnFillWorldObjectContextMenu.Add(onFillWorldMenu)

-- ---------------------------------------------------------------- 2. erreur du jeu au clic droit
local function guardEntityUI()
    if not (ISEntityUI and ISEntityUI.CanOpenWindowFor) or ISEntityUI.PSB_noSpriteGuard then return end
    local vanilla = ISEntityUI.CanOpenWindowFor
    ISEntityUI.CanOpenWindowFor = function(player, entity)
        if entity ~= nil and instanceof(entity, "IsoObject") and entity:getSprite() == nil then return false end
        return vanilla(player, entity)
    end
    ISEntityUI.PSB_noSpriteGuard = true
    PSB.log("guard added: right-click near an object without sprite (battery charger) no longer errors in ISEntityUI")
end
Events.OnGameStart.Add(guardEntityUI)
