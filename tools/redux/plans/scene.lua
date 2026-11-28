-- Open a scene through the test-disc jump hook and step through it.
-- YM_SCENE = jump number (docs/scenes.md), YM_PRESSES = Circle presses (default 40), one shot before each.
-- YM_DUMP = N: also dump RAM/VRAM and a save state just before press N.
-- YM_BP = address: print every call there from the start (needs YM_REDUX_ARGS="-interpreter -debugger").
local n = tonumber(os.getenv("YM_SCENE") or "1")
local presses = tonumber(os.getenv("YM_PRESSES") or "40")
local p = {}
if os.getenv("YM_BP") then p[#p + 1] = { frame = 1, bp = tonumber(os.getenv("YM_BP")), max = tonumber(os.getenv("YM_BPMAX") or "2000") } end
p[#p + 1] = { frame = 128 * 60, poke = 0x8010E7FC, value = n, size = 2 }
p[#p + 1] = { frame = 129 * 60, press = "UP" }
p[#p + 1] = { frame = 130 * 60, press = "CIRCLE" }
local f = 133 * 60
for i = 1, presses do
    p[#p + 1] = { frame = f - 2, shot = string.format("s%03d", i) }
    if os.getenv("YM_DUMP") and tonumber(os.getenv("YM_DUMP")) == i then p[#p + 1] = { frame = f - 1, dump = string.format("d%03d", i), state = string.format("st%03d", i) } end
    p[#p + 1] = { frame = f, press = "CIRCLE" }
    f = f + 120
end
-- YM_THEN = comma-separated presses after the Circle presses (one shot after each), e.g. "DOWN,DOWN,CROSS"
for k in string.gmatch(os.getenv("YM_THEN") or "", "[^,]+") do
    p[#p + 1] = { frame = f, press = k }
    p[#p + 1] = { frame = f + 40, shot = string.format("t%03d", f) }
    f = f + 60
end
p[#p + 1] = { frame = f, quit = true }
return p
