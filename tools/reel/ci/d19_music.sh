# 19.12 night: fetch mixkit-83 mp3 for storm_he_v2 (runner has no ffmpeg; mixing is done outside CI).
set -x
mkdir -p out/ci/storm_he_v2
curl -sSfL -A "Mozilla/5.0" -m 120 -o out/ci/storm_he_v2/m83.mp3 https://assets.mixkit.co/music/83/83.mp3
ls -la out/ci/storm_he_v2
