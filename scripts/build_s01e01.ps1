# Build the rigged 2D character episode from Blender clips and FFmpeg.
$ErrorActionPreference = 'Stop'
$root = Split-Path $PSScriptRoot
$blender = 'C:\Program Files\Blender Foundation\Blender 5.3\blender.exe'
if (-not (Test-Path $blender)) { throw "Install Blender 5.3 first: $blender" }
New-Item -ItemType Directory -Force (Join-Path $root 'tmp') | Out-Null
$times = @(0,60,188,256,340,445,512)
for ($i=0; $i -lt $times.Count; $i++) {
  $t = $times[$i]
  $log = Join-Path $root ("tmp/s01e01_clip_{0}.log" -f $t)
  & $blender -b -t 8 --python (Join-Path $PSScriptRoot 's01e01_blender.py') -- --clip $t *> $log
  if ($LASTEXITCODE -ne 0) { Get-Content $log -Tail 30; throw "Render failed at $t seconds" }
}
& (Join-Path $PSScriptRoot 'finalize_s01e01.ps1')

