param([ValidateSet("Preview","Restore","LivedIn","EndLivedIn","NPC","EndNPC","Review","EndReview","Balance","EndBalance","Towns","EndTowns","Arcana","EndArcana","Inventory","EndInventory","Menu","EndMenu")][string]$Mode="Preview",[switch]$Apply)
$ErrorActionPreference='Stop'
$root=(Resolve-Path "$PSScriptRoot/../..").Path
$p=(Resolve-Path "$root/../OblivionRemastered").Path
$work=(Resolve-Path "$root/.work/komp_research/plan96").Path
$g=(Resolve-Path "D:/Games/Oblivion/Oblivion_Remastered").Path
if(Get-Process 'Oblivion*' -ErrorAction SilentlyContinue){throw 'Game running'}
$env:TEMP=$env:TMP=$work
$env:KRINIK_LAUNCHER_STATE_DIR="$work/state"
$base="$p/releases/0.4.0/Krinik_Oblivion_Mod_Pack_0_4_0"
$trial="$p/_work/plan96/Krinik_Oblivion_Mod_Pack_0_4_0"
$exe="$p/github/KrinikOblivionLauncher/bin/KrinikOblivionLauncher_0.4.0.exe"
$asm=[Reflection.Assembly]::LoadFile($exe)
$load=$asm.GetType('KompPlanner').GetMethod('Load')
$lived="$p/_work/plan96_lived/Krinik_Oblivion_Mod_Pack_0_4_0"
$npc="$p/_work/npc_shrine_lived/Krinik_Oblivion_Mod_Pack_0_4_0"
$review="$p/_work/review106/Krinik_Oblivion_Mod_Pack_0_4_0"
$balance="$p/_work/balance111/Krinik_Oblivion_Mod_Pack_0_4_0"
$towns="$p/_work/settlements112/Krinik_Oblivion_Mod_Pack_0_4_0"
$arcana="$p/_work/arcana113/Krinik_Oblivion_Mod_Pack_0_4_0"
$inventory="$p/_work/inventory116/Krinik_Oblivion_Mod_Pack_0_4_0"
$menu="$p/_work/menu121/Krinik_Oblivion_Mod_Pack_0_4_0"
switch ($Mode) {
 "Menu"    {$from=$base; $to=$menu}
 "EndMenu" {$from=$menu; $to=$base}
 "Inventory"    {$from=$base; $to=$inventory}
 "EndInventory" {$from=$inventory; $to=$base}
 "Arcana"    {$from=$base; $to=$arcana}
 "EndArcana" {$from=$arcana; $to=$base}
 "Towns"      {$from=$base; $to=$towns}
 "EndTowns"   {$from=$towns; $to=$base}
 "Balance"    {$from=$base; $to=$balance}
 "EndBalance" {$from=$balance; $to=$base}
 "Review"     {$from=$base; $to=$review}
 "EndReview"  {$from=$review; $to=$base}
 "NPC"        {$from=$base; $to=$npc}
 "EndNPC"     {$from=$npc; $to=$base}
 "Restore"    {$from=$trial; $to=$base}
 "Preview"    {$from=$base; $to=$trial}
 "LivedIn"    {$from=$trial; $to=$lived}
 "EndLivedIn" {$from=$lived; $to=$trial}
}
$receipt="$g/.komp/installation.json"
$original=Get-Content -Raw -Encoding utf8 -LiteralPath $receipt | ConvertFrom-Json
if($original.profile -ne 'full' -or $original.language -ne 'ru' -or $original.recipeId -ne (Get-FileHash -LiteralPath "$from/catalog.json").Hash){throw 'Current recipe differs from expected'}
$planner=$load.Invoke($null,@($to))
$state=$planner.Inspect($g,$false,$false)
$plan=$planner.Plan($state,'install','full','ru')
if(!$plan.Applicable){$plan.Operations | Where-Object Kind -eq 'conflict' | Format-List;throw 'Conflict'}
$changes=$plan.Operations | Where-Object Kind -ne 'keep'
$changes | Select-Object Kind,Path | Export-Csv "$work/$Mode.csv" -NoTypeInformation
$changes | Group-Object Kind | Select-Object Name,Count
if($Apply){
 Copy-Item -LiteralPath $receipt -Destination "$work/receipt-$(Get-Date -Format yyyyMMdd-HHmmss)-$Mode.json"
 $install=$asm.GetType('KompInstall').GetConstructors()[0].Invoke(@($planner))
 $result=$install.Apply($state,'install',$plan,$null)
 if($result.Status -ne 'installed' -or $result.Installed.RecipeId -ne (Get-FileHash -LiteralPath "$to/catalog.json").Hash){throw 'Failed final check'}
 "Verified $Mode $($result.Installed.Files.Count) files"
}
