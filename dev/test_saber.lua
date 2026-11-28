-- Banc d'essai hors jeu du Plasma Saber (Lua 5.4+ : /opt/homebrew/bin/lua).
-- Usage, depuis la racine du dépôt : lua dev/test_saber.lua mod/Contents/mods/PlasmaSaber/42/media
-- Doit finir par « ALL OK ». Les fonctions du jeu sont simulées : ce test vérifie la logique du mod,
-- pas le comportement du jeu (celui-ci se vérifie en jeu, voir CHANGELOG.md).
-- Faux environnement Project Zomboid, juste assez pour exécuter le mod en solo.
local MOD = arg[1]
local handlers = {}
Events = setmetatable({}, {__index = function(t, k)
  local e = {Add = function(f) handlers[k] = handlers[k] or {}; table.insert(handlers[k], f) end, Remove = function() end}
  rawset(t, k, e); return e end})
local function fire(name, ...) for _, f in ipairs(handlers[name] or {}) do f(...) end end
SandboxVars = { PlasmaSaber = { CellLifeMinutes = 240, HitCost = 0.5, DamageMultiplier = 1.0, LootMultiplier = 1.0 } }
function getDebug() return true end
function isClient() return false end
function isServer() return false end
function getText(k) return k end
function getTexture(k) return {name=k} end
log = {}
function syncItemActivated() end
function syncItemModData() end
function syncItemFields() end
function sendAddItemToContainer() end
function sendRemoveItemFromContainer() end
CharacterActionAnims = { Craft = "Craft" }
Keyboard = { KEY_APOSTROPHE = 40 }
HaloTextHelper = { addGoodText = function(p, t) print("  HALO+ " .. t) end, addBadText = function(p, t) print("  HALO- " .. t) end }
local nextId = 1
local function newItem(fullType, isWeapon)
  local it = { ft = fullType, id = nextId, md = nil, act = false, uses = 1.0, weapon = isWeapon, sprite = isWeapon and "PlasmaSaber.Saber" or nil }
  nextId = nextId + 1
  function it:getFullType() return self.ft end
  function it:getID() return self.id end
  function it:hasModData() return self.md ~= nil end
  function it:getModData() self.md = self.md or {}; return self.md end
  function it:isActivated() return self.act end
  function it:setActivated(v) self.act = v end
  function it:playActivateDeactivateSound() print("  sound " .. (self.act and "PSB_Ignite" or "PSB_Retract")) end
  function it:getWeaponSprite() return self.sprite end
  function it:setWeaponSprite(s) self.sprite = s end
  for _, m in ipairs({"setMinDamage","setMaxDamage","setCriticalChance","setDoorDamage","setTreeDamage","setSwingSound","setZombieHitSound","setImpactSound","setDoorHitSound","setJobType","setJobDelta"}) do
    it[m] = function(self, v) self["_" .. m] = v end
  end
  function it:getCurrentUsesFloat() return self.uses end
  function it:setCurrentUsesFloat(v) self.uses = v end
  function it:getDisplayName() return self.ft end
  function it:isInPlayerInventory() return true end
  return it
end
function instanceof(o, cls)
  if type(o) ~= "table" then return false end
  if cls == "HandWeapon" then return o.weapon == true end
  if cls == "IsoPlayer" then return o.isPlayer == true end
  return false
end
function instanceItem(ft) return newItem(ft, ft == "PlasmaSaber.PlasmaSaber") end
local function newList(t) local l = {t = t}; function l:size() return #self.t end; function l:get(i) return self.t[i+1] end; function l:isEmpty() return #self.t == 0 end; return l end
-- joueur
local inv = { items = {} }
function inv:contains(it) for _, x in ipairs(self.items) do if x == it then return true end end return false end
function inv:getItemById(id) for _, x in ipairs(self.items) do if x.id == id then return x end end end
function inv:AddItem(it) table.insert(self.items, it); return it end
function inv:Remove(it) for i, x in ipairs(self.items) do if x == it then table.remove(self.items, i) return end end end
function inv:getAllTypeRecurse(ft) local r = {}; for _, x in ipairs(self.items) do if x.ft == ft then table.insert(r, x) end end; return newList(r) end
local emitter = { playing = {}, plays = 0, refuse = false }
function emitter:isPlaying(n) return self.playing[n] == true end
function emitter:playSound(n)
  self.plays = self.plays + 1
  if player.invisible or self.refuse then print("  emitter play " .. n .. " -> 0 (muted)"); return 0 end
  self.playing[n] = true; print("  emitter play " .. n); return 1000 + self.plays end
