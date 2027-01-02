# One step of an open run, the number of the next operation lies in .work/SEAT/RUN.n and is kept here. SEAT as for trial.sh.
#   step.sh RUN p FILE.play          a case by play.py
#   step.sh RUN l FILE.lua [ARG]     one Lua read or press by lua_once.py, the answer is printed
#   step.sh RUN end                  the clean end by route_end.py, then the closing log of the start and the lease. A refusal ends it at once
# An English run wants TRIAL_LANG=en TRIAL_VOICE=original at every step, without them it is refused with «wrong Full variant» and nothing is sent.
# [NOT-TESTED] as this copy in a run, its refusals are seen. The same lines ran as .work/coord72/go.sh and end.sh in d53enfull72a and d54rucold72b, 195 operations, both ends with code 0, testcases/reports/2027-01-02_coord72.md
cd /d/work/ai_sandbox/KUMM || exit 1
export SEAT=${SEAT:?name the folder of the seat in .work} TEMP=D:/work/ai_sandbox/KUMM/.work/tmp TMP=D:/work/ai_sandbox/KUMM/.work/tmp
O=.work/$SEAT S=testcases/tools/komp-scene run=$1 what=$2 file=$3
n=$(cat "$O/$run.n" 2>/dev/null || echo 1)
case $what in
p) bash $S/trial.sh play "$run" "$n" "$file"; code=$?; next=$(sed -n 's/^next //p' "$O/$(basename "$file" .play)_$n.log") ;;
l) python -B -I -X utf8 $S/trial/lua_once.py "$run" "$n" "$file" "$4" > $O/lua.out 2>&1; code=$?; cut -c1-1500 $O/lua.out; next=$(sed -n 's/^next //p' $O/lua.out) ;;
end)
  PYTHONPATH="$S;testcases/tools" python -B -X utf8 $S/route_end.py "$run" "$n" --copies "$O/pair_$run" --voice "${TRIAL_VOICE:-SynthVoiceRu}" || exit 1
  for i in $(seq 1 90); do [ -e "$O/${run}_start.code" ] && break; sleep 1; done
  echo "code $(cat "$O/${run}_start.code")"; tail -3 "$O/${run}_start.log" | cut -c1-200
  node D:/work/ai_sandbox/_tools/machine-lock.mjs status; exit ;;
*) sed -n 1,6p $S/trial/step.sh; exit 1 ;;
esac
[ -n "$next" ] && echo "$next" > "$O/$run.n"
exit "$code"
