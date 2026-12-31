# Dot-sourced from link1 or a lane folder. FILETIME stays a decimal string across JSON.
if((Split-Path $PSScriptRoot -Leaf) -eq 'link1'){
    if($env:SWORD_LANE){throw 'lane folder required'}
    $lane=$null
    $identity='solo'
}else{
    if($PSScriptRoot -notmatch '^D:\\swsh\\lane-([ab])$'){throw 'wrong lane root'}
    $lane=$Matches[1]
    $identity=$lane
    $env:SWORD_LANE=$lane
}
$root=$PSScriptRoot
$swordExe='D:\swsh\app\SwShRecomp\SwShRecomp.exe'
function Get-LaneGame {
    if(!(Test-Path "$root\game.json")){return}
    $record=Get-Content -Raw "$root\game.json" | ConvertFrom-Json
    if($record.lane -ne $identity -or $record.path -ne $swordExe -or !$record.pid){throw 'invalid game record'}
    $proc8=Get-Process -Id $record.pid -ErrorAction SilentlyContinue
    if(!$proc8){return}
    $null=$proc8.Handle
    if($proc8.Path -ne $swordExe -or [string]$proc8.StartTime.ToFileTimeUtc() -ne $record.born){
        if($proc8.ProcessName -eq 'SwShRecomp'){throw 'reused game pid'}
        return
    }
    $proc8
}
# The port starts itself again when Windows has put something into the address range the game needs (LARECOMP_REEXEC, before main):
# the process we started exits at once and its child, same program and command line, is the game (12-27, 1 launch in about 20).
function Get-SwordProcesses($born8){
    $other8=$null
    if($lane){
        $file8="D:\swsh\lane-$(if($lane -eq 'a'){'b'}else{'a'})\game.json"
        if(Test-Path $file8){$other8=(Get-Content -Raw $file8 | ConvertFrom-Json).pid}
    }
    Get-CimInstance Win32_Process -Filter "Name='SwShRecomp.exe'" | Where-Object {
        $_.ExecutablePath -eq $swordExe -and $_.ProcessId -ne $other8 -and $_.CreationDate.ToFileTimeUtc() -ge $born8 }
}
function Set-LaunchRecord($born8,$pids8){
    @{lane=$lane;born=[string]$born8;pids=@($pids8)}|ConvertTo-Json -Compress|Set-Content -Encoding ASCII "$root\launch.json"
}
# Follows the started process to the one that runs the game. "[paths]" is the port's first line, after any restart of its own.
# Only for a caller that holds the launch lock of both lanes.
function Wait-SwordStart($first8,$errors8,$born8){
    $game8=$first8
    $pids8=@($first8.Id)
    Set-LaunchRecord $born8 $pids8
    $until8=(Get-Date).AddSeconds(60)
    while($true){
        if($game8.HasExited){
            # Never one already followed: an ended process can still be listed, and would be picked for ever.
            $found8=@(Get-SwordProcesses $born8 | Where-Object {$pids8 -notcontains $_.ProcessId})
            $next8=@($found8 | Where-Object {$pids8 -contains $_.ParentProcessId})
            # The one in between is already gone. No other start can fall into this window.
            if(!$next8.Count){$next8=$found8}
            if(!$next8.Count -or (Get-Date) -ge $until8){throw "game ended at launch, exit code $($game8.ExitCode)"}
            $pick8=$next8 | Sort-Object CreationDate | Select-Object -Last 1
            $pids8+=$pick8.ProcessId
            Set-LaunchRecord $born8 $pids8
            $live8=Get-Process -Id $pick8.ProcessId -ErrorAction SilentlyContinue
            if($live8){$null=$live8.Handle;$game8=$live8;Write-Warning "the game restarted itself, following $($live8.Id)"}
            continue
        }
        if((Test-Path $errors8) -and (Select-String -Path $errors8 -SimpleMatch '[paths]' -Quiet)){return $game8}
        if((Get-Date) -ge $until8){return $game8}
        Start-Sleep -Milliseconds 100
    }
}
# A start that broke off can leave a game nobody knows, which holds this lane's picture file. Only a process this lane's own
# launch record names, itself or as parent, with our program and started after it.
function Clear-LaunchOrphan {
    $file8="$root\launch.json"
    if(!(Test-Path $file8) -or (Get-LaneGame)){return}
    $record8=Get-Content -Raw $file8 | ConvertFrom-Json
    if($record8.lane -ne $lane){throw 'invalid launch record'}
    foreach($found8 in @(Get-SwordProcesses ([long]$record8.born))){
        if(@($record8.pids) -notcontains $found8.ProcessId -and @($record8.pids) -notcontains $found8.ParentProcessId){continue}
        $old8=Get-Process -Id $found8.ProcessId -ErrorAction SilentlyContinue
        if(!$old8){continue}
        $null=$old8.Handle
        if($old8.Path -ne $swordExe -or $old8.StartTime.ToFileTimeUtc() -lt [long]$record8.born){continue}
        Write-Warning "ending orphan game $($old8.Id) of lane $lane"
        $old8.Kill()
        if(!$old8.WaitForExit(10000)){throw 'orphan game still running'}
    }
    Remove-Item $file8
}
# Both lanes start through one gate, so that a new game process can only belong to the lane that holds it.
function Open-LaunchGate {
    $file8=Join-Path (Split-Path $root -Parent) 'sword-launch.lock'
    for($i8=0;$i8 -lt 600;$i8++){
        try{return [IO.File]::Open($file8,'OpenOrCreate','ReadWrite','None')}
        catch [IO.IOException]{Start-Sleep -Milliseconds 250}
    }
    throw 'other lane still launching'
}
function Get-Generation($process8){
    "$identity-$($process8.Id)-$($process8.StartTime.ToFileTimeUtc())"
}
function Test-BusyGame {
    # busy.test: a trial behaves as if he were playing, without a process that passes for one of his games.
    (Test-Path "$root\busy.test") -or [bool](Get-Process StarRail,GenshinImpact,YuanShen,ZenlessZoneZero,LeagueOfLegends,'League of Legends',LeagueClientUx*,TFTClient*,VALORANT*,Overwatch,eldenring,cs2,LostArk,MapleStory,eden,yuzu,LeagueClient,azahar -ErrorAction SilentlyContinue)
}
function Assert-LaneSave($name8){
    if($name8 -notmatch "^[a-zA-Z0-9-]+-$lane$" -or (Get-Content "$root\save.name" -TotalCount 1) -ne $name8){throw 'wrong lane save'}
}
function Assert-OtherClosed {
    $other=if($lane -eq 'a'){'b'}else{'a'}
    $peer="D:\swsh\lane-$other"
    if(Test-Path "$peer\game.json"){
        $r=Get-Content -Raw "$peer\game.json" | ConvertFrom-Json
        $p8=Get-Process -Id $r.pid -ErrorAction SilentlyContinue
        if($p8 -and $p8.Path -eq $swordExe -and [string]$p8.StartTime.ToFileTimeUtc() -eq $r.born){throw 'other lane still running'}
    }
}

