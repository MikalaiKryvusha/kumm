# Switch the installed Krinik Oblivion Mod Pack to a local catalogue with the launcher's own transaction. [TESTED: 2026-12-22, testcases/reports/2026-12-22_komp042_game.md]
#
#   komp_switch.ps1 -Pack <folder with catalog.json and payload> -Expect <recipe installed now> [-Edition full|fixed] [-Lang ru|en] [-Voice id] [-Backup <new folder>] [-Apply]
#
# Without -Apply it only prints the plan. With -Apply it first copies the receipt and every file the plan replaces
# or removes into -Backup, then runs KompInstall of the installed launcher, then hashes the whole installation.
# Windows PowerShell 5.1. The game and the launcher must be closed. Take the machine lock first.
# -Beside <pid> lets a launcher window stay open that was started with KRINIK_LAUNCHER_DRY=1, its buttons do nothing.
# The launcher refuses a lower release number by design. To go back from a newer release use komp_restore.py.
param(
    [Parameter(Mandatory)][string]$Pack,
    [Parameter(Mandatory)][string]$Expect,
    [ValidateSet('full','fixed')][string]$Edition='full',
    [ValidateSet('ru','en')][string]$Lang='ru',
    [string]$Voice,
    [string]$Backup,
    [string]$Launcher,
    [int[]]$Beside=@(),
    [switch]$Apply
)
$ErrorActionPreference='Stop'
$game=(Resolve-Path 'D:/Games/Oblivion/Oblivion_Remastered').Path
$folder=(Resolve-Path $Pack).Path
$receipt="$game/.komp/installation.json"
if(Test-Path -LiteralPath "$game/.komp/restore.pending.json"){throw 'Unresolved restore. Inspect the transaction before switching.'}
if(Get-Process 'Oblivion*','KrinikOblivionLauncher*' -ErrorAction SilentlyContinue | Where-Object {$Beside -notcontains $_.Id}){throw 'The game or the launcher is running'}
if($Apply -and !$Backup){throw 'Name a new -Backup folder'}
if($Backup -and (Test-Path $Backup)){throw 'The backup folder already exists'}
$state0=Get-Content -Raw -Encoding utf8 -LiteralPath $receipt | ConvertFrom-Json
if(!$state0.recipeId.StartsWith($Expect) -or $Expect.Length -lt 8){throw "Installed recipe is $($state0.recipeId)"}
if(!$Launcher){
    $Launcher='D:/work/ai_sandbox/KUMM/.work/pack15/KrinikOblivionLauncher_0.6.0.exe'
    if(!(Test-Path -LiteralPath $Launcher -PathType Leaf) -or
       (Get-FileHash -LiteralPath $Launcher).Hash -ne 'D81083C0B9C33F13A0DDA4A8BD2FF2CEB9BA503FA7C7BB5C0E87BDC994E1BAF6'){
        throw 'The verified 0.6.0 launcher is unavailable. Specify -Launcher.'
    }
}
$env:KRINIK_LAUNCHER_STATE_DIR=(New-Item -ItemType Directory -Force "D:/work/ai_sandbox/KUMM/.work/tmp/launcher_state").FullName
$flags=[Reflection.BindingFlags]'Public,NonPublic,Static,Instance'
$asm=[Reflection.Assembly]::LoadFile((Resolve-Path $Launcher).Path)
function Call($owner,[string]$name,[object[]]$values){
    $type=if($owner -is [Type]){$owner}else{$owner.GetType()}
    $target=if($owner -is [Type]){$null}else{$owner}
    # Reflection does not accept PowerShell's own wrappers.
    $plain=[object[]]::new($values.Count)
    for($i=0;$i -lt $values.Count;$i++){if($null -ne $values[$i]){$plain[$i]=$values[$i].psobject.BaseObject}}
    $type.GetMethod($name,$flags).Invoke($target,$plain)
}
# One file after the other Get-FileHash took more than a minute for an edition, and five on 24 December 2026 beside a busy disk. Eight at a time take 12 s. A file that is not there
# has the hash 'missing', so the caller names it.
Add-Type -ReferencedAssemblies System.Core -TypeDefinition @'
using System; using System.IO; using System.Security.Cryptography; using System.Threading.Tasks;
public static class KompHash {
    public static string[] All(string[] paths) {
        var all = new string[paths.Length];
        Parallel.For(0, paths.Length, new ParallelOptions { MaxDegreeOfParallelism = 8 }, i => {
            if (!File.Exists(paths[i])) { all[i] = "missing"; return; }
            using (var hash = new SHA256Cng()) using (var file = new FileStream(paths[i], FileMode.Open, FileAccess.Read, FileShare.Read, 1 << 20))
                all[i] = BitConverter.ToString(hash.ComputeHash(file)).Replace("-", "").ToLowerInvariant();
        });
        return all;
    }
}
'@
$planner=Call $asm.GetType('KompPlanner') 'Load' @($folder)
$state=Call $planner 'Inspect' @($game,$false,$false)
"before: $($state.Status) $($state.Installed.Version) $($state.Installed.Profile) $($state.Installed.Language) $($state.Installed.Voice) files $($state.Installed.Files.Count)"
if(!$Voice){$Voice=$state.Installed.Voice}
# Older launchers silently drop launchArguments even when every file hash matches.
$catalog=Get-Content -Raw -Encoding utf8 -LiteralPath "$folder/catalog.json" | ConvertFrom-Json
$selected=@(@($catalog.profiles)+@($catalog.voiceVariants) | Where-Object {
    $_.id -eq $Edition -and $_.language -eq $Lang -and
    ($_.voice -eq $Voice -or (!$_.voice -and $Voice -eq 'original'))
})
if($selected.Count -ne 1){throw "Expected one catalogue profile for $Edition/$Lang/$Voice"}
$switches=$selected[0].launchArguments -join ' '
$profile=Call $planner 'Profile' @($Edition,$Lang,$Voice)
if(!$profile -or ($profile.Arguments -join ' ') -cne $switches){
    throw "Launcher does not preserve the catalogue launch arguments for $Edition/$Lang/$Voice"
}
$payload=Call $planner 'Payload' @($Edition,$Lang,$Voice)
$want=@{}; foreach($f in $payload){$want[$f.Path]=$f.Sha256}
$have=@{}; foreach($f in $state0.files){$have[$f.path]=$f.sha256}
$replace=@($have.Keys | Where-Object {$want[$_] -ne $have[$_]})
$new=@($want.Keys | Where-Object {!$have.ContainsKey($_)})
"wanted files $($want.Count), replaced or removed $($replace.Count), added $($new.Count)"
foreach($p in ($replace | Sort-Object)){ $(if($want.ContainsKey($p)){'  ~ '}else{'  - '})+$p }
foreach($p in ($new | Sort-Object)){"  + $p"}
if(!$Apply){return}
if(Test-Path -LiteralPath "$game/.komp/restore.pending.json"){throw 'Restore began during planning. No switch.'}