function emitter:setVolume(id, v) self.vol = v; print("  emitter volume " .. tostring(id) .. " = " .. v) end
function emitter:stopSoundByName(n) self.playing[n] = nil; print("  emitter stop " .. n) end
player = { isPlayer = true, prim = nil, sec = nil, invisible = false }
function player:isInvisible() return self.invisible end
function player:getInventory() return inv end
function player:getPrimaryHandItem() return self.prim end
function player:getSecondaryHandItem() return self.sec end
function player:isHandItem(it) return it == self.prim or it == self.sec end
function player:isDead() return false end
function player:isAsleep() return false end
function player:isLocalPlayer() return true end
function player:getPlayerNum() return 0 end
function player:getEmitter() return emitter end
function player:playSound(n) print("  player sound " .. n) end
function player:resetEquippedHandsModels() print("  resetEquippedHandsModels") end
function player:isTimedActionInstant() return false end
function getSpecificPlayer(i) return player end
function getNumActivePlayers() return 1 end
-- UI / actions du jeu
ISBaseTimedAction = {}
ISBaseTimedAction.__index = ISBaseTimedAction
function ISBaseTimedAction:derive(name) local c = setmetatable({}, {__index = self}); c.__index = c; c.Type = name; return c end
function ISBaseTimedAction.new(cls, character) return setmetatable({character = character}, cls) end
function ISBaseTimedAction:perform() end
function ISBaseTimedAction:stop() end
function ISBaseTimedAction:getJobDelta() return 0.5 end
function ISBaseTimedAction:setActionAnim() end
local queue = {}
ISTimedActionQueue = { add = function(a) table.insert(queue, a) end }
local function runQueue() while #queue > 0 do local a = table.remove(queue, 1); assert(a:isValid(), "action invalid " .. a.Type); a:start(); a:update(); a:perform(); print("  complete -> " .. tostring(a:complete())) end end
ISContextMenu = {}
local function newMenu() local m = {opts = {}}; function m:addOption(name, target, fn, ...) local o = {name = name, target = target, fn = fn, args = {...}}; table.insert(self.opts, o); return o end; function m:addSubMenu(o, sub) o.sub = sub end; return m end
function ISContextMenu:getNew() return newMenu() end
ISInventoryPaneContextMenu = { onActivateItem = function() print("  VANILLA activate") end, transferIfNeeded = function() end, addToolTip = function() return {} end }
HUMVOL = 100
PZAPI = { ModOptions = { create = function() return {
  addKeyBind = function(self, id, n, key) return { getValue = function() return key end } end,
  addSlider = function(self, id, n, mn, mx, step, v) return { getValue = function() return HUMVOL end } end } end } }
package.preload["PlasmaSaber/PSB_Core"] = function() dofile(MOD .. "/lua/shared/PlasmaSaber/PSB_Core.lua") end
package.preload["TimedActions/PlasmaSaber/PSB_CellActions"] = function() dofile(MOD .. "/lua/shared/TimedActions/PlasmaSaber/PSB_CellActions.lua") end
for _, n in ipairs({"ISUI/ISInventoryPaneContextMenu", "PZAPI/ModOptions", "TimedActions/ISBaseTimedAction", "Items/ProceduralDistributions"}) do package.preload[n] = function() end end
require "PlasmaSaber/PSB_Core"
require "TimedActions/PlasmaSaber/PSB_CellActions"
dofile(MOD .. "/lua/client/PlasmaSaber/PSB_Client.lua")

local function ticks(n) for i = 1, n do fire("OnPlayerUpdate", player) end end
local function menu(item) local m = newMenu(); fire("OnFillInventoryObjectContextMenu", 0, m, {item}); return m end
local function click(o, ...) o.fn(o.target, table.unpack(o.args)) end

