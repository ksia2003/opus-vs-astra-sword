# run.ps1 <name> [VAR=value ...] : starts the Sword port without window, sound or launcher, at the lowest priority, on a save of its own. Log: D:\swsh\logs\<name>.log
param([string]$Name,[Parameter(ValueFromRemainingArguments=$true)][string[]]$More)
$lane=$null
if($PSScriptRoot -like 'D:\swsh\lane-*'){
    $ErrorActionPreference='Stop'
    . "$PSScriptRoot\lane.ps1"
    Assert-LaneSave $Name
    $gate=[IO.File]::Open("$root\launch.lock",'OpenOrCreate','ReadWrite','None')
}
elseif($env:SWORD_LANE){throw 'lane folder required'}
try {
$app='D:\swsh\app\SwShRecomp'; New-Item -ItemType Directory -Force "D:\swsh\logs","$app\build\frames","D:\swsh\save-$Name" | Out-Null
$env:LARECOMP_AUDIO_GAIN='0'; $env:LARECOMP_HIDDEN='1'; $env:LARECOMP_NO_LAUNCHER='1'; $env:LARECOMP_NO_USER_INPUT='1'; $env:LARECOMP_SAVE_DIR="D:/swsh/save-$Name"; $env:LARECOMP_FRAMETIME_CSV="D:/swsh/logs/$Name.csv"
if(!$lane -and (Test-Path "D:\swsh\$Name.env")){ $More+=@(Get-Content "D:\swsh\$Name.env") }
foreach($m in $More){ $k,$v=$m -split '=',2; Set-Item "env:$k" $v }
if($lane){
    if(Get-LaneGame){throw 'lane already running'}
    Remove-Item Env:LARECOMP_NO_SCALE -ErrorAction SilentlyContinue
    $env:LARECOMP_VK_SUBS='128'
    $env:LARECOMP_GPL='0'
    Remove-Item Env:LARECOMP_VERTEX_READ -ErrorAction SilentlyContinue
    $env:LARECOMP_SCALE='0.666667'
    $env:LARECOMP_SAVE_DIR="D:/swsh/save-$Name"
    $env:LARECOMP_SHOT_RAW="D:/swsh/lane-$lane/field.rgb"
    $env:LARECOMP_CACHE_DIR="D:/swsh/lane-$lane/cache"
    New-Item -ItemType Directory -Force "$root\cache"|Out-Null
}
elseif(Get-Process SwShRecomp -ErrorAction SilentlyContinue){ 'already running'; exit 1 }
$p=$null
$all=$null
try{
    if($lane){
        $all=Open-LaunchGate
        Clear-LaunchOrphan
        $born=[DateTime]::UtcNow.ToFileTimeUtc()
        Set-LaunchRecord $born @()
    }
    $p=Start-Process "$app\SwShRecomp.exe" -ArgumentList 'extracted','--play' -WorkingDirectory $app -WindowStyle Hidden -PassThru -RedirectStandardError "D:\swsh\logs\$Name.err" -RedirectStandardOutput "D:\swsh\logs\$Name.out"
    if($lane){
        $null=$p.Handle
        $p=Wait-SwordStart $p "D:\swsh\logs\$Name.err" $born
        # The image path may not be available immediately after CreateProcess.
        for($i=0;!$p.Path -and !$p.HasExited -and $i -lt 30;$i++){
            Start-Sleep -Milliseconds 100
            $p.Refresh()
        }
        if($p.HasExited -or $p.Path -ne $swordExe){throw 'unexpected executable'}
        @{lane=$lane;pid=$p.Id;born=[string]$p.StartTime.ToFileTimeUtc();path=$p.Path}|ConvertTo-Json -Compress|Set-Content -Encoding ASCII "$root\game.tmp"
        Move-Item -Force "$root\game.tmp" "$root\game.json"
        Remove-Item "$root\launch.json" -ErrorAction SilentlyContinue
    }
}catch{
    # Never leave behind a game that no watcher will know of.
    if($lane -and $p -and !$p.HasExited){$p.Kill()}
    throw
}finally{if($all){$all.Dispose()}}
$p.PriorityClass='Idle'; $p.ProcessorAffinity=if($lane){[IntPtr]4095}else{[IntPtr]0xFC0};      # half of the threads: the broadcast keeps the other half
 "pid $($p.Id)"
} finally {if($lane){$gate.Dispose()}}
