-- Play movie YM_MOVIE (file number, see NOTES.md) with YM_FRAMES frames instead of the boot opening movie:
-- YM_MOVIEVAR: address of the movie number (0x8019488C in Rev 1; the frame count follows it).
-- the movie number/length ($gp+0x234/0x238) are overwritten just before the opening starts; screenshots every
-- 10 frames (1/6 s) for YM_SECS seconds.
local mv = tonumber(os.getenv("YM_MOVIE") or "27")
local fr = tonumber(os.getenv("YM_FRAMES") or "373")
local secs = tonumber(os.getenv("YM_SECS") or "26")
local p = {}
for f = tonumber(os.getenv("YM_POKEFROM") or "2330"), tonumber(os.getenv("YM_POKETO") or "2412"), 2 do
    p[#p + 1] = { frame = f, poke = tonumber(os.getenv("YM_MOVIEVAR") or "0x8019484C"), value = mv, size = 4 }
    p[#p + 1] = { frame = f, poke = tonumber(os.getenv("YM_MOVIEVAR") or "0x8019484C") + 4, value = fr, size = 4 }
end
local i = 0
for f = 2400, 2400 + secs * 60, tonumber(os.getenv("YM_SHOTSTEP") or "10") do
    i = i + 1
    p[#p + 1] = { frame = f, shot = string.format("v%04d", f) }
end
p[#p + 1] = { frame = 2400 + secs * 60 + 1, quit = true }
return p
