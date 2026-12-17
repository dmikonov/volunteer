# 18.12 night: fix sets_he_notease (no new voice): L4 without 1-2-3 badges, app tile without glow frame, finale = surfer rides, brighter frames. Audio untouched.
set -e
cd /tmp/media; W=${1:?work dir}; S=out/ci/d08/src; O=out/ci/sets_he/ov; IN=out/ci/sets_he_notease/reel_sets_he_notease.mp4; D=out/ci/sets_he_v2; mkdir -p $D $W
ffmpeg -v error -y -ss 4.5 -i app-screens/forecast/forecast_he_period.mp4 -vf "crop=296:398:676:876,scale=592:-1" -frames:v 1 $W/tile.png
python3 - $W <<'P'
import sys
from PIL import Image, ImageDraw
im=Image.open(sys.argv[1]+'/tile.png').convert('RGB').crop((46,34,542,740)).resize((596,848),Image.LANCZOS)
m=Image.new('L',(596*4,848*4),0); ImageDraw.Draw(m).rounded_rectangle((0,0,596*4-1,848*4-1),104*4,fill=255)
im.putalpha(m.resize((596,848),Image.LANCZOS)); im.save(sys.argv[1]+'/card.png')
g=Image.open('out/ci/sets_he/ov/GRAD.png').convert('RGBA'); a=g.getchannel('A').point(lambda v:int(v*.6)); g.putalpha(a); g.save(sys.argv[1]+'/grad.png')
P
EQ="eq=brightness=0.05:contrast=1.08:saturation=1.15:gamma=1.15"; ENC="-an -c:v libx264 -preset medium -crf 14 -pix_fmt yuv420p -r 25"
cut(){ echo "scale=-2:1920:flags=lanczos,crop=1080:1920:'max(0,min(iw-1080,($1)*iw-540))':0,fps=25,$EQ"; }
# L4 85 frames, L8 91, L9 53 ; m38939 is ~15 s long
ffmpeg -v error -y -ss 9.8 -i $S/m38939.mp4 -i $W/grad.png -i $O/TL4c.png -i $O/LOGO.png -filter_complex "[0:v]$(cut 0.42)[a];[a][1]overlay=0:0[b];[b][2]overlay=283:373[c];[c][3]overlay=50:232,format=yuv420p" -frames:v 85 $ENC $W/l4.mp4
ffmpeg -v error -y -ss 4.8 -i $S/m38939.mp4 -i $W/grad.png -i $O/TL8c.png -i $O/LOGO.png -i $W/card.png -filter_complex "[0:v]$(cut 0.42)[a];[a][1]overlay=0:0[b];[b][2]overlay=236:373[c];[c][3]overlay=50:232[d];[d][4]overlay=242:700,format=yuv420p" -frames:v 91 $ENC $W/l8.mp4
ffmpeg -v error -y -ss 12.3 -i $S/m38933.mp4 -i $W/grad.png -i $O/TL9c.png -i $O/LOGO.png -i $O/LST.png -filter_complex "[0:v]$(cut 0.42)[a];[a][1]overlay=0:0[b];[b][2]overlay=253:373[c];[c][3]overlay=50:232[d];[d][4]overlay=60:640,format=yuv420p" -frames:v 53 $ENC $W/l9.mp4
ffmpeg -v error -y -i $IN -i $W/l4.mp4 -i $W/l8.mp4 -i $W/l9.mp4 -filter_complex "[0:v]split=2[x][y];[x]trim=end_frame=174,setpts=PTS-STARTPTS,setsar=1[a];[y]trim=start_frame=259:end_frame=444,setpts=PTS-STARTPTS,eq=gamma=1.35:saturation=1.1:enable='gte(n,124)',setsar=1[b];[1:v]setpts=PTS-STARTPTS,setsar=1[p];[2:v]setpts=PTS-STARTPTS,setsar=1[q];[3:v]setpts=PTS-STARTPTS,setsar=1[r];[a][p][b][q][r]concat=n=5:v=1,fps=25,format=yuv420p[v]" -map "[v]" -map 0:a -c:a copy -c:v libx264 -preset medium -crf 17 -maxrate 12M -bufsize 24M -movflags +faststart $D/reel_sets_he_v2.mp4
ffmpeg -v error -y -i $D/reel_sets_he_v2.mp4 -c:v libx264 -preset medium -b:v 3500k -maxrate 5M -bufsize 8M -pix_fmt yuv420p -c:a copy -movflags +faststart $D/prev.mp4
