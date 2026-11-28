-- Open a scene through the test-disc jump hook and step through it.
-- YM_SCENE = jump number (docs/scenes.md), YM_PRESSES = Circle presses (default 40), one shot before each.
local n = tonumber(os.getenv("YM_SCENE") or "1")
local presses = tonumber(os.getenv("YM_PRESSES") or "40")
local p = {}
p[#p + 1] = { frame = 128 * 60, poke = 0x8010E7FC, value = n, size = 2 }
p[#p + 1] = { frame = 129 * 60, press = "UP" }
p[#p + 1] = { frame = 130 * 60, press = "CIRCLE" }
local f = 133 * 60
for i = 1, presses do
    p[#p + 1] = { frame = f - 2, shot = string.format("s%03d", i) }
    p[#p + 1] = { frame = f, press = "CIRCLE" }
    f = f + 120
end
p[#p + 1] = { frame = f, quit = true }
return p