print("== objets")
local saber = inv:AddItem(instanceItem("PlasmaSaber.PlasmaSaber"))
local cell = inv:AddItem(instanceItem("PlasmaSaber.SaberCell")); cell.uses = 0.6
player.prim, player.sec = saber, saber
fire("OnEquipPrimary", player, saber)
print("== allumer sans cellule (touche)")
fire("OnKeyPressed", 40); ticks(10)
print("== menu : insérer")
local m = menu(saber); print("  options: " .. m.opts[1].name .. (m.opts[1].sub and (" > " .. m.opts[1].sub.opts[1].name) or ""))
click(m.opts[1].sub.opts[1]); runQueue()
assert(not inv:contains(cell), "cell should be gone"); print("  charge " .. PlasmaSaber.getCharge(saber))
print("== allumer via le menu du jeu")
ISInventoryPaneContextMenu.onActivateItem(saber, 0); ticks(10)
assert(saber.sprite == "PlasmaSaber.SaberLit" and saber._setMinDamage == 7.0, "lit state")
print("== 50 coups")
for i = 1, 50 do fire("OnWeaponHitCharacter", player, {}, saber, 5) end
print("  charge " .. PlasmaSaber.getCharge(saber)); ticks(10)
print("== minutes jusqu'à vide")
local mins = 0
while saber:isActivated() and mins < 1000 do fire("EveryOneMinute"); mins = mins + 1; if mins % 20 == 0 then ticks(10) end end
ticks(10)
print("  éteint après " .. mins .. " minutes, sprite " .. saber.sprite .. ", min dmg " .. saber._setMinDamage)
print("== rallumer à vide")
fire("OnKeyPressed", 40)
print("== retirer la cellule")
m = menu(saber); print("  option: " .. m.opts[1].name); click(m.opts[1]); runQueue()
local back = inv:getAllTypeRecurse("PlasmaSaber.SaberCell"); print("  cellule rendue, charge " .. back:get(0).uses)
print("== cellule rechargée (comme par le chargeur), réinsérée, allumée puis rangée")
back:get(0).uses = 1.0
m = menu(saber); click(m.opts[1].sub.opts[1]); runQueue()
fire("OnKeyPressed", 40); ticks(10)
player.prim, player.sec = nil, nil; ticks(10)
assert(not saber:isActivated(), "should turn off when leaving hands")
print("== joueur invisible : pas de bourdonnement, une seule ligne de journal")
player.prim, player.sec = saber, saber; player.invisible = true
local before = emitter.plays
fire("OnKeyPressed", 40); ticks(60)
assert(saber:isActivated(), "lit while invisible")
assert(emitter.plays == before, "no hum attempt while invisible")
print("== redevenu visible : le bourdonnement démarre une fois")
player.invisible = false; ticks(60)
assert(emitter.plays == before + 1 and emitter:isPlaying("PSB_Hum"), "hum once when visible")
fire("OnKeyPressed", 40); ticks(10)
assert(not emitter:isPlaying("PSB_Hum"), "hum stopped")
print("== son refusé par le jeu : un seul essai jusqu'au prochain allumage")
emitter.refuse = true; before = emitter.plays
fire("OnKeyPressed", 40); ticks(60)
assert(emitter.plays == before + 1, "single failed attempt, got " .. (emitter.plays - before))
fire("OnKeyPressed", 40); ticks(10); emitter.refuse = false
player.prim, player.sec = nil, nil; ticks(10)
print("== volume du bourdonnement (option du joueur)")
player.prim, player.sec = saber, saber; emitter.playing = {}
fire("OnKeyPressed", 40); ticks(10)
assert(emitter:isPlaying("PSB_Hum") and emitter.vol == 1.0, "hum at 100 %")
HUMVOL = 40; ticks(10); assert(emitter.vol == 0.4, "volume follows the option")
HUMVOL = 0; ticks(10); assert(not emitter:isPlaying("PSB_Hum"), "volume 0 stops the hum")
before = emitter.plays; ticks(30); assert(emitter.plays == before, "no restart at 0")
HUMVOL = 250; ticks(10); assert(emitter:isPlaying("PSB_Hum") and emitter.vol == 2.5, "back on at 250 %")
HUMVOL = 100; fire("OnKeyPressed", 40); ticks(10); player.prim, player.sec = nil, nil; ticks(10)
print("== recette cellule")
local created = instanceItem("PlasmaSaber.SaberCell")
PlasmaSaberRecipes.OnCreateCell({ getAllCreatedItems = function() return newList({created}) end }, player)
print("  cellule fabriquée : " .. created.uses)
print("ALL OK")
