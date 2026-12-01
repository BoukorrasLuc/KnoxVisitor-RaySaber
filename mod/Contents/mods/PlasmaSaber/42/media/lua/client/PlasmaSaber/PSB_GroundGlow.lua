-- Ray Saber : la petite lueur d'un sabre allumé posé au sol (0.2.1), chez chaque joueur.
--
-- Le jeu n'éclaire qu'avec les objets allumés tenus en main ou accrochés au personnage
-- (IsoPlayer.getActiveLightItem, 42.22.2) : un objet allumé posé au sol n'éclaire rien. Pour chaque sabre allumé
-- posé au sol près d'un joueur de cet ordinateur (le sien ou celui d'un autre joueur : l'état allumé et l'heure de
-- pose voyagent avec l'objet), on ajoute une petite lumière blanc chaud, faible, de rayon 2, sur sa case, tant que
-- sa charge estimée (PlasmaSaber.currentCharge) reste au-dessus de 0. Un sabre tombé sans heure de pose (pas passé
-- par « Lâcher » ou « Placer ») n'éclaire pas : sa lame n'userait pas la cellule.
--
-- Pas de recherche à chaque image : une fois par seconde, on regarde les cases autour de chaque joueur local
-- (RANGE cases, même étage), et on garde au plus MAX lumières, les plus proches. Une lumière est retirée quand le
-- sabre est ramassé, éteint ou vide, trop loin, ou que sa case n'est plus chargée. Ces lumières n'existent que dans
-- la mémoire du jeu (IsoCell.addLamppost) : elles ne sont pas sauvegardées.

require "PlasmaSaber/PSB_Core"

local PSB = PlasmaSaber

PSB.GLOW = {
    radius = 2,                        -- cases
    r = 0.55, g = 0.51, b = 0.42,      -- blanc chaud, faible (la lame A : cœur et halo blanc chaud)
    scanMs = 1000,                     -- une recherche par seconde (temps réel)
    range = 12,                        -- cases autour du joueur
    max = 6,                           -- lumières à la fois, au plus
}

local lights = {}      -- clé « x,y,z » → { light = IsoLightSource }
local count = 0
local nextScan = 0

-- Sabres allumés posés au sol près des joueurs locaux, une entrée par case, les plus proches d'abord.
function PSB.findGlowing()
    local G, cell, now = PSB.GLOW, getCell(), PSB.nowHours()
    local found, seen = {}, {}
    for i = 0, getNumActivePlayers() - 1 do
        local p = getSpecificPlayer(i)
        if p and not p:isDead() then
            local px, py, pz = math.floor(p:getX()), math.floor(p:getY()), math.floor(p:getZ())
            for y = py - G.range, py + G.range do
                for x = px - G.range, px + G.range do
                    local sq = cell:getGridSquare(x, y, pz)
                    local objs = sq and sq:getWorldObjects()
                    if objs and not objs:isEmpty() then
                        for k = 0, objs:size() - 1 do
                            local item = objs:get(k):getItem()
                            if PSB.isSaber(item) then
                                PSB.dropping[item:getID()] = nil      -- arrivé au sol : la pose est finie
                            end
                            if PSB.isSaber(item) and item:isActivated() and PSB.groundSince(item) ~= nil
                                    and PSB.currentCharge(item, now) > 0 then
                                local key = x .. "," .. y .. "," .. pz
                                local d2 = (x - px) * (x - px) + (y - py) * (y - py)
                                local e = seen[key]
                                if not e then
                                    e = { key = key, x = x, y = y, z = pz, d2 = d2 }
                                    seen[key] = e
                                    table.insert(found, e)
                                elseif d2 < e.d2 then
                                    e.d2 = d2
                                end
                            end
                        end
                    end
                end
            end
        end
    end
    table.sort(found, function(a, b) return a.d2 < b.d2 end)
    return found
end

local function addLight(x, y, z)
    local G = PSB.GLOW
    local ok, l = pcall(function()
        local light = IsoLightSource.new(x, y, z, G.r, G.g, G.b, G.radius)
        getCell():addLamppost(light)
        return light
    end)
    if ok then return l end
    return nil
end

-- Met les lumières à jour : ajoute celles qui manquent, retire celles qui ne servent plus.
function PSB.updateGlow()
    local want = {}
    for i, e in ipairs(PSB.findGlowing()) do
        if i > PSB.GLOW.max then break end
        want[e.key] = e
    end
    local gone = {}
    for key, _ in pairs(lights) do
        if not want[key] then table.insert(gone, key) end
    end
    for _, key in ipairs(gone) do
        local light = lights[key].light
        pcall(function() getCell():removeLamppost(light) end)
        lights[key] = nil
        count = count - 1
        PSB.log("ground glow off at " .. key)
    end
    for key, e in pairs(want) do
        if not lights[key] then
            local light = addLight(e.x, e.y, e.z)
            if light then
                lights[key] = { light = light }
                count = count + 1
                PSB.log("ground glow on at " .. key)
            end
        end
    end
    return count
end

local function onTick()
    local t = getTimestampMs()
    if t < nextScan then return end
    nextScan = t + PSB.GLOW.scanMs
    PSB.updateGlow()
end

Events.OnTick.Add(onTick)
