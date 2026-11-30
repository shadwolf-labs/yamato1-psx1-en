-- Press a sequence of buttons (from a save state with --state, or after a test-disc jump like scene.lua).
-- YM_KEYS = comma-separated steps: a button name (pressed, screenshot 40 frames later, next step 60 frames on),
--   "w N" (wait N frames), "state NAME" (save state), "shot NAME", "poke ADDR VALUE" (hex, 4 bytes), "or ADDR BITS" (OR into the word), "dump NAME" (RAM + VRAM), "bp ADDR MAX [reg]" (log calls; needs YM_REDUX_ARGS="-interpreter -debugger"). Screenshots are named k001, k002 ...
-- Without --state: YM_SCENE / YM_T0 / YM_JUMPADDR as scene.lua, then YM_KEYS start at (T0 + 4) seconds.
local p = {}
local f
if os.getenv("YM_LOAD") then
    f = 30
else
    local n = tonumber(os.getenv("YM_SCENE") or "1")
    local T0 = tonumber(os.getenv("YM_T0") or "129")
    p[#p + 1] = { frame = (T0 - 1) * 60, poke = tonumber(os.getenv("YM_JUMPADDR") or "0x8010E7FC"), value = n, size = 2 }
    p[#p + 1] = { frame = T0 * 60, press = "UP" }
    p[#p + 1] = { frame = (T0 + 1) * 60, press = "CIRCLE" }
    f = (T0 + 4) * 60
end
local k = 0
for step in string.gmatch(os.getenv("YM_KEYS") or "", "[^,]+") do
    local w = step:match("^w (%d+)$")
    local st = step:match("^state (.+)$")
    local sh = step:match("^shot (.+)$")
    local dm = step:match("^dump (.+)$")
    local ba, bn, br = step:match("^bp (%x+) (%d+) ?(%w*)$")
    local pa, pv = step:match("^poke (%x+) (%x+)$")
    local oa, ov = step:match("^or (%x+) (%x+)$")
    if w then
        f = f + tonumber(w)
    elseif st then
        p[#p + 1] = { frame = f, state = st }
        f = f + 2
    elseif pa then
        p[#p + 1] = { frame = f, poke = tonumber(pa, 16), value = tonumber(pv, 16), size = 4 }
        f = f + 2
    elseif oa then
        p[#p + 1] = { frame = f, poke = tonumber(oa, 16), value = 0, ormask = tonumber(ov, 16), size = 4 }
        f = f + 2
    elseif ba then
        p[#p + 1] = { frame = f, bp = tonumber(ba, 16), max = tonumber(bn), memreg = (br ~= "" and br or nil) }
        f = f + 2
    elseif dm then
        p[#p + 1] = { frame = f, dump = dm }
        f = f + 2
    elseif sh then
        p[#p + 1] = { frame = f, shot = sh }
        f = f + 2
    else
        k = k + 1
        p[#p + 1] = { frame = f, press = step }
        p[#p + 1] = { frame = f + 40, shot = string.format("k%03d", k) }
        f = f + 60
    end
end
p[#p + 1] = { frame = f + 2, quit = true }
return p
