param([ValidateSet('probe','start','stop','kill','attach')][string]$Action='probe',[ValidateSet(1,3,4)][int]$Speed=1,[switch]$Air,[string]$Save='link1',[ValidateRange(60,240)][int]$Budget=120,[string]$Target='',[switch]$Single,[switch]$Together,[string]$Reason='operator')
if($env:OS -eq 'Windows_NT'){[Diagnostics.Process]::GetCurrentProcess().PriorityClass='BelowNormal'}
$ErrorActionPreference='Stop'
. "$PSScriptRoot\lane.ps1"
if($lane){Assert-LaneSave $Save}
$game=Get-LaneGame
if($Action -in 'stop','kill'){
    if(!$Target -or !$game -or (Get-Generation $game) -ne $Target){throw 'missing or stale game target'}
    Clear-NewPermit $Save
    Set-Content "$root\why-$Target" "$Action $Reason" -Encoding ASCII
    New-Item -ItemType File -Force "$root\stop-$Target" | Out-Null
    # Use the checked handle. A delayed command must never resolve a replacement PID.
    if($Action -eq 'kill' -and !$game.WaitForExit(6000)){
        $owned=Get-LaneGame
        if($owned -and (Get-Generation $owned) -eq $Target){$game.Kill();$null=$game.WaitForExit(3000);if($game.HasExited -eq $true){Write-GameExit $root $game "server $Reason"}}
    }
    exit
}
$busy=Get-Process StarRail,GenshinImpact,YuanShen,ZenlessZoneZero,LeagueOfLegends,'League of Legends',LeagueClientUx*,TFTClient*,VALORANT*,Overwatch,eldenring,cs2,LostArk,MapleStory,LeagueClient,azahar -ErrorAction SilentlyContinue
if($lane){$busy=Test-BusyGame}
elseif($Air){$busy=Get-Process azahar -ErrorAction SilentlyContinue}  # on air another game slows Sword down (watch.ps1), it does not forbid it
$now8=[DateTimeOffset]::UtcNow.ToUnixTimeMilliseconds()/1000
$meter8=$null
try{$meter8=Read-SharedMeter}catch{}
$meterAt=[double]$meter8.at
$free=$meter8.free;$room=$meter8.room;$ram=$meter8.ram;$gpu=$meter8.gpu
if(!$game -and $now8-$meterAt -gt 5){
    $os=Get-CimInstance Win32_OperatingSystem
    $free=$os.FreeVirtualMemory/1MB
    $room=Get-LaneRoom $os
    $ram=$os.FreePhysicalMemory/1MB
    try{
        $v=& C:\Windows\System32\nvidia-smi.exe --query-gpu=memory.used --format=csv,noheader,nounits
        if($LASTEXITCODE -eq 0 -and $v -match '^\d+$'){$gpu=[int]$v/1024}
    }catch{Write-Verbose "GPU meter unavailable"}
    $meterAt=$now8
}
$disk=[IO.DriveInfo]::new('D').AvailableFreeSpace/1GB
$raw=0
$need=if($Air){25}else{50}  # GB. On air the raw frames are trimmed as they are read
if(Test-Path "$root\field.rgb"){$raw=(Get-Item "$root\field.rgb").Length/1GB}
$saved=Test-Path "D:\swsh\save-$Save\save_0\main"
# A save folder may only be empty for a run made as a new game. The mark goes as soon as the game has saved once, so that a save
# that disappears later stops the run instead of quietly beginning the story again.
$new=(Test-Path "$root\new.allow") -and "$(Get-Content "$root\new.allow" -TotalCount 1)".Trim() -eq $Save
if($saved -and $new){Remove-Item "$root\new.allow"}
$ok=(Test-Path "$root\solo.allow") -and (!$busy -or $lane) -and ($game -or $saved -or $new)
$watch=Get-Helper 'day'
if($Action -eq 'attach'){
    if(!$game -or !$Target -or (Get-Generation $game) -ne $Target){throw 'stale attach'}
    if($watch){
        $age8=((Get-Date)-(Get-Item "$root\lease").LastWriteTime).TotalSeconds
        # A watcher that is only slow (or has only just started) on a full PC is left alone.
        if($age8 -lt 60 -or ((Get-Date)-$watch.StartTime).TotalSeconds -lt 90){return}
        $id8=$watch.Id
        $w8=Get-CimInstance Win32_Process -Filter "ProcessId=$id8"
        if($w8.CommandLine -notlike "*$root\watch.ps1*" -or $watch.HasExited){throw 'watcher identity changed'}
        $watch.Kill()
        if(!$watch.WaitForExit(4000)){throw 'old watcher still running'}
    }
}
if($Action -in 'start','attach'){
    $suffix=''
    if($Action -eq 'start'){
    if(!$ok -or $game -or $watch -or (!$lane -and ($free -lt 11.6 -or $ram -lt 3)) -or ($disk+$raw) -lt $need){throw 'not clear'}
    # The logs of the run before say why it ended, and this start writes over them. The last eight are kept. Never a reason not to start.
    $logName=if($lane){$Save}else{'link1'}
    try{Save-PreviousLogs $root $logName}catch{Write-Warning "previous logs: $($_.Exception.Message)"}
    if($lane){
        Set-Content "$root\log.name" $logName -Encoding ASCII
        Remove-Item "$root\exit.txt" -ErrorAction SilentlyContinue
    }
    Remove-Item "$root\stop","$root\day.json" -ErrorAction SilentlyContinue
    if($lane -and ($room -lt 3)){throw 'waiting for memory'}
    }else{$suffix="-attach-$([DateTime]::UtcNow.Ticks)"}
    $exe='C:\Windows\System32\WindowsPowerShell\v1.0\powershell.exe'
    $list=@('-NoProfile','-ExecutionPolicy','Bypass','-File',"$root\watch.ps1",'-Solo','1','-Speed',"$Speed",'-Day')
    if($Action -eq 'attach'){$list+=@('-Attach',$Target)}
    if($Air){$list+=@('-Air','-Save',$Save)}
    if($lane){
        $env:SWORD_BUDGET="$Budget"
        if($Together){$list+='-Together'}
        if($Single){Assert-OtherClosed; $list+='-Single'}
    }
    $p=Start-Process $exe -WindowStyle Hidden -PassThru -WorkingDirectory $root -ArgumentList $list -RedirectStandardOutput "$root\meter$suffix.log" -RedirectStandardError "$root\watch$suffix.err"
    Set-Helper day $p $exe
    $p.Id | Set-Content "$root\day.pid"
    exit
}
$sample=$null
try{$sample=Get-Content -Raw "$root\day.json" | ConvertFrom-Json}catch{}
$hung=$false
if($watch -and $game){try{$hung=((Get-Date)-(Get-Item "$root\lease").LastWriteTime).TotalSeconds -gt 60 -and ((Get-Date)-$watch.StartTime).TotalSeconds -gt 90}catch{}}
$born=if($game){[string]$game.StartTime.ToFileTimeUtc()}
$savedAt=if($lane -and $saved){([DateTimeOffset](Get-Item "D:\swsh\save-$Save\save_0\main").LastWriteTimeUtc).ToUnixTimeSeconds()}else{0}
$emergency=$lane -and (Test-Path 'D:\swsh\duo.emergency')
@{hung=$hung;meterAt=$meterAt;savedAt=$savedAt;emergency=$emergency;busy=[bool]$busy;born=$born;allowed=[bool]$ok;saved=[bool]$saved;watch=[bool]$watch;game=[bool]$game;pid=[int]$game.Id;free=$free;room=$room;ram=$ram;gpu=$gpu;disk=$disk;raw=$raw;sample=$sample}|ConvertTo-Json -Compress
