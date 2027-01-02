# loads.sh RUN   the real path of bug 341 with the module of the build: a save on the spot of the tree at place 1, made without it, then loaded
# into the same world, once more with the tree standing, and out of another world. Each time he has to stand 419 cm from the trunk on his feet.
cd /d/work/ai_sandbox/KUMM || exit 1
export TEMP=D:/work/ai_sandbox/KUMM/.work/tmp TMP=D:/work/ai_sandbox/KUMM/.work/tmp
O=.work/${SEAT:-coord71} R=$1 K=testcases/tools/komp-tree T=testcases/tools/komp-scene/trial XY="36350 -209655"
LOG=/d/Games/Oblivion/Oblivion_Remastered/OblivionRemastered/Binaries/Win64/ue4ss/UE4SS.log
go() { bash $O/go.sh $R "$@"; }
say() { grep -a "ChristmasTree\]" $LOG | tail -${1:-2} | cut -c13-24,35-170; }
where() { for i in 1 2; do go l testcases/tools/komp-tree/hero.lua "$XY" | head -1; [ $i = 1 ] && sleep 2; done; }
printf '%s\n' "cmd tgm" "window world" "go coc BrumaExterior" "dry" "window world" > $O/plays/TOBRUMA2.play
go p $O/plays/TOBRUMA2.play | tail -1; say 1
for point in "36380 -209690 37332" "36550 -209490 37220"; do
  echo "== the save at $point"
  go l $K/fell.lua | head -1
  go l testcases/tools/komp-tree/inside.lua "$point 180" | head -1; sleep 2; go l testcases/tools/komp-tree/hero.lua "$XY" | head -1
  go l $T/quick.lua save | head -1; sleep 7
  echo "-- loaded, the tree is gone"; go l $T/quick.lua load | head -1; sleep 9; where; say
  echo "-- loaded again, the tree stands"; go l $T/quick.lua load | head -1; sleep 9; where; say
done
echo "-- loaded out of another world"
printf '%s\n' "window world" "go coc ICMarketDistrictTheMainIngredient" "window world" > $O/plays/AWAY.play; go p $O/plays/AWAY.play | tail -1
go l $T/quick.lua load | head -1; sleep 12; where; say
date +%T
