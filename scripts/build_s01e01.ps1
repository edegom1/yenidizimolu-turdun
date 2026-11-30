# Reproducible S01E01 2D motion-comic build (16:9, 1080p, 24 fps)
$ErrorActionPreference = 'Stop'
$ff = (Get-Command ffmpeg.exe).Source
$root = Split-Path $PSScriptRoot
$dir = Join-Path $root 'assets/s01e01'
$scenes = @(
  @{ name='s01e01_v01_village.jpg'; seconds=60; effect="drawbox=x='mod(t*48,1900)':y='mod(t*19+100,1040)':w=13:h=4:color=0xF4D58D@0.48:t=fill,drawbox=x='mod(t*35+430,1900)':y='mod(t*13+290,1040)':w=8:h=3:color=white@0.36:t=fill" },
  @{ name='s01e01_v02_water.jpg'; seconds=80; effect="drawbox=x='mod(t*75,1900)':y='390+25*sin(t*1.6)':w=56:h=3:color=0xC8F2E6@0.58:t=fill,drawbox=x='mod(t*54+530,1900)':y='570+18*sin(t*1.3)':w=38:h=3:color=white@0.42:t=fill" },
  @{ name='s01e01_v03_egg_discovery.png'; seconds=90; effect="drawbox=x='870+95*sin(t*0.7)':y=520:w=120:h=3:color=0x7DE6EA@0.18:t=fill" },
  @{ name='s01e01_v04_draft.jpg'; seconds=90; effect="drawbox=x='920+170*cos(t*0.9)':y='500+100*sin(t*0.9)':w=34:h=3:color=0x9CA66B@0.62:t=fill" },
  @{ name='s01e01_v05_shadow.jpg'; seconds=80; effect="drawbox=x='mod(t*22,2260)-240':y=0:w=240:h=1080:color=black@0.14:t=fill" },
  @{ name='s01e01_v06_bozkurt.jpg'; seconds=80; effect="drawbox=x='mod(t*115,1940)-40':y='400+15*sin(t*2)':w=54:h=4:color=0xB5EBFA@0.72:t=fill,drawbox=x='mod(t*86+710,1940)-40':y='650+12*sin(t*1.7)':w=37:h=3:color=white@0.54:t=fill" },
  @{ name='s01e01_v07_egg_glow.jpg'; seconds=60; effect="drawbox=x='860+140*sin(t*1.0)':y=525:w=180:h=2:color=0x55D7E8@0.22:t=fill" }
)
$inputs = @()
$graph = @()
for ($i=0; $i -lt $scenes.Count; $i++) {
  $scene = $scenes[$i]
  $duration = $scene.seconds
  if ($i -lt 6) { $duration += 0.6 }
  $inputs += @('-loop','1','-framerate','24','-t',[string]$duration,'-i',(Join-Path $dir $scene.name))
  $frames = $duration * 24
  $zoom = "[${i}:v]scale=1920:1080:force_original_aspect_ratio=increase,crop=1920:1080,zoompan=z='min(1+0.07*on/$frames,1.07)':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=1920x1080:fps=24,$($scene.effect),settb=AVTB,setpts=PTS-STARTPTS,format=yuv420p[v$i]"
  $graph += $zoom
}
$offsets = @(60,140,230,320,400,480)
$previous = 'v0'
for ($i=1; $i -lt 7; $i++) {
  $next = if ($i -eq 6) { 'vout' } else { "vx$i" }
  $graph += "[$previous][v$i]xfade=transition=dissolve:duration=0.6:offset=$($offsets[$i-1])[$next]"
  $previous = $next
}
$filter = $graph -join ';'
$audioGraph = '[7:a]volume=1[d];[8:a]volume=0.28[b];[9:a]volume=0.7[s];[d][b][s]amix=inputs=3:duration=longest:normalize=0,alimiter=limit=0.95,afade=t=out:st=535:d=5[a]'
$args = @('-y','-hide_banner','-loglevel','warning') + $inputs + @('-i',(Join-Path $dir 's01e01_dialogue.flac'),'-i',(Join-Path $dir 's01e01_ambience.flac'),'-i',(Join-Path $dir 's01e01_sfx.flac'),'-filter_complex',"$filter;$audioGraph",'-map','[vout]','-map','[a]','-c:v','libsvtav1','-preset','13','-crf','40','-g','48','-pix_fmt','yuv420p','-c:a','aac','-b:a','160k','-t','540','-movflags','+faststart',(Join-Path $dir 's01e01_episode_animation.mp4'))
& $ff @args
if ($LASTEXITCODE -ne 0) { throw "FFmpeg animation render failed: $LASTEXITCODE" }