function Clear-NewPermit($name8){
    if((Test-Path "$root\new.allow") -and (Test-Path "D:\swsh\save-$name8\save_0\main") -and
       "$(Get-Content "$root\new.allow" -TotalCount 1)".Trim() -eq $name8){
        Remove-Item "$root\new.allow" -Force -ErrorAction SilentlyContinue
    }
}
function Get-LaneSpeed($speed8,$busy8,$ram8){return $speed8}
function Get-CommitRoom([double]$commit8,[double]$physical8,[double]$allocated8,[double]$disk8){
    $grow8=[math]::Min(3.0*$physical8-$allocated8,$disk8-15.0)
    return $commit8+[math]::Max(0.0,$grow8)
}
function Get-LaneRoom($os8){
    # Use one OS sample for both the current limit and allocated paging space (KiB).
    $disk8=[IO.DriveInfo]::new('C').AvailableFreeSpace/1GB
    Get-CommitRoom ($os8.FreeVirtualMemory/1MB) ($os8.TotalVisibleMemorySize/1MB) ($os8.SizeStoredInPagingFiles/1MB) $disk8
}
function Test-MemoryFloor($ram8,$free8,$gpu8,$busy8,$seconds8){
    if($free8 -ge 3){$script:commitSince=$null}
    elseif($null -eq $script:commitSince){$script:commitSince=$seconds8}
    return ($null -ne $script:commitSince -and $seconds8-$script:commitSince -ge 5)
}
function Get-DuoCandidate($identity){
    $root="D:\swsh\lane-$identity"
    $proc8=Get-LaneGame
    if($proc8){[pscustomobject]@{tag=(Get-Generation $proc8);bytes=$proc8.PrivateMemorySize64}}
}
function Get-EmergencyTarget($critical8,$seconds8,$safe8=(!$critical8)){
    # Both watchers share a decision for the entire incident, including the restart.
    $file='D:\swsh\duo.emergency'
    if(!$critical8 -and !(Test-Path $file)){return}
    $gate=New-Object System.Threading.Mutex($false,'Local\SwordDuoPressure')
    try{
        try{$null=$gate.WaitOne()}catch [System.Threading.AbandonedMutexException]{}
        $state8=if(Test-Path $file){Get-Content -Raw $file | ConvertFrom-Json}
        if(!$state8){
            if(!$critical8){return}
            $pairs=@(Get-DuoCandidate a; Get-DuoCandidate b)
            if($pairs.Count -ne 2){return}
            $winner=$pairs | Sort-Object bytes,tag -Descending | Select-Object -First 1
            $state8=[pscustomobject]@{tag=$winner.tag;ok=$null}
        }elseif($safe8){
            if($null -ne $state8.ok){
                if($seconds8-$state8.ok -ge 10){Remove-Item $file}
                return
            }
            $state8.ok=$seconds8
        }elseif($null -eq $state8.ok){
            if($critical8){
                $live8=@(Get-DuoCandidate a; Get-DuoCandidate b)
                if($state8.tag -in $live8.tag){return $state8.tag}
                return
            }
            return
        }else{$state8.ok=$null}
        $state8|ConvertTo-Json -Compress|Set-Content $file -Encoding Ascii
        if($critical8){
            $live8=@(Get-DuoCandidate a; Get-DuoCandidate b)
            if($state8.tag -in $live8.tag){return $state8.tag}
        }
    }catch{Write-Warning 'pressure arbitration unavailable'}
    finally{$gate.ReleaseMutex();$gate.Dispose()}
}

