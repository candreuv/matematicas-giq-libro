#!/bin/bash
# poster.sh file.py Scene outname: GIF que empieza 1.5 s en el fotograma final (portada) y luego reproduce el vídeo
set -e
v=media/videos/${1%.py}/630p15/$2.mp4
ffmpeg -y -loglevel error -sseof -0.1 -i $v -frames:v 1 /tmp/last_$3.png
ffmpeg -y -loglevel error -loop 1 -t 1.5 -framerate 15 -i /tmp/last_$3.png -i $v -filter_complex "[0:v]format=yuv420p,setsar=1[a];[1:v]format=yuv420p,setsar=1[b];[a][b]concat=n=2:v=1[c]" -map "[c]" -r 15 /tmp/pp_$3.mp4
ffmpeg -y -loglevel error -i /tmp/pp_$3.mp4 -vf "fps=12,scale=840:-1:flags=lanczos,palettegen=max_colors=160:stats_mode=full" /tmp/pal_$3.png
ffmpeg -y -loglevel error -i /tmp/pp_$3.mp4 -i /tmp/pal_$3.png -lavfi "fps=12,scale=840:-1:flags=lanczos[x];[x][1:v]paletteuse=dither=bayer:bayer_scale=5" /tmp/t_$3.gif
gifsicle -O3 --lossy=70 /tmp/t_$3.gif -o $3_final.gif
ls -la $3_final.gif
