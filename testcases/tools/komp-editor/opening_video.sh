#!/usr/bin/env bash
# Opening video (bug 199, run 36). Usage: bash testcases/tools/komp-editor/opening_video.sh <name>, the game on the title screen.
# Run 36 of bug 199 (Nikolai 2026-12-20 00:07: F missing at «Открыть статистику» on «Раса» for ~1 s at the opening): 60 fps video of the
# footer strip (bottom 200 px of the 4K screen) from the movie skip until the editor has been open for a while; start time printed, so the
# frames can be lined up with the mod's log lines («keyboard pages» = the mod's key layer added, «Character editor ready»).
cd /d/work/ai_sandbox/KUMM || exit 2
O=D:/work/ai_sandbox/KUMM/.work/komp-editor/${1:-video}
mkdir -p "$O"
call() { python -B -I -X utf8 testcases/tools/komp-editor/call.py "$@" 2>&1 | tail -1 | cut -c1-80; }
# PROBE=<action> (run 39): one remote action called on the title screen before the new game and again after the video, its reply printed
# whole — e.g. PROBE=kcsopenlog registers the opening timeline hooks, then returns the timeline.
python -B -I -X utf8 testcases/tools/komp-scene/scene.py wait TitleScreen --timeout 60 2>&1 | tail -1
[ -n "$PROBE" ] && echo "probe before: $(python -B -I -X utf8 testcases/tools/komp-editor/call.py "$PROBE" reset 2>&1 | tail -1)" \
  && echo "probe hooks: $(python -B -I -X utf8 testcases/tools/komp-editor/call.py "$PROBE" 2>&1 | tail -1 | cut -c1-200)"
echo "titleclick: $(call titleclick)"; sleep 5
echo "newgame: $(call newgame)"; sleep 3
python -B -I -X utf8 -c "import sys;sys.path.insert(0,'D:/work/ai_sandbox/KUMM/testcases/tools/komp-scene');import scene;print('message:',scene.send('message',open('D:/work/ai_sandbox/KUMM/.work/tmp/msg_newgame.txt',encoding='utf-8').read())[:20])"
sleep 8
ffmpeg -loglevel error -y -f gdigrab -framerate 60 -offset_x 0 -offset_y 1960 -video_size 3840x200 -draw_mouse 0 -t 45 -i desktop \
  -c:v libx264 -preset ultrafast -crf 14 "$O/footer.mp4" &
FF=$!
sleep 0.5
echo "video start: $(date '+%H:%M:%S.%N' | cut -c1-12)"
echo "skipintro: $(call skipintro) at $(date '+%H:%M:%S.%N' | cut -c1-12)"
wait $FF
echo "video done"
[ -n "$PROBE" ] && python -B -I -X utf8 testcases/tools/komp-editor/call.py "$PROBE" 2>&1 | tail -1 > "$O/probe.txt" && echo "probe after: $O/probe.txt"
grep -a -i "CharacterSaver\]" "D:/Games/Oblivion/Oblivion_Remastered/OblivionRemastered/Binaries/Win64/ue4ss/UE4SS.log" | tail -3 | cut -c1-120
