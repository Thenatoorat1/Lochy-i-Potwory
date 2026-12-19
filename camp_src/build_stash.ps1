# Builds assets5.js with the camp stash chest (frame 0 = closed, frame 1 = open).
# Source: ChatGPT sprites cut by Grafiki generacja\skrzynia\cut_chest.ps1 (transparent PNGs).
# No Python on the art PC, so this uses PowerShell + System.Drawing.
param(
  [string]$Closed = 'D:\Claude\Grafiki generacja\skrzynia\skrzynia_zamknieta.png',
  [string]$Open   = 'D:\Claude\Grafiki generacja\skrzynia\skrzynia_otwarta.png',
  [int]$BodyW = 168   # sprite px width of the closed chest (hr=2, MZ=2 -> 42 world px, ~2.6 tiles)
)
Add-Type -AssemblyName System.Drawing
$root = Split-Path $PSScriptRoot -Parent
$c = [System.Drawing.Image]::FromFile($Closed); $o = [System.Drawing.Image]::FromFile($Open)
$s = $BodyW / $c.Width
$cw = [int][Math]::Round($c.Width * $s); $ch = [int][Math]::Round($c.Height * $s)
$ow = [int][Math]::Round($o.Width * $s); $oh = [int][Math]::Round($o.Height * $s)
$FW = [Math]::Max($cw, $ow) + 2; $FH = [Math]::Max($ch, $oh) + 1
$sheet = New-Object System.Drawing.Bitmap ($FW * 2), $FH, ([System.Drawing.Imaging.PixelFormat]::Format32bppArgb)
$g = [System.Drawing.Graphics]::FromImage($sheet)
$g.InterpolationMode = 'HighQualityBicubic'; $g.PixelOffsetMode = 'HighQuality'; $g.CompositingQuality = 'HighQuality'
# bottom-centre both frames so the chest body stays in place when it opens
$g.DrawImage($c, [int](($FW - $cw) / 2), $FH - $ch, $cw, $ch)
$g.DrawImage($o, $FW + [int](($FW - $ow) / 2), $FH - $oh, $ow, $oh)
$g.Dispose(); $c.Dispose(); $o.Dispose()
$png = Join-Path $PSScriptRoot 'stash_sheet.png'
$sheet.Save($png, [System.Drawing.Imaging.ImageFormat]::Png); $sheet.Dispose()
$b64 = [Convert]::ToBase64String([IO.File]::ReadAllBytes($png))
$js = 'window.ASSETS=Object.assign(window.ASSETS||{},{"stash":{"u":"data:image/png;base64,' + $b64 + '","w":' + $FW + ',"h":' + $FH + ',"n":2,"hr":2}});'
[IO.File]::WriteAllText((Join-Path $root 'assets5.js'), $js, (New-Object System.Text.UTF8Encoding $false))
"frame ${FW}x${FH}, assets5.js $($js.Length) bytes"
