#!/bin/bash
set -e
F=/Users/kumarsatvik/Documents/GitHub/portfolio_2/docs/08-x-interaction-picks/films
O=/Users/kumarsatvik/Documents/GitHub/portfolio-wt-bio/static/bio/media
FPS=${FPS:-30}
enc() { # src out w h audio(0/1) postert
  local a="-an"; [ "$5" = 1 ] && a="-c:a aac -b:a 128k -ac 2"
  ffmpeg -nostdin -y -v error -i "$1" -vf "scale=$3:$4:flags=lanczos,fps=$FPS,format=yuv420p" -c:v libx264 -preset slow -crf 26 -profile:v high -movflags +faststart $a "$O/$2.mp4"
  ffmpeg -nostdin -y -v error -ss "${6:-0}" -i "$1" -frames:v 1 -vf "scale=$3:$4:flags=lanczos" "$O/$2.png" && cwebp -quiet -q 72 "$O/$2.png" -o "$O/$2.webp" && rm "$O/$2.png" # this ffmpeg has no libwebp
}
enc "$F/s20-draw-along/reel/out/reel-v8b/tile-15.mp4" draw 720 1280 0 4.6
enc "$F/s19-heron-breakdown/out/s19-heron-breakdown-read.mp4" heron-breakdown 720 1280 0
enc "$F/s17-heron/out/heron-vscode.mp4" heron 720 1280 0
enc "$F/s11-tilt/out/s11-tilt-graded.mp4" game-over 720 720 0
enc "$F/s6-object-loops/out/eye-spy.mp4" watching 720 720 0
enc "$F/s5-clay-cat/cats/curl-calm/out/s5-cat-curl-calm.mp4" break-time 720 720 0
enc "$F/post/purifier/purifier-post.mp4" purifier 720 720 0
enc "$F/post/round2/sun-switch.mp4" darkmode 720 720 0
for s in 01-toggle 02-checkbox 03-slider 04-radio 05-stepper 06-segment 07-all; do enc "$F/post/round2/two-inks-edges/$s.mp4" "ink-$s" 720 720 0; done
for s in 01-thinking 02-finding 03-scanning 04-saving 05-connecting 08-uploading 07-sending 06-checking 09-waiting 10-all; do enc "$F/post/carousel/$s.mp4" "loading-$s" 720 720 0; done
enc /Users/kumarsatvik/Documents/GitHub/session-pulse/cuts/keep-working-x-small.mp4 keep-working 1280 720 1 0.05
