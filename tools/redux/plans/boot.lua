-- Boot test: no input, a screenshot every 5 seconds; memory dump, peek and save state at 30 s.
local p = {}
for t = 5, 30, 5 do p[#p + 1] = { frame = t * 60, shot = string.format("t%02d", t) } end
p[#p + 1] = { frame = 1800, dump = "t30", state = "t30", peek = 0x8016919C, len = 16 }
p[#p + 1] = { frame = 1801, quit = true }
return p
