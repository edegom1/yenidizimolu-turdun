$ErrorActionPreference = 'Stop'
$ff = (Get-Command ffmpeg.exe).Source
$root = Split-Path $PSScriptRoot
$dir = Join-Path $root 'assets/s01e01'
$tmp = Join-Path $root 'tmp'
$counts = @(15,20,22,23,20,20,15)
$ids = @(0,60,188,256,340,445,512)
$entries = [System.Collections.Generic.List[string]]::new()
for ($i=0; $i -lt $ids.Count; $i++) {
  $clipName = "s01e01_clip_{0}.mp4" -f $ids[$i]
  $clip = Join-Path $tmp $clipName
  if (-not (Test-Path $clip)) { throw "Missing character animation clip: $clip" }
  for ($j=0; $j -lt $counts[$i]; $j++) { $entries.Add("file '$clipName'") }
}
$list = Join-Path $tmp 's01e01_concat.txt'
$entries | Set-Content -Encoding ascii $list
$silent = Join-Path $tmp 's01e01_character_video_silent.mp4'
Push-Location $tmp
try { & $ff -y -hide_banner -loglevel error -f concat -safe 0 -i 's01e01_concat.txt' -c copy -an 's01e01_character_video_silent.mp4' }
finally { Pop-Location }
if ($LASTEXITCODE -ne 0) { throw 'Scene clip assembly failed' }
& $ff -y -hide_banner -loglevel error -i $silent -i (Join-Path $dir 's01e01_dialogue.flac') -i (Join-Path $dir 's01e01_ambience.flac') -i (Join-Path $dir 's01e01_sfx.flac') -filter_complex '[1:a]volume=1[d];[2:a]volume=0.22[b];[3:a]volume=0.55[s];[d][b][s]amix=inputs=3:duration=longest:normalize=0,loudnorm=I=-16:TP=-1.5:LRA=11[a]' -map 0:v -map '[a]' -c:v copy -c:a aac -b:a 160k -t 540 -movflags +faststart (Join-Path $dir 's01e01_episode_animation.mp4')
if ($LASTEXITCODE -ne 0) { throw 'Final episode audio mux failed' }