New-Item -ItemType Directory -Path $Backup | Out-Null
Copy-Item -LiteralPath $receipt -Destination "$Backup/installation.json"
foreach($p in $replace){
    $to="$Backup/files/$p"
    New-Item -ItemType Directory -Force -Path (Split-Path $to) | Out-Null
    Copy-Item -LiteralPath "$game/$p" -Destination $to
}
$copied=[KompHash]::All([string[]]@($replace | ForEach-Object {"$Backup/files/$_"}))
for($i=0;$i -lt $replace.Count;$i++){if($copied[$i] -ne $have[$replace[$i]]){throw "The installed file differs from the receipt: $($replace[$i])"}}
"backed up $($replace.Count) files"
$installer=$asm.GetType('KompInstall').GetConstructors($flags)[0].Invoke([object[]]@($planner.psobject.BaseObject))
$done=Call $installer 'InstallChoice' @($state,$Edition,$Lang,$Voice,$null,$null)
if(!$done.Applicable){$done.Operations | Where-Object Kind -eq 'conflict' | Format-List; throw 'Conflict, nothing was installed'}
$after=Get-Content -Raw -Encoding utf8 -LiteralPath $receipt | ConvertFrom-Json
$recipe=(Get-FileHash "$folder/catalog.json").Hash.ToLower()
if($after.recipeId -ne $recipe){throw "Receipt names $($after.recipeId)"}
if($after.profile -ne $Edition -or $after.language -ne $Lang -or $after.voice -ne $Voice -or
   ($after.launch.launchArguments -join ' ') -cne $switches){
    throw 'Installed profile or launch arguments differ from the selected catalogue entry'
}
if($after.files.Count -ne $want.Count){throw "Receipt has $($after.files.Count) files"}
$stands=[KompHash]::All([string[]]@($after.files | ForEach-Object {"$game/$($_.path)"}))
for($i=0;$i -lt $after.files.Count;$i++){
    $f=$after.files[$i]
    if($want[$f.path] -ne $f.sha256){throw "Unexpected receipt entry $($f.path)"}
    if($stands[$i] -ne $f.sha256){throw "Wrong installed file $($f.path)"}
}
# Mirror KompInstalledFile.RestoreHash. A file already on disk can differ from stock.
$stock=@{}
foreach($f in $state0.files){
    $prior=if($null -ne $f.preinstalled){$f.preinstalled}else{$f.original}
    if($null -ne $prior){
        if($prior -notmatch '^[0-9a-f]{64}$'){throw "Invalid prior digest for $($f.path)"}
        $stock[$f.path]=$prior
    }
}
foreach($p in ($replace | Where-Object {!$want.ContainsKey($_)})){
    $there=Test-Path -LiteralPath "$game/$p"
    if(!$stock.ContainsKey($p)){if($there){throw "Not removed: $p"}}
    elseif(!$there -or (Get-FileHash -LiteralPath "$game/$p").Hash -ne $stock[$p]){throw "The pre-installation file did not come back: $p"}
    else{"original back: $p"}
}
"after: $($after.version) $($after.profile) $($after.language) $($after.voice) files $($after.files.Count) recipe $($recipe.Substring(0,12)) verified"
