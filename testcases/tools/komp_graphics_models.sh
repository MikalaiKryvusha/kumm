# All Lua models of KrinikOblivionGraphics, whole and with broken copies, no game: komp_graphics_models.sh <folder Scripts of the module>
# Exit 1 when one is red. A broken run says nothing while the whole run of the same model is red, so it is left out then.
S=${1:?the folder Scripts of the module}
T=$(dirname "$0")
red=0
for one in "first272 main" "level257 main" "numeric258 main -" "sow166 main" "hands182 main" "menu166 menu" "plants182 plants"; do
  set -- $one
  out=$(lua "$T/komp_$1.lua" "$S/$2.lua" 2>&1); code=$?
  echo "$1 · exit $code · $(echo "$out" | tail -1 | cut -c1-150)"
  if [ $code != 0 ]; then red=1; echo "$out" | head -3; continue; fi
  [ "$3" = "-" ] && continue
  out=$(lua "$T/komp_$1.lua" "$S/$2.lua" broken 2>&1); code=$?
  echo "$1 broken · exit $code · $(echo "$out" | grep -c '^caught\|^red as') copies caught"
  if [ $code != 0 ]; then red=1; echo "$out" | grep -v '^caught\|^red as' | head -3; fi
done
exit $red
