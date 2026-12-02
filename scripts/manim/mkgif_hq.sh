#!/bin/bash
# usage: mkgif_hq.sh file.py Scene outname  (GIF de 840 px, 128 colores, para escenas 3D)
set -e
manim -qh --fps 15 -r 1120,630 $1 $2 >/tmp/manim_$3.log 2>&1 || { tail -20 /tmp/manim_$3.log; exit 1; }
v=media/videos/${1%.py}/630p15/$2.mp4
ffmpeg -y -loglevel error -sseof -0.1 -i $v -frames:v 1 last_$3.png
ffmpeg -y -loglevel error -i $v -vf "fps=12,scale=840:-1:flags=lanczos,palettegen=max_colors=160:stats_mode=full" pal_$3.png
ffmpeg -y -loglevel error -i $v -i pal_$3.png -lavfi "fps=12,scale=840:-1:flags=lanczos[x];[x][1:v]paletteuse=dither=bayer:bayer_scale=5" t_$3.gif
gifsicle -O3 --lossy=70 t_$3.gif -o $3.gif
ls -la $3.gif
