-- Plasma Saber : le cœur du mod (fichier partagé : chargé en solo, sur le serveur et chez les clients).
--
-- La cellule insérée n'existe plus comme objet : sa charge est gardée dans le sabre
-- (modData.PSB_cell = { type = "PlasmaSaber.SaberCell", charge = 0..1 }). En la retirant,
-- on recrée une cellule avec la même charge, qu'on peut alors brancher sur le chargeur du jeu.
--
-- Allumé ou éteint = item:isActivated() (le jeu le sauvegarde et l'envoie aux autres joueurs).
-- PlasmaSaber.applyState() met le modèle 3D, les dégâts et les sons qui vont avec cet état.
--
-- La charge baisse (seulement là où le jeu décide : en solo ou sur le serveur) :
--   - chaque minute de jeu où le sabre est allumé en main (option « durée d'une cellule ») ;
--   - à chaque coup porté avec la lame allumée (option « coût d'un coup »).

PlasmaSaber = PlasmaSaber or {}
local PSB = PlasmaSaber

PSB.SABER = "PlasmaSaber.PlasmaSaber"
PSB.CELL = "PlasmaSaber.SaberCell"
PSB.SPRITE_OFF = "PlasmaSaber.Saber"
PSB.SPRITE_ON = "PlasmaSaber.SaberLit"
PSB.LOW_CHARGE = 0.10

-- Valeurs du sabre allumé / éteint. Éteint = mêmes valeurs que le script de l'objet (PSB_Items.txt).
-- Pour comparer : katana du jeu 8 / 8, machette 2 / 3, batte de baseball 0.8 / 1.1.
PSB.STATS = {
    on  = { min = 7.0, max = 10.0, crit = 40.0, door = 15, tree = 10,
            swing = "PSB_Swing", hit = "PSB_Hit", doorHit = "PSB_HitHard", floorHit = "PSB_Hit" },
    off = { min = 0.2, max = 0.4, crit = 5.0, door = 1, tree = 0,
            swing = "LeadPipeSwing", hit = "LeadPipeHit", doorHit = "LeadPipeHit", floorHit = "LeadPipeHit" },
}

-- Lignes de test dans ~/Zomboid/console.txt, seulement quand le jeu est lancé avec -debug.
function PSB.log(msg)
    if getDebug() then
        print("[PlasmaSaber] " .. msg .. " (isClient=" .. tostring(isClient()) .. " isServer=" .. tostring(isServer()) .. ")")
    end
end

-- Lit une option de partie (page « Sabre à plasma »), avec une valeur par défaut.
function PSB.sandbox(name, default)
    local vars = SandboxVars and SandboxVars.PlasmaSaber
    if vars and vars[name] ~= nil then return vars[name] end
    return default
end

function PSB.isSaber(item)
    return item ~= nil and instanceof(item, "HandWeapon") and item:getFullType() == PSB.SABER
end

-- La cellule insérée (table) ou nil.
function PSB.getCell(saber)
    if not saber:hasModData() then return nil end
    return saber:getModData().PSB_cell
end

function PSB.hasCell(saber)
    return PSB.getCell(saber) ~= nil
end

-- Charge de la cellule insérée, de 0 à 1 (0 sans cellule).
function PSB.getCharge(saber)
    local cell = PSB.getCell(saber)
    return cell and (tonumber(cell.charge) or 0) or 0
end

function PSB.percent(charge)
    return math.floor((charge or 0) * 100 + 0.5)
end

-- ---------------------------------------------------------------- cellules d'avant la 0.1.6
-- Jusqu'à la 0.1.5, une cellule avait 200 utilisations ; elle en a 10 millions depuis la 0.1.6
-- (PSB_Items.txt). Le jeu sauvegarde le nombre d'utilisations, pas le pourcentage : sans
-- conversion, une ancienne cellule à 50 % (100 utilisations) paraîtrait vide.
-- On la reconnaît à son petit nombre d'utilisations (1 à 200, moins de 0,002 % avec les nouvelles)
-- et à l'absence de la marque PSB_v, que le mod met sur les cellules qu'il crée ou convertit.
PSB.OLD_CELL_USES = 200

local function isOldCell(cell)
    local uses = cell:getCurrentUses()
    if uses < 1 or uses > PSB.OLD_CELL_USES then return false end
    return not (cell:hasModData() and cell:getModData().PSB_v)
end

-- Marque une cellule créée par le mod, pour ne jamais la prendre pour une ancienne.
function PSB.markCell(cell)
    cell:getModData().PSB_v = 2
end

-- Charge d'une cellule (l'objet), de 0 à 1, ancienne ou nouvelle.
function PSB.cellCharge(cell)
    if isOldCell(cell) then return cell:getCurrentUses() / PSB.OLD_CELL_USES end
    return cell:getCurrentUsesFloat()
end

-- Convertit une ancienne cellule (ne fait rien sinon). Seulement en solo ou sur le serveur.
function PSB.convertOldCell(cell)
    if not isOldCell(cell) then return false end
    local charge = PSB.cellCharge(cell)
    cell:setCurrentUsesFloat(charge)
    PSB.markCell(cell)
    PSB.log("old cell converted, charge " .. PSB.percent(charge) .. "%")
    return true
end

-- Le ou les sabres tenus en main (une seule fois s'il est tenu à deux mains).
function PSB.handSabers(character)
    local out = {}
    local a, b = character:getPrimaryHandItem(), character:getSecondaryHandItem()
    if PSB.isSaber(a) then table.insert(out, a) end
    if PSB.isSaber(b) and b ~= a then table.insert(out, b) end
    return out
end

-- Met le modèle 3D, les dégâts et les sons qui correspondent à l'état allumé / éteint.
-- Ne fait rien si c'est déjà fait pendant cette session (appelé souvent).
local applied = {}

function PSB.applyState(saber, character)
    local lit = saber:isActivated()
    local mult = tonumber(PSB.sandbox("DamageMultiplier", 1.0)) or 1.0
    local key = (lit and "on" or "off") .. ":" .. tostring(mult)
    local sprite = lit and PSB.SPRITE_ON or PSB.SPRITE_OFF
    local id = saber:getID()
    if applied[id] == key and saber:getWeaponSprite() == sprite then return false end

    local s = lit and PSB.STATS.on or PSB.STATS.off
    local m = lit and mult or 1.0
    saber:setWeaponSprite(sprite)
    saber:setMinDamage(s.min * m)
    saber:setMaxDamage(s.max * m)
    saber:setCriticalChance(s.crit)
    saber:setDoorDamage(s.door)
    saber:setTreeDamage(s.tree)
    saber:setSwingSound(s.swing)
    saber:setZombieHitSound(s.hit)
    saber:setImpactSound(s.hit)
    saber:setDoorHitSound(s.doorHit)
    saber:setHitFloorSound(s.floorHit)
    applied[id] = key

    if character and not isServer() then
        character:resetEquippedHandsModels()
    end
    PSB.log("state " .. key .. " charge " .. PSB.percent(PSB.getCharge(saber)) .. "%")
    return true
end

-- Allume / éteint sans condition (les vérifications sont faites avant). Appelé là où l'action a lieu.
-- reason : pourquoi (pour les lignes de test du journal).
function PSB.setLit(character, saber, lit, playSound, reason)
    if saber:isActivated() == lit then
        PSB.applyState(saber, character)
        return
    end
    PSB.log((lit and "ignite" or "retract") .. " (" .. tostring(reason or "?") .. "), charge "
        .. PSB.percent(PSB.getCharge(saber)) .. "%")
    saber:setActivated(lit)
    if isClient() and character then
        syncItemActivated(character, saber)
    end
    if playSound and not isServer() then
        saber:playActivateDeactivateSound()
    end
    PSB.applyState(saber, character)
end

-- Retire de la charge. Renvoie la nouvelle charge. Seulement en solo ou sur le serveur.
-- why : "hit" (un coup) ou "minute" (lame allumée), pour les lignes de test du journal.
function PSB.drain(character, saber, amount, why)
    local cell = PSB.getCell(saber)
    if not cell or amount <= 0 then return PSB.getCharge(saber) end
    local before = tonumber(cell.charge) or 0
    local after = math.max(0, before - amount)
    cell.charge = after
    if why == "hit" then
        PSB.log(string.format("hit: charge %.1f%% -> %.1f%%", before * 100, after * 100))
    elseif math.floor(before * 20) ~= math.floor(after * 20) then
        PSB.log(string.format("lit drain: charge %.1f%%", after * 100))   -- tous les 5 %
    end
    if after <= 0 and saber:isActivated() then
        -- cellule épuisée : la lame s'éteint (en multijoueur, le client voit la charge à 0 et
        -- éteint aussi son exemplaire, avec le son et le message)
        PSB.setLit(character, saber, false, not isServer(), "cell empty")
    end
    if isServer() and character then
        -- n'envoie la charge aux joueurs que par pas de 1 %, ou quand elle tombe à 0
        if after <= 0 or PSB.percent(before) ~= PSB.percent(after) then
            syncItemModData(character, saber)
        end
    end
    return after
end

-- ---------------------------------------------------------------- consommation

-- Chaque minute de jeu : les sabres allumés en main consomment.
local function playersToCheck()
    local list = {}
    if isServer() then
        local online = getOnlinePlayers()
        if online then
            for i = 0, online:size() - 1 do table.insert(list, online:get(i)) end
        end
    else
        for i = 0, getNumActivePlayers() - 1 do
            local p = getSpecificPlayer(i)
            if p then table.insert(list, p) end
        end
    end
    return list
end

local function everyOneMinute()
    if isClient() then return end
    local minutes = tonumber(PSB.sandbox("CellLifeMinutes", 240)) or 240
    if minutes < 1 then minutes = 1 end
    for _, player in ipairs(playersToCheck()) do
        if not player:isDead() then
            for _, saber in ipairs(PSB.handSabers(player)) do
                if saber:isActivated() then
                    PSB.drain(player, saber, 1 / minutes, "minute")
                end
                if isServer() then PSB.applyState(saber, player) end
            end
        end
    end
end

-- Chaque coup porté avec la lame allumée consomme un peu plus.
local function onWeaponHitCharacter(attacker, target, weapon, damage)
    if isClient() or not PSB.isSaber(weapon) or not weapon:isActivated() then return end
    local cost = (tonumber(PSB.sandbox("HitCost", 0.5)) or 0.5) / 100
    PSB.drain(attacker, weapon, cost, "hit")
end

Events.EveryOneMinute.Add(everyOneMinute)
Events.OnWeaponHitCharacter.Add(onWeaponHitCharacter)

-- En ouvrant la partie (solo) : convertit les anciennes cellules que le personnage porte, pour que
-- le jeu affiche leur vraie charge. Les autres sont converties quand on les insère dans le sabre, qu'on
-- les branche sur le chargeur (PSB_CellActions.lua) ou que la case de leur chargeur est chargée (plus bas).
local function onGameStart()
    if isClient() then return end
    for _, player in ipairs(playersToCheck()) do
        local cells = player:getInventory():getAllTypeRecurse(PSB.CELL)
        for i = 0, cells:size() - 1 do PSB.convertOldCell(cells:get(i)) end
    end
end

Events.OnGameStart.Add(onGameStart)

-- Une ancienne cellule déjà posée sur un chargeur allumé : le jeu la rechargerait dès sa première mise à
-- jour (elle dépasserait vite 200 utilisations et ne serait plus reconnue). On la convertit quand sa case
-- est chargée : le jeu prévient le Lua (LoadGridsquare) après avoir remis les objets de la case dans le
-- monde, avant leur première mise à jour (IsoChunk.doLoadGridsquare, 42.22.2). Le chargeur est rangé
-- dans les « objets spéciaux » de sa case (AddSpecialObject, gardé par IsoGridSquare.save / load) :
-- on ne regarde que cette petite liste, vide sur presque toutes les cases.
-- Les cellules branchées depuis la 0.1.6 portent la marque PSB_v et ne sont jamais converties.
local function onLoadGridsquare(square)
    if isClient() then return end
    local specials = square:getSpecialObjects()
    if not specials or specials:isEmpty() then return end
    for i = 0, specials:size() - 1 do
        local obj = specials:get(i)
        if instanceof(obj, "IsoCarBatteryCharger") then
            local battery = obj:getBattery()
            if battery and battery:getFullType() == PSB.CELL then
                PSB.convertOldCell(battery)
            end
        end
    end
end

Events.LoadGridsquare.Add(onLoadGridsquare)

-- ---------------------------------------------------------------- recettes

PlasmaSaberRecipes = PlasmaSaberRecipes or {}

-- Une cellule fabriquée sort chargée à 25 % : il faut la passer au chargeur de batterie.
function PlasmaSaberRecipes.OnCreateCell(craftRecipeData, character)
    local items = craftRecipeData:getAllCreatedItems()
    for i = 0, items:size() - 1 do
        local item = items:get(i)
        if item and item:getFullType() == PSB.CELL then
            item:setCurrentUsesFloat(0.25)
            PSB.markCell(item)
            PSB.log("crafted cell set to 25%")
            if isServer() and character then syncItemFields(character, item) end
        end
    end
end
