# recover.sh RUN BUILD "WHAT HAPPENED"   after a run that did not end by itself, the steps of four recoveries of 1 January 2027 in one command:
# the game of this very run is closed by its id, the guard brings the saves back, settings and every file of BUILD are verified, the lease is free.
# TRIAL_LANG and TRIAL_VOICE name the edition as for trial.sh. [TESTED: 2027-01-01 · d35rukit57d · testcases/reports/2027-01-01_coord57.md]
export KUMM_ROOT=D:/work/ai_sandbox/KUMM
cd $KUMM_ROOT || exit 1
side=.work/coord33/runs/$1 S=testcases/tools/komp-scene LOCK=D:/work/ai_sandbox/_tools/machine-lock.mjs
node $LOCK status | grep -q "KOMP_$1 " || { echo "another lease"; exit 1; }
pid=$(tr -dc 0-9 < $side/game.txt) && [ -n "$pid" ] || { echo "no id of the game"; exit 1; }
pwsh -NoProfile -NonInteractive -File $S/trial/close_game.ps1 "$pid" || exit 1
# A game that ended before its world leaves the launcher of the run open, d47ruloads68b, and the settings are not read beside it.
[ -s $side/launcher.txt ] && pwsh -NoProfile -NonInteractive -Command "Get-Process -Id $(tr -dc 0-9 < $side/launcher.txt) -ErrorAction Ignore | Where-Object ProcessName -like 'KrinikOblivionLauncher*' | ForEach-Object { Stop-Process -Id \$_.Id -Confirm:\$false; 'launcher of the run closed' }"
for i in $(seq 1 60); do [ -e $side/verified.txt ] && break; sleep 1; done
python -B -X utf8 $S/route_recover.py "$1" "$3" 2>&1 | tail -1
# The sentence in "WHAT HAPPENED" has to be a whole one, route_recover.py refuses a few words and everything behind it then fails, d71rueyes81b.
# A refusal leaves the launcher of the run and the receiver of the stand in the game folder, so the lease stays then, d47ruloads69e.
back=${PIPESTATUS[0]}; [ -e .work/coord33/$1/recovered.txt ] && back=0
python -B -I -X utf8 testcases/tools/komp_settings_backup.py verify --who kumm-pack15 || exit 1
python -B -I -X utf8 $S/trial/verify_install.py "$2" "${TRIAL_LANG:-ru}" "${TRIAL_VOICE:-SynthVoiceRu}" | tail -1
verified=${PIPESTATUS[0]}
# The start of this run waits for a game that is gone, six processes stayed behind every series on 1 January 2027. They end by their ids, the game's own start alone,
# never another run: the name of the run and the name of one of the four waiting scripts both stand in the command line.
pwsh -NoProfile -NonInteractive -Command "Get-CimInstance Win32_Process | Where-Object { \$_.ProcessId -ne \$PID -and \$_.CommandLine -match '$1(\W|\$)' -and \$_.CommandLine -match 'trial\.sh start |start19\.ps1|stand19\.py start|manual19\.py inside' } | ForEach-Object { Stop-Process -Id \$_.ProcessId -Confirm:\$false -ErrorAction SilentlyContinue; 'ended ' + \$_.ProcessId }" | wc -l | sed 's/$/ waiting processes of the start ended/'
[ "$back" = 0 ] || { echo "HOLD, the lease stays: the run is not recovered"; exit 1; }
[ "$verified" = 0 ] && node $LOCK release --who kumm-pack15
