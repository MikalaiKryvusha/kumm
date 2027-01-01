# close_game.ps1 PID   closes the game of a trial run by its id and nothing else, a process of another name is left alone. [TESTED: 2027-01-01 · d35rukit57d, d35enkit57e · testcases/reports/2027-01-01_coord57.md]
param([Parameter(Mandatory)][int]$Id)
$game = Get-Process -Id $Id -ErrorAction SilentlyContinue
if (-not $game) { "the game $Id has ended already"; exit 0 }
if ($game.ProcessName -notlike 'OblivionRemastered*') { "$Id is $($game.ProcessName)"; exit 1 }
Stop-Process -Id $Id -Confirm:$false
"closed $Id"
