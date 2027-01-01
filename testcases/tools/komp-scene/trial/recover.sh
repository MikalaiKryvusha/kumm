# recover.sh RUN BUILD "WHAT HAPPENED"   after a run that did not end by itself, the steps of four recoveries of 1 January 2027 in one command:
# the game of this very run is closed by its id, the guard brings the saves back, settings and every file of BUILD are verified, the lease is free.
# TRIAL_LANG and TRIAL_VOICE name the edition as for trial.sh. [TESTED: 2027-01-01 · d35rukit57d · testcases/reports/2027-01-01_coord57.md]
export KUMM_ROOT=D:/work/ai_sandbox/KUMM
cd $KUMM_ROOT || exit 1
side=.work/coord33/runs/$1 S=testcases/tools/komp-scene LOCK=D:/work/ai_sandbox/_tools/machine-lock.mjs
node $LOCK status | grep -q "KOMP_$1 " || { echo "another lease"; exit 1; }
pid=$(tr -dc 0-9 < $side/game.txt) && [ -n "$pid" ] || { echo "no id of the game"; exit 1; }
pwsh -NoProfile -NonInteractive -File $S/trial/close_game.ps1 "$pid" || exit 1
for i in $(seq 1 60); do [ -e $side/verified.txt ] && break; sleep 1; done
python -B -X utf8 $S/route_recover.py "$1" "$3" 2>&1 | tail -1
python -B -I -X utf8 testcases/tools/komp_settings_backup.py verify --who kumm-pack15 || exit 1
python -B -I -X utf8 $S/trial/verify_install.py "$2" "${TRIAL_LANG:-ru}" "${TRIAL_VOICE:-SynthVoiceRu}" | tail -1
[ "${PIPESTATUS[0]}" = 0 ] && node $LOCK release --who kumm-pack15
