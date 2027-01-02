# A trial build on the protected stand, Full RU SynthVoiceRu, one command a step. SEAT names the folder of the seat in .work, coord063 by default.
#   trial.sh accept SOURCE dNN SHA256     the build of the composer becomes .work/komp051/dNN, linked, every file compared, its digest pinned
#   trial.sh start RUN [FROM TO]          lease, settings copies, the switch FROM TO by the launcher, the binding, Play, the menu by its words. About 3 minutes
#   trial.sh play RUN N FILE.play ...     plays one after another, ends at the first stop
#   trial.sh home RUN dNN "WORDS"         after the run: recovery when it did not end by itself, dNN verified, d20 back and verified, the lease free
#   trial.sh lang dNN [FROM]               the same build in Russian again, or as TRIAL_LANG and TRIAL_VOICE say, verified, no start of the game. FROM: the build that is
#                                          installed now, dNN takes its place. For a build that differs in texts alone
# RUN is dNNru and two to twenty small letters or digits, a new name every time. End a run by route_end.py.
# TRIAL_LANG=en TRIAL_VOICE=original plays the English edition, RUN is dNNen then. FROM and TO may be the same build, the switch changes the language alone.
# [TESTED: 2026-12-30 · d22 accept, protected Play, words, travel, exit and verified d20 restoration · testcases/reports/2026-12-30_coord51.md]
export KUMM_ROOT=D:/work/ai_sandbox/KUMM TEMP=D:/work/ai_sandbox/KUMM/.work/tmp TMP=D:/work/ai_sandbox/KUMM/.work/tmp
# Windows PowerShell must load its own Utility module when Git Bash was
# launched by PowerShell 7. Limit this to the trial and its children.
unset PSModulePath PSMODULEPATH
R=$KUMM_ROOT T=testcases/tools/komp-scene/trial O=.work/${SEAT:-coord063} S=testcases/tools/komp-scene
L=${TRIAL_LANG:-ru} V=${TRIAL_VOICE:-SynthVoiceRu}
LOCK=D:/work/ai_sandbox/_tools/machine-lock.mjs GAME=D:/Games/Oblivion/Oblivion_Remastered/.komp
D20=db5d91377e27c16f8265782e8609668e6c3c73daacceb7511b25dcbc67287bcb
cd $R && mkdir -p $O || exit 1
stop() { echo "STOP $1 $(date '+%T')"; exit 1; }
pin() { [ "$1" = d20 ] && echo $D20 || cat ".work/komp051/$1/accepted.sha256"; }
saved() { python -B -I -X utf8 testcases/tools/komp_settings_backup.py $1 --who kumm-pack15; }
switch() {  # FROM TO BACKUP LOG
  powershell.exe -NoProfile -NonInteractive -Command "[Console]::OutputEncoding=[Text.UTF8Encoding]::new(); & '$R/testcases/tools/komp_switch.ps1' -Pack '$R/.work/komp051/$2' -Expect '$(pin $1)' -Edition full -Lang $L -Voice $V -Backup '$3' -Apply" > $4 2>&1 || { tail -8 $4; stop switch; }
  tail -1 $4 | grep "^after: .* recipe $(pin $2 | cut -c1-12) verified" || stop "not verified"
  # A copy of the settings carries the number of the installed build, a switch asks for a new one. Only when nothing else differs, both older copies stay.
  { python -B -X utf8 $T/settings_same.py .work/owner_settings/kept_$(basename $3) && saved capture && saved verify; } || stop "settings copy"
}
what=$1 run=$2
case $what in
accept) python -B -X utf8 $T/accept.py $2 $3 $4 ;;
start)
  from=$3 to=$4 pair=$O/pair_$run cand=.work/coord47/routes47/candidates/$run side=.work/coord33/runs/$run
  [ -e "$pair" ] && stop "this name was used"
  node $LOCK take --who kumm-pack15 --what "KOMP_$run" --minutes 90 || stop lease
  python -B -I -X utf8 -c "import sys; sys.path.insert(0,'$S'); import route_fixed as f; print('originals', len(f.originals()))" || stop originals
  { saved capture && saved verify; } || stop settings
  mkdir -p F:/ai_sandbox/KUMM_TEMP/${SEAT:-coord063}
  [ -n "$to" ] && switch $from $to F:/ai_sandbox/KUMM_TEMP/${SEAT:-coord063}/back_$run $O/$run.apply
  cmp $GAME/installation.json $GAME/installation.copy.json || stop "different receipts"
  mkdir $pair && cp $GAME/installation.json $GAME/installation.copy.json $pair/ || stop pair
  sha=$(sha256sum $pair/installation.json | cut -c1-64); echo $sha > $O/$run.sha
  python -B -I -X utf8 $S/route_fixed.py window $run $L || stop window
  python -B -I -X utf8 $S/route_stand.py bind $run $L --voice $V --copies $R/$pair --sha $sha > $O/$run.bind || stop bind
  python -B -X utf8 $cand/stand19.py digest > $O/$run.digest 2>&1 & a=$!
  python -B -X utf8 $cand/stand19.py dry > $O/$run.dry 2>&1 & b=$!
  wait $a || stop digest; wait $b || stop dry
  python -B -X utf8 $cand/stand19.py prepare $run | tail -1
  [ ${PIPESTATUS[0]} = 0 ] || stop prepare
  ( powershell.exe -NoProfile -NonInteractive -File $cand/start19.ps1 > $O/${run}_start.log 2>&1; echo $? > $O/${run}_start.code ) &
  # The wait lives only as long as the start itself, a refusal ends both at once.
  over() { [ -e "$O/${run}_start.code" ] && { tail -12 $O/${run}_start.log; stop "the start ended with $(cat $O/${run}_start.code)"; }; }
  for i in $(seq 1 480); do over; [ -e $side/labels_requested.json ] && break; sleep .5; done
  python -B -I -X utf8 $S/route_load.py words $run $L --voice $V --copies $R/$pair --sha $sha --wait 120 || stop menu
  for i in $(seq 1 240); do over; [ -e $side/world19.json ] && break; sleep .5; done
  [ -e $side/world19.json ] && echo "world $(date '+%T'), the run lives 35 minutes" || stop "no world"
  wait
  [ "$(cat "$O/${run}_start.code")" = 0 ] || stop "abnormal exit" ;;
