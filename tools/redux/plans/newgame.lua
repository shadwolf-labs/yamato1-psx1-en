-- Title -> NEW GAME, then press Circle every 2 s with a screenshot just before each press.
local p = {}
p[#p + 1] = { frame = 128 * 60, state = "title" }
p[#p + 1] = { frame = 129 * 60, press = "UP" }
p[#p + 1] = { frame = 130 * 60, press = "START" }
p[#p + 1] = { frame = 133 * 60, shot = "after_start" }
p[#p + 1] = { frame = 134 * 60, press = "CIRCLE" }
local f = 137 * 60
for i = 1, 60 do
    p[#p + 1] = { frame = f - 2, shot = string.format("n%02d", i) }
    if i == 8 or i == 20 or i == 40 then p[#p + 1] = { frame = f - 1, dump = string.format("n%02d", i), state = string.format("n%02d", i) } end
    p[#p + 1] = { frame = f, press = "CIRCLE" }
    f = f + 120
end
p[#p + 1] = { frame = f, quit = true }
return p
