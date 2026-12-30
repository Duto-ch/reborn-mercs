-- draw.js 가 그린 띠를 칸으로 나누고 외톨이 도트를 지워 .aseprite 와 PNG 로 남긴다
-- Aseprite -b --script-param dir=<폴더> --script clean.lua
local D = app.params.dir .. "/"
local S = { { "slam", 200, 92, 55, true }, { "crack", 150, 48, 40, false }, { "leak", 210, 190, 70, false }, { "trail", 170, 190, 45, true }, { "rock", 13, 11, 80, false } }
for _, q in ipairs(S) do
  local name, w, h, ms, clean = q[1], q[2], q[3], q[4], q[5]
  local src = Image { fromFile = D .. name .. ".png" }
  local n, gone = src.width // w, 0
  local s = Sprite(w, h)
  s.layers[1].name = name
  for i = 0, n - 1 do
    if i > 0 then s:newEmptyFrame() end
    local a = Image(w, h)
    a:drawImage(src, Point(-i * w, 0))
    local b = a:clone()
    if clean then
      for y = 0, h - 1 do for x = 0, w - 1 do
        if app.pixelColor.rgbaA(a:getPixel(x, y)) > 0 then
          local k = 0
          for dy = -1, 1 do for dx = -1, 1 do
            local X, Y = x + dx, y + dy
            if (dx ~= 0 or dy ~= 0) and X >= 0 and Y >= 0 and X < w and Y < h and app.pixelColor.rgbaA(a:getPixel(X, Y)) > 0 then k = k + 1 end
          end end
          if k < 2 then b:drawPixel(x, y, 0); gone = gone + 1 end
        end
      end end
    end
    s:newCel(s.layers[1], i + 1, b)
    s.frames[i + 1].duration = ms / 1000
  end
  s:newTag(1, n).name = name
  s:saveAs(D .. name .. ".aseprite")
  app.command.ExportSpriteSheet { ui = false, type = SpriteSheetType.HORIZONTAL, textureFilename = D .. name .. "_ase.png", trim = false }
  print(name, n, "lone pixels removed", gone)
  s:close()
end
