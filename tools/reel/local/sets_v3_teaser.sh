cd /tmp/w
mk(){ in=$1; tail=$2; ss=$3; out=$4; g=$5; D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 $in); OFF=$(python3 -c "print(round($D-0.3,2))")
ffmpeg -v error -y -i $in -i $tail -i LOGO.png -ss $ss -t 3.2 -i m83.mp3 -filter_complex "[0:v]setsar=1,fps=25,format=yuv420p[v0];[1:v]setsar=1,fps=25,eq=gamma=1.05:saturation=1.08[t];[t][2]overlay=50:232,format=yuv420p[v1];[v0][v1]xfade=transition=fade:duration=0.3:offset=$OFF[v];[3:a]volume=${g}dB,afade=t=out:st=2.4:d=0.6,aresample=48000[m];[0:a]aresample=48000[a0];[a0][m]acrossfade=d=0.8[a]" -map "[v]" -map "[a]" -c:v libx264 -preset veryfast -crf 17 -maxrate 12M -bufsize 24M -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart $out
ffmpeg -v error -y -i $out -c:v libx264 -preset veryfast -b:v 3500k -maxrate 5M -bufsize 8M -pix_fmt yuv420p -c:a copy -movflags +faststart ${out%.mp4}_prev.mp4; }
mk reel_sets_he_v2.mp4 tail_he.mp4 22.7 reel_sets_he_v3.mp4 -5
mk reel_sets_en_notease.mp4 tail_en.mp4 25.1 reel_sets_en_v3.mp4 -6
echo DONE