play)
  n=$3; shift 3
  for file in "$@"; do
    name=$(basename "$file" .play)_$n
    python -B -u -X utf8 $S/play.py $run "$file" --from $n --name $name --voice $V --copies $R/$O/pair_$run > $O/$name.log 2>&1; code=$?
    echo "== $(date '+%T') $name exit $code"; tail -25 $O/$name.log | cut -c1-230
    n=$(sed -n 's/^next //p' $O/$name.log)
    [ $code = 0 ] || exit "$code"
  done ;;
home)
  build=$3
  if node $LOCK status | grep -q FREE; then node $LOCK take --who kumm-pack15 --what "KOMP_$run" --minutes 30 || stop lease
  else
    node $LOCK status | grep -q "KOMP_$run " || stop "another lease"
    [ -e .work/coord33/$run/complete ] || [ -e .work/coord33/$run/recovered.txt ] || python -B -X utf8 $S/route_recover.py $run "$4" || stop recover
  fi
  saved verify && python -B -I -X utf8 $T/verify_install.py $build || stop trial
  switch $build d20 F:/ai_sandbox/KUMM_TEMP/${SEAT:-coord063}/home_$run $O/$run.home
  python -B -I -X utf8 $T/verify_install.py d20 || stop d20
  node $LOCK release --who kumm-pack15 && echo "home $(date '+%T')" ;;
lang)
  # The build in $2 stays, TRIAL_LANG and TRIAL_VOICE are put into the game of KRINIK, Russian without them. After every English run.
  # The same seat may take its own lease again and renames it by that. Under an open run its guard then finds another lease and leaves the
  # saves where they are, d40enfull60e. So the run ends first, route_end.py wants --voice original for an English one.
  node $LOCK status | grep -q FREE || stop "a run holds the lease, end it first"
  node $LOCK take --who kumm-pack15 --what "KOMP_lang_$2" --minutes 20 || stop lease
  { saved capture && saved verify; } || stop settings
  mkdir -p F:/ai_sandbox/KUMM_TEMP/${SEAT:-coord063}
  switch ${3:-$2} $2 F:/ai_sandbox/KUMM_TEMP/${SEAT:-coord063}/lang_$(date +%H%M%S) $O/lang_$2.log
  python -B -I -X utf8 $T/verify_install.py $2 $L $V || stop trial
  node $LOCK release --who kumm-pack15 ;;
*) sed -n 1,9p $S/trial.sh ;;
esac