function Save-PreviousLogs($folder8,$name8,$logs8='D:\swsh\logs'){
    # The next run may have a different save name. Never borrow the other lane's files.
    $previous="$folder8\log.name"
    $names=@($name8)
    if($lane -and (Test-Path $previous)){
        $last=Get-Content $previous -TotalCount 1
        if($last -match "^[a-zA-Z0-9-]+-$lane$" -and $last -ne $name8){$names+=$last}
    }
    $files=@('meter.log','watch.err','observe.err','stills.err','day.json','progress.jsonl','pages.jsonl','panes.jsonl','health.jsonl','areas.jsonl','decisions.jsonl','stills.jsonl','exit.txt','log.name') | ForEach-Object {"$folder8\$_"}
    $files+=@(Get-ChildItem -Path $folder8 -File | Where-Object Name -Match '^(meter|watch|observe|stills)-.*.(log|err)$' | ForEach-Object FullName)
    foreach($n8 in $names){foreach($ext in 'err','out','csv'){$files+="$logs8\$n8.$ext"}}
    $kept="$folder8\before\$(Get-Date -Format 'yyyyMMdd-HHmmss-fffffff')"
    foreach($file8 in $files){
        if(Test-Path -LiteralPath $file8){
            $null=New-Item -ItemType Directory -Force $kept
            Copy-Item -LiteralPath $file8 -Destination $kept
        }
    }
    if(Test-Path "$folder8\before"){
        Get-ChildItem "$folder8\before" -Directory | Sort-Object LastWriteTimeUtc -Descending | Select-Object -Skip 8 | Remove-Item -Recurse -Force
    }
}
function Write-GameExit($folder8,$process8,$why8=''){
    $process8.WaitForExit()
    $line8="pid $($process8.Id) exit code $($process8.ExitCode)"
    if($why8){$line8+=" $why8"}
    $line8
    Set-Content "$folder8\exit.txt" $line8 -Encoding ASCII
}

function Read-SharedMeter {
    $file8=if($lane){'D:\swsh\sword-meter.json'}else{"$root\sword-meter.json"}
    $v8=Get-Content -LiteralPath $file8 -Raw | ConvertFrom-Json
    foreach($key8 in 'at','free','room','ram','gpu'){
        if($null -eq $v8.$key8 -or $v8.$key8 -is [string] -or [double]$v8.$key8 -lt 0){throw 'invalid meter'}
    }
    if(!$v8.gpu -or $v8.gpu -gt 128 -or $v8.room -lt $v8.free){throw 'invalid meter range'}
    $v8
}
function Get-Helper($name8){
    if(!(Test-Path "$root\$name8.owner")){return}
    $record8=Get-Content -Raw "$root\$name8.owner"|ConvertFrom-Json
    $p8=Get-Process -Id $record8.id -ErrorAction SilentlyContinue
    if($p8){
        $null=$p8.Handle
        if([string]$p8.StartTime.ToFileTimeUtc() -eq $record8.born -and $p8.Path -eq $record8.path){return $p8}
    }
}
function Set-Helper($name8,$p8,$expected8){
    $null=$p8.Handle
    for($i8=0;!$p8.Path -and !$p8.HasExited -and $i8 -lt 30;$i8++){
        Start-Sleep -Milliseconds 100
        $p8.Refresh()
    }
    if($p8.HasExited -or ($p8.Path -and $p8.Path -ne $expected8)){throw 'helper launch failed'}
    # The path used to launch is known even if Windows has not exposed the image yet.
    # Get-Helper always verifies the live process against it before returning a handle.
    @{id=$p8.Id;born=[string]$p8.StartTime.ToFileTimeUtc();path=$expected8}|ConvertTo-Json -Compress|Set-Content "$root\$name8.tmp" -Encoding ASCII
    Move-Item -Force "$root\$name8.tmp" "$root\$name8.owner"
}
function Test-Confirmation($sample8,$now8){
    if(!$sample8 -or $now8-$sample8.at -gt 3 -or $now8 -lt $sample8.at){return $false}
    if($script:lastReading -eq $sample8.at){return $false}
    if($sample8.at-$script:lastReading -gt 3){$script:commitSince=$null}
    $script:lastReading=$sample8.at
    return Test-MemoryFloor $sample8.ram $sample8.room $sample8.gpu $false $sample8.at
}

