# aside.sh RUN MAIN.lua PLACE DX DY   the hero stands DX DY from the trunk without a tree, then the module comes: where is he at once and 3 s later
cd /d/work/ai_sandbox/KUMM || exit 1
export TEMP=D:/work/ai_sandbox/KUMM/.work/tmp TMP=D:/work/ai_sandbox/KUMM/.work/tmp
O=.work/${SEAT:-coord71} R=$1 P=$3; go() { bash $O/go.sh $R "$@"; }
T=$O/trial_aside.lua; python -B -X utf8 testcases/tools/komp-tree/mod_trial.py $2 $T place=$P || exit 1
read -r x y z points <<< "$(python -B -X utf8 testcases/tools/komp-tree/sweep_points.py $2 $P 2>/dev/null)"
go l $T clear | head -1; go l testcases/tools/komp-tree/fell.lua | head -1
go l testcases/tools/komp-tree/inside.lua "$((x + $4)) $((y + $5)) $((z + 190)) 90" | head -1; sleep 1.5
go l testcases/tools/komp-tree/hero.lua "$x $y" | head -1
go l $T | head -1 | cut -c1-220
go l testcases/tools/komp-tree/hero.lua "$x $y" | head -1; sleep 2; go l testcases/tools/komp-tree/hero.lua "$x $y" | head -1; date +%T
