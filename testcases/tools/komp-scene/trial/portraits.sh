# portraits.sh RUN "FORM LABEL" "NAME=words; words" ...   one person in the open photo studio, each variant of eyes.lua set and photographed as LABEL_NAME
#   SEAT names the folder of the seat. GAZE, centimetres: the camera stands at the height of the eyes before a level head, 60 is good. studio.lua «away» comes before, a person follows the hero with the head.
#   MOOD, «happy 40»: a light smile and a kind look, the emotion of a talk. Without it the face is earnest.
#   Without GAZE the camera stands before the face, FAR, SIDE, UP, AIM in centimetres, 42 6 1 1.
#   Words beside those of eyes.lua: «lens DEGREES» and then «level CM» or «camera FAR SIDE UP AIM», 40 for a face, 16 for the eyes alone. «only» hides everything
#   but the eyeballs, for this person from there on. FORM «-» keeps the one who sits there, for more variants of a good pose.
#   The studio is open before, studio.lua «open 14 4.5 10». A variant costs one call of Lua and one picture. One series at a time: a second client takes its numbers away.
#   [TESTED: 2027-01-02 · d72rueyes82a and d72rubefore82b, nine people · testcases/reports/2027-01-02_coord82.md]
cd /d/work/ai_sandbox/KUMM || exit 1
export SEAT=${SEAT:?name the folder of the seat in .work}; RUN=$1; read -r F L <<< "$2"; shift 2
T=testcases/tools/komp-scene/trial P=.work/$SEAT/plays/M.play O=.work/$SEAT/portraits.out; mkdir -p .work/$SEAT/plays
S="bash $T/step.sh $RUN"
if ! mkdir .work/$SEAT/portraits.busy 2> /dev/null; then echo "STOP another series is open, .work/$SEAT/portraits.busy"; exit 1; fi
trap 'rmdir .work/$SEAT/portraits.busy' EXIT
if [ "$F" != - ]; then
  $S l $T/studio.lua next > /dev/null
  echo "cmd player.placeatme $F 1 150 0" > $P; $S p $P > $O 2>&1 || { echo "STOP $L"; tail -3 $O; exit 1; }
  sleep .5
  # A living head nods and lifts by itself: a pose whose eyes look more than 9 degrees up or down is taken anew, six times at most.
  for try in 1 2 3 4 5 6; do
    sleep 1; who=$($S l $T/studio.lua pose | head -1); [ -n "$MOOD" ] && { $S l $T/studio.lua "mood $MOOD" > /dev/null; sleep 1; }; sleep 1; $S l $T/studio.lua still > /dev/null
    if [ -z "$GAZE" ]; then echo "$who"; $S l $T/studio.lua "face ${FAR:-42} ${SIDE:-6} ${UP:-1} ${AIM:-1}" > /dev/null; break; fi
    said=$($S l $T/studio.lua "level $GAZE" | head -1); echo "$L ${said#* }"
    up=${said#*the eyes look }; up=${up%% *}; up=${up%.*}
    case ${up#-} in [0-9]) break ;; esac
  done
fi
for v in "$@"; do
  n=${v%%=*}; IFS=';' read -ra words <<< "${v#*=}"; order=
  for w in "${words[@]}"; do
    w=$(echo $w)
    case $w in
    "") ;;
    camera*) $S l $T/studio.lua "face ${w#camera }" > /dev/null ;;
    lens* | gaze* | level*) $S l $T/studio.lua "$w" > /dev/null ;;
    *) order="$order${order:+ ; }near $w" ;;
    esac
  done
  [ -n "$order" ] && $S l $T/eyes.lua "$order" | head -1 | cut -c1-260
  echo "shot ${L}_$n" > $P; $S p $P > $O 2>&1 || { echo "STOP ${L}_$n"; tail -3 $O; exit 1; }
done
echo "$(date +%T) done $L, operation $(cat .work/$SEAT/$RUN.n)"
