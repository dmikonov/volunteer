# 24.12 night: dropin_he/en (29.10, 41bfdcb) without the old spoken teaser (L11) + new silent teaser for 28.12
# (HE M17 murky water after rain on out/ci/d26/gen/rn_drain.mp4, EN E02 tide chart on out/ci/d26/gen/st_tide.mp4).
# Inputs in /tmp/w: reel_dropin_{he,en}.mp4, rn_drain.mp4, st_tide.mp4, LOGO.png (out/ci/dropin_he/ov), Rubik.ttf (appkit), m48.mp3 (out/ci/music/cand/01.mp3 = mixkit-48), tz_{he,en}.png (dropin_v2_teaser_ov.py)
cd /tmp/w; EQ="fps=25,setsar=1"
ffmpeg -v error -y -ss 0.3 -t 2.5 -i rn_drain.mp4 -i tz_he.png -filter_complex "[0:v]scale=1080:1920:flags=lanczos,unsharp=5:5:0.6,$EQ[a];[a][1]overlay=0:0,format=yuv420p" -an -c:v libx264 -preset veryfast -crf 16 tail_he.mp4
ffmpeg -v error -y -ss 1 -t 2.5 -i st_tide.mp4 -i tz_en.png -filter_complex "[0:v]scale=1080:1920,eq=saturation=1.1:contrast=1.05,$EQ[a];[a][1]overlay=0:0,format=yuv420p" -an -c:v libx264 -preset veryfast -crf 16 tail_en.mp4
mk(){ in=$1; tail=$2; cut=$3; out=$4; g=$5
ffmpeg -v error -y -t $cut -i $in -i $tail -i LOGO.png -ss 8 -t 3.4 -i m48.mp3 -filter_complex "[0:v]setsar=1,fps=25,format=yuv420p[v0];[1:v]setsar=1,fps=25[t];[t][2]overlay=50:232,format=yuv420p[v1];[v0][v1]xfade=transition=fade:duration=0.3:offset=$(python3 -c "print(round($cut-0.3,2))")[v];[3:a]volume=${g}dB,afade=t=in:d=0.3,afade=t=out:st=2.6:d=0.6,aresample=48000[m];[0:a]aresample=48000,afade=t=out:st=$(python3 -c "print(round($cut-0.5,2))"):d=0.5[a0];[a0][m]acrossfade=d=0.6[a]" -map "[v]" -map "[a]" -c:v libx264 -preset veryfast -crf 17 -maxrate 12M -bufsize 24M -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart $out
ffmpeg -v error -y -i $out -c:v libx264 -preset veryfast -b:v 3500k -maxrate 5M -bufsize 8M -pix_fmt yuv420p -c:a copy -movflags +faststart ${out%.mp4}_prev.mp4; }
mk reel_dropin_he.mp4 tail_he.mp4 23.35 reel_dropin_he_v2.mp4 -6
mk reel_dropin_en.mp4 tail_en.mp4 32.0 reel_dropin_en_v2.mp4 -6
