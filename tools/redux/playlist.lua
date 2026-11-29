-- Movie playlist for checking subtitles (PCSX-Redux GUI: -dofile this). When the game is about to play its
-- opening movie, a snapshot is taken and the first movie of the list plays instead; whenever a movie ends,
-- the snapshot is restored and the next one plays. Addresses: original release (gp = $80194618).
local ffi = require("ffi")
local NUM, FLAG = 0x8019484C, 0x801946B8      -- gp+0x234 movie number (+4 frame count), gp+0xA0 "playing"
local list = {
  {"A8", 15, 212}, {"C8_1", 24, 513}, {"C22", 27, 373}, {"E8", 31, 674}, {"E19", 33, 359}, {"F13", 37, 216},
  {"F5F", 34, 966}, {"G10", 43, 512}, {"G11_2", 45, 342}, {"G11_3", 46, 1109}, {"G11_4", 47, 1350},
  {"G15", 48, 1560}, {"G16B", 50, 126}, {"G18", 52, 155}, {"G19", 53, 1499}, {"G20", 54, 800}, {"G23_1", 55, 1191},
}
local SNAP = (os.getenv("YM_SNAP") or "playlist_snapshot.pb")
local snap, idx, playing, wait = nil, 0, false, 0
local function u32(a) return ffi.cast("uint32_t*", PCSX.getMemPtr())[(a - 0x80000000) / 4] end
local function set32(a, v) ffi.cast("uint32_t*", PCSX.getMemPtr())[(a - 0x80000000) / 4] = v end
local function start_next()
  idx = idx + 1
  if idx > #list then print("playlist finished"); return false end
  set32(NUM, list[idx][2]); set32(NUM + 4, list[idx][3])
  print(string.format("now playing %d/%d: %s", idx, #list, list[idx][1]))
  return true
end
ym_playlist = PCSX.Events.createEventListener("GPU::Vsync", function()
  -- whenever the game is about to play the opening, put the wanted movie there instead (also after a restore,
  -- which the GUI applies a moment later)
  if idx >= 1 and idx <= #list and u32(NUM) == 58 then
    set32(NUM, list[idx][2]); set32(NUM + 4, list[idx][3])
  end
  if wait > 0 then wait = wait - 1; return end
  if snap == nil then
    if u32(NUM) == 58 then
      local f = Support.File.open(SNAP, "TRUNCATE")
      f:writeMoveSlice(PCSX.createSaveState())
      f:close()
      snap = true
      start_next(); playing = false
    end
    return
  end
  local f = u32(FLAG)
  if f ~= 0 then playing = true
  elseif playing then                      -- the movie just ended
    playing = false
    if idx < #list then
      local f = Support.File.open(SNAP, "READ")
      PCSX.loadSaveState(f)
      f:close()
      start_next()
      wait = 30
    end
  end
end)
print("playlist ready: " .. #list .. " movies")
