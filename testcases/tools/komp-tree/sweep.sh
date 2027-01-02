# sweep.sh RUN MAIN.lua PLACE [SECONDS]   the module of MAIN at one place: the ground without the tree, then the hero at every point, the bad ones are printed
cd /d/work/ai_sandbox/KUMM || exit 1
export TEMP=D:/work/ai_sandbox/KUMM/.work/tmp TMP=D:/work/ai_sandbox/KUMM/.work/tmp
O=.work/${SEAT:-coord71} R=$1 P=$3; go() { bash $O/go.sh $R "$@"; }
T=$O/trial_sweep.lua; python -B -X utf8 testcases/tools/komp-tree/mod_trial.py $2 $T place=$P || exit 1
read -r x y z points <<< "$(python -B -X utf8 testcases/tools/komp-tree/sweep_points.py $2 $P)"
go l $T clear | head -1; go l testcases/tools/komp-tree/fell.lua | head -1
go l testcases/tools/komp-tree/sweep.lua "ground $x $y $((z + 560)) $points" | head -1
go l $T | head -1 | cut -c1-150
go l testcases/tools/komp-tree/sweep.lua "run ${4:-4}" | head -1
for i in $(seq 1 40); do sleep 4; a=$(go l testcases/tools/komp-tree/sweep.lua read | head -1); echo "$a" | grep -q "over true" && break; done
echo "$a" | tr '|' '\n'; date +%T
