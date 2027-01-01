# cams.sh N NAME "X Y Z YAW PITCH" ...   4K pictures from free points and one sheet
export SEAT=coord61
R=${RUN:-d40rubreath61a}
n=$1 name=$2; shift 2
cd D:/work/ai_sandbox/KUMM
i=0; list=(); f=""; g=""; lay=""
for v in "$@"; do
  python -B -X utf8 testcases/tools/komp-scene/trial/lua_once.py $R $n .work/coord61/cam.lua "$v" | head -1 | cut -c1-90; n=$((n+1))
  sleep ${WAIT:-1}
  echo "shot $name$((i+1))" > .work/coord61/_look.play
  bash testcases/tools/komp-scene/trial.sh play $R $n .work/coord61/_look.play > .work/coord61/_look.txt; n=$(sed -n 's/^next //p' .work/coord61/_look.txt | tail -1)
  list+=(-i .work/plays/$R/$name$((i+1)).webp); f="$f[$i:v]scale=960:-2[a$i];"; g="$g[a$i]"; lay="$lay$( [ $i -gt 0 ] && echo '|' )$((i%2*960))_$((i/2*540))"
  i=$((i+1))
done
if [ $i -gt 1 ]; then ffmpeg -hide_banner -loglevel error -y "${list[@]}" -filter_complex "$f${g}xstack=inputs=$i:layout=$lay:fill=black" -frames:v 1 -quality 86 .work/coord61/_$name.webp
else ffmpeg -hide_banner -loglevel error -y "${list[@]}" -vf scale=1600:-2 .work/coord61/_$name.webp; fi
echo next $n
