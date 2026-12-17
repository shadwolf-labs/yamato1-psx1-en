-- Change title-screen options, then open a scene through the test-disc jump hook and step through it.
-- YM_OPTKEYS = presses after the title appears (default: open OPTION, Text speed -> Fast, leave with CROSS),
-- YM_NEWKEYS = presses back on the title that start NEW GAME (default DOWN,CIRCLE: cursor is on OPTION).
-- YM_SCENE = jump number (docs/scenes.md), YM_PRESSES = Circle presses in the scene (one shot before each).
-- YM_DUMP = N: also dump RAM/VRAM and a save state just before press N.
local n = tonumber(os.getenv("YM_SCENE") or "1")
local presses = tonumber(os.getenv("YM_PRESSES") or "30")
local f = tonumber(os.getenv("YM_T0") or "133") * 60
local p = {}
local i = 0
local function keys(list, tag)
    for k in string.gmatch(list, "[^,]+") do
        i = i + 1
        p[#p + 1] = { frame = f - 2, shot = string.format("%s%02d", tag, i) }
        p[#p + 1] = { frame = f, press = k }
        f = f + 90
    end
end
keys(os.getenv("YM_OPTKEYS") or "DOWN,CIRCLE,RIGHT,CROSS", "o")
f = f + 120
p[#p + 1] = { frame = f - 60, poke = tonumber(os.getenv("YM_JUMPADDR") or "0x8010E7FC"), value = n, size = 2 }
keys(os.getenv("YM_NEWKEYS") or "DOWN,CIRCLE", "n")
f = f + 180
for j = 1, presses do
    p[#p + 1] = { frame = f - 2, shot = string.format("s%03d", j) }
    if tonumber(os.getenv("YM_DUMP") or "0") == j then p[#p + 1] = { frame = f - 1, dump = string.format("d%03d", j), state = string.format("st%03d", j) } end
    p[#p + 1] = { frame = f, press = "CIRCLE" }
    f = f + 120
end
p[#p + 1] = { frame = f, quit = true }
return p
