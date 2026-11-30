-- Title screen after the game is cleared: force the "game cleared" bit (flag group 3, 0x80000) so the title plays a
-- crew message from ALL.STR instead of Starsha's, and force message YM_CLIP (0-7) instead of a random one by patching
-- the title script in memory: random range 8 -> 1, length table slot 0 = length of YM_CLIP, play command channel =
-- YM_CLIP. Screenshots every 2 s from 110 s to 230 s.
local ffi = require("ffi")
local n = tonumber(os.getenv("YM_CLIP") or "0")
local A = (0x80194AEC - 0x80000000) / 4
local sig = { 0x19, 0x01, 0xa7, 0x08, 0x4a, 0x02, 0xa6, 0xa7, 0xe0, 0x01, 0x00, 0x00, 0x45, 0x00, 0x1e, 0xa6, 0xa7 }
local done, tick = false, 0
ym_clip = PCSX.Events.createEventListener("GPU::Vsync", function()
    local m32 = ffi.cast("uint32_t*", PCSX.getMemPtr())
    if bit.band(m32[A], 0x80000) == 0 then m32[A] = bit.bor(m32[A], 0x80000) end
    tick = tick + 1
    if done or tick % 20 ~= 0 then return end
    local m = ffi.cast("uint8_t*", PCSX.getMemPtr())
    for a = 0x10000, 0x1FFFF0 - #sig do
        if m[a] == 0x19 and m[a + 1] == 0x01 and m[a + 2] == 0xa7 and m[a + 3] == 0x08 then
            local ok = true
            for i = 1, #sig do if m[a + i - 1] ~= sig[i] then ok = false break end end
            if ok then
                local t = a - 0x214 + 0x1e0             -- length table (title.dat +0x1E0)
                m[t] = m[t + 2 * n]; m[t + 1] = m[t + 2 * n + 1]
                m[a + 3] = 1                              -- random range 1: always 0
                m[a + 16] = n                             -- play channel n (a number, not a variable)
                print(string.format("patched title script at %08x for clip %d", 0x80000000 + a, n))
                done = true
                return
            end
        end
    end
end)
local p = {}
local step = tonumber(os.getenv("YM_STEP") or "120")
for f = 110 * 60, 230 * 60, step do p[#p + 1] = { frame = f, shot = string.format("f%05d", f) } end
p[#p + 1] = { frame = 231 * 60, quit = true }
return p
