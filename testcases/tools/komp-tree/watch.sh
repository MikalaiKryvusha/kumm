# watch.sh RUN TRIAL.lua PLACE X Y LABEL [SECONDS]   the tree of TRIAL at one place in the evening hour that is now, the ways of the people round it
cd /d/work/ai_sandbox/KUMM || exit 1
export TEMP=D:/work/ai_sandbox/KUMM/.work/tmp TMP=D:/work/ai_sandbox/KUMM/.work/tmp
O=.work/${SEAT:-coord71} R=$1 K=testcases/tools/komp-tree; go() { bash $O/go.sh $R "$@"; }
M=.work/ft_060_d16/github/mods/KrinikOblivionChristmasTree/Scripts/main.lua
go l $2 | head -1 | cut -c1-130
go l $K/walkers.lua "start $4 $5 25" | head -1; sleep ${7:-65}
go l $K/walkers.lua cells > $O/cells_$6.txt; go l $K/walkers.lua "paths 500" > $O/paths_$6.txt; go l $K/walkers.lua stop | head -1
python -B -X utf8 $K/walked.py $M $3 $O/cells_$6.txt > $O/walked_$6.txt; tail -1 $O/walked_$6.txt
python -B -X utf8 $K/crown_walk.py $M $O/cells_$6.txt | tail -1
head -1 $O/paths_$6.txt | tr '|' '\n' | cut -c1-90 | head -12; date +%T
