# 19.12 night: music bed for storm_he_v2 (new text teaser, no new voice). Same track and start as storm_he (mixkit-83 from 22.5), T=34.04.
set -x
mkdir -p out/ci/storm_he_v2
S17=/tmp/s17 python3 tools/reel/music.py 34.04 mixkit-83 | tee out/ci/storm_he_v2/music.log
cp /tmp/s17/tip1/music.wav out/ci/storm_he_v2/music.wav
ls -la out/ci/storm_he_v2
