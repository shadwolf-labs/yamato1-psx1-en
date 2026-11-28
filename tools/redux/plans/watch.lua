-- Open a scene through the test-disc jump hook and take a screenshot every YM_GAP frames (default 20)
-- for YM_SECS seconds (default 20), without pressing anything after the start.
local n = tonumber(os.getenv("YM_SCENE") or "1")
local gap = tonumber(os.getenv("YM_GAP") or "20")
local secs = tonumber(os.getenv("YM_SECS") or "20")
local p = {}
p[#p + 1] = { frame = 128 * 60, poke = 0x8010E7FC, value = n, size = 2 }
p[#p + 1] = { frame = 129 * 60, press = "UP" }
p[#p + 1] = { frame = 130 * 60, press = "CIRCLE" }
local f = 131 * 60
local i = 0
while f < (131 + secs) * 60 do
    i = i + 1
    p[#p + 1] = { frame = f, shot = string.format("w%03d", i) }
    f = f + gap
end
p[#p + 1] = { frame = f, quit = true }
return p
