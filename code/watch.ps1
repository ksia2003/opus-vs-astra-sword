param([ValidateSet(1,3,4)][int]$Speed=1,[ValidateSet(0,1)][int]$Solo=0,[switch]$Day,[switch]$Air,[string]$Save='link1',[switch]$Single,[switch]$Together,[string]$Attach)
if($env:OS -eq 'Windows_NT'){[Diagnostics.Process]::GetCurrentProcess().PriorityClass='BelowNormal'}
# -Air: on the broadcast. Sound on the virtual cable, a window OBS can see, the raw frames trimmed, and a game that the owner opens
# slows solo Sword to 1x. Duo keeps its configured budget.
if($Air -and !$Day){throw 'on air is a day run'}
if ($Speed -gt 1 -and !$Solo) {throw 'speed test requires solo mode'}
$step=2*$Speed
if($Day -and !$Air){$step=6*$Speed}
$lane=$null
$root='D:\swsh\link1'
if($PSScriptRoot -like 'D:\swsh\lane-*'){. "$PSScriptRoot\lane.ps1"; Assert-LaneSave $Save}
elseif($env:SWORD_LANE){throw 'lane folder required'}
elseif($Day -or (Split-Path $PSScriptRoot -Leaf) -eq 'link1'){. "$PSScriptRoot\lane.ps1"}
if($Solo -and (!(Test-Path "$root\solo.allow") -or (!$lane -and (Get-Process azahar -ErrorAction SilentlyContinue)))){throw 'solo permit missing or busy'}
$ErrorActionPreference='Stop'

$frames='D:\swsh\app\SwShRecomp\build'
$meter='C:\Users\player\poke3ds\overlay\data\fps.json'
$game=$null
$reader=$null
$python="C:\Users\player\AppData\Local\Programs\Python\Python313\python.exe"
$low=$null
$start=Get-Date
function Read-Load {
    if($Day){Clear-NewPermit $Save}
    $seconds8=[DateTimeOffset]::UtcNow.ToUnixTimeMilliseconds()/1000
    if($Day){
        if($lane){$script:busy=Test-BusyGame}
        $fresh8=$false
        try{
            $next8=Read-SharedMeter
            # Compare with the time after the read. The sampler may have published during Test-BusyGame.
            $seconds8=[DateTimeOffset]::UtcNow.ToUnixTimeMilliseconds()/1000
            if($seconds8-$next8.at -le 3 -and $seconds8 -ge $next8.at){
                $script:reading8=$next8
                $fresh8=$true
            }
        }catch{Write-Warning "meter read: $($_.Exception.Message)"}
        # Late is not gone: on a full PC the sampler is seconds behind, and every launch is one more process on it.
        $age8=$seconds8-$(if($reading8){$reading8.at}else{0})
        if(!$fresh8 -and $age8 -ge 30 -and $seconds8-$script:launchMeter -ge 30){
            $script:launchMeter=$seconds8
            Write-Warning 'meter stale; retaining last sample and requesting sampler'
            $null=Start-Process $python -WindowStyle Hidden -WorkingDirectory $root -ArgumentList @("$root\watch_meter.py")
        }
        $free=$reading8.free;$ram=$reading8.ram;$room=$reading8.room;$v=$reading8.gpu*1024
        $usage=$reading8.usage;$enc=$reading8.enc
        if($game -and $fresh8){
            $critical8=Test-Confirmation $reading8 $seconds8
            if($lane){
                $victim=Get-EmergencyTarget $critical8 $seconds8 ($room -ge 3)
                $critical8=$critical8 -and $victim -eq (Get-Generation $game)
            }
            if($critical8){$script:endReason="emergency room=$room";return}
        }
    }else{
        $os=Get-CimInstance Win32_OperatingSystem
        $free=$os.FreeVirtualMemory/1MB
        $ram=$os.FreePhysicalMemory/1MB
        $v=& C:\Windows\System32\nvidia-smi.exe --query-gpu=memory.used --format=csv,noheader,nounits
        if($LASTEXITCODE -ne 0 -or $v -notmatch '^\d+$'){throw 'GPU meter'}
        if($free -lt 2 -or $ram -lt 3){Write-Warning 'low headroom'}
    }
    if (!$Solo) { $m=Get-Content -Raw $meter | ConvertFrom-Json } else { $m=$null }
    $now=[DateTimeOffset]::UtcNow.ToUnixTimeSeconds()
    $private=0
    if ($game) {
        $game.Refresh()
        if ($Solo -and (!$Day -or $Air)) {
            $mask=if((Test-Path "$root\full.cpu") -and ($lane -or !$busy)){4095}else{4032}
            if($game.ProcessorAffinity.ToInt64() -ne $mask){$game.ProcessorAffinity=[IntPtr]$mask}
            if($Air){
                # At the lowest priority the sound ran dry 16 times in 17 minutes (air1), and about once a second or more with all threads taken.
                $rank='AboveNormal'   # also while someone plays on this PC: at Normal beside TFT it fell to 20 frames a second (12-29)
                if("$($game.PriorityClass)" -ne $rank){$game.PriorityClass=$rank}
            }
        }
        $proc=$game.TotalProcessorTime.TotalSeconds
         $private=[math]::Round($game.PrivateMemorySize64/1GB,3) }
    $rate=if ($Solo) { "off" } else { $m.fps }
    "$now fps=$rate free=$free room=$room sword=$private ram=$ram gpu=$([int]$v/1024) util=$usage enc=$enc cpu=$proc mask=$mask ms=$([DateTimeOffset]::UtcNow.ToUnixTimeMilliseconds())"
    if ($Day) {
        if ($game) {
            $frame=0; $quiet=$false; $sampleAt=0
            if(Test-Path "$root\progress.jsonl"){
                $last=Get-Content "$root\progress.jsonl" -Tail 20 | Where-Object { $_ -like '*"sample"*' } | Select-Object -Last 1
                if($last){try{
                    $entry=$last|ConvertFrom-Json
                    $frame=$entry[2];$sampleAt=$entry[1]
                    $quiet=(!$entry[4] -and !$entry[5] -and [bool]($entry[3] -ne 0))
                }catch{}}
            }
            $save8=[IO.FileInfo]::new("D:\swsh\save-$Save\save_0\main")
            $saved8=if($save8.Exists){([DateTimeOffset]$save8.LastWriteTimeUtc).ToUnixTimeSeconds()}else{0}
            # observe.py's note of a trainer's challenge, for the server's choice of which side is heard
            $challenge8=[string]$(try{if([IO.File]::Exists("$root\challenge.json")){[IO.File]::ReadAllText("$root\challenge.json")}}catch{})
            $info8=@{challenge=$challenge8;sampleAt=$sampleAt;watcher=$PID;pid=$game.Id;quiet=$quiet;born=[string]$game.StartTime.ToFileTimeUtc();frame=$frame;at=$now;private=$private
                path=$game.Path;save=$Save;savedAt=$saved8;busy=[bool]$busy;disk=[IO.DriveInfo]::new('D').AvailableFreeSpace/1GB
                emergency=[IO.File]::Exists('D:\swsh\duo.emergency');meterAt=$reading8.at;free=$free;room=$room;ram=$ram;gpu=$reading8.gpu}
            [IO.File]::WriteAllText("$root\day.next",($info8|ConvertTo-Json -Compress))
            if([IO.File]::Exists("$root\day.json")){[IO.File]::Replace("$root\day.next","$root\day.json",[NullString]::Value)}
            else{[IO.File]::Move("$root\day.next","$root\day.json")}
        }
    }
    if ((!$Solo -and ($now-$m.at -gt 30 -or !$m.at))) {throw 'memory or stale meter'}
    if(!$lane){$script:busy=[bool](Get-Process StarRail,GenshinImpact,YuanShen,ZenlessZoneZero,LeagueOfLegends,'League of Legends',LeagueClientUx*,TFTClient*,VALORANT*,Overwatch,eldenring,cs2,LostArk,MapleStory,eden,yuzu,LeagueClient -ErrorAction SilentlyContinue)}
    if (!$lane -and $busy -and !$Air) {throw 'PC in use'}
    if ($Air) {
        $want=if($lane){Get-LaneSpeed $Speed $busy $ram}elseif($busy){1}else{$Speed}
        if("$want" -ne "$script:asked"){
            if($lane){
                $target8="$root\speed.limit"
                [IO.File]::WriteAllText("$target8.next","$want")
                try{
                    if(Test-Path $target8){[IO.File]::Replace("$target8.next",$target8,[NullString]::Value)}
                    else{[IO.File]::Move("$target8.next",$target8)}
                }catch [IO.IOException]{$script:asked=$null;return}
            }else{[IO.File]::WriteAllText("$root\speed.limit","$want")}
            $script:asked=$want
            "$now speed limit $want"
        }
    }
    if (!$Solo -and $m.fps -lt 100) {
        if (($null -ne $script:low -and $m.at-$script:low -ge 60)) {throw 'low fps'}
        if ($null -eq $script:low){$script:low=$m.at}
    } else {$script:low=$null}
}
'memory policy: room < 3 GiB for 5s only; GPU telemetry only'
$endReason=$null
$busy=$false
$asked=$null
$launchMeter=0
if(!$Attach){
if($lane -and (Get-LaneGame)){throw 'lane already running'}
if ((Test-Path "$root\stop") -or (!$lane -and ((Test-Path 'D:\swsh\link1.env') -or (Get-Process SwShRecomp -ErrorAction SilentlyContinue) -or (Get-ChildItem $frames -Filter 'frame_*.png')))){throw 'not clear'}
if ($Speed -gt 1 -and (Get-FileHash 'D:\swsh\app\SwShRecomp\SwShRecomp.exe' -Algorithm SHA256).Hash -ne 'e8eb26e919f78b0f3671cf26e87e19e9c89062496555e71b129191081939ea9f') {throw 'unknown build for speed control'}
if(!$Day){Read-Load}
}
$sound=@('LARECOMP_NO_AUDIO=1')
if($Air -and !$Attach){
    # unmuted only with our own SDL3.dll in front, which knows no device but the cable
    # two lanes: both sound only with the build that lets one be heard at a time (SWORD_HEARD, written by duo_screen.py)
    $mix=$lane -and (& "$root\cable.ps1" mix) -eq 'mix'
    if(($lane -ne 'b' -or $mix) -and (& "$root\cable.ps1" check) -eq 'cable'){
        $sound=@('LARECOMP_NO_AUDIO=0','LARECOMP_AUDIO_GAIN=1')
        if($mix){$sound+=@('SWORD_HEARD=D:/swsh/heard','SWORD_ON=D:/swsh/lane-a/overlay/data/on.txt')}
    }else{'sound stays off: the cable build is not in place'}
    # For measuring only: with a file audio.dump in the lane folder the port also writes its own sound, about 35 MB a minute.
    if($lane -and (Test-Path "$root\audio.dump")){$sound+="LARECOMP_AUDOUT_WAV=D:/swsh/lane-$lane/dump"}
    $sound+=@('LARECOMP_WINDOW=1536x864',"LARECOMP_SAVE_DIR=D:/swsh/save-$Save")
}
$staged=[DateTime]::MinValue
$delay8=@{}
function Ensure-Reader($name8,$params8){
    $p8=Get-Helper $name8
    if($p8 -and $p8.Path -eq $python -and !$p8.HasExited){return}
    $t8=[DateTimeOffset]::UtcNow.ToUnixTimeSeconds()
    $state8=$delay8[$name8]
    if(!$state8){
        $state8=@{attempt=0;last=0}
        $delay8[$name8]=$state8
    }
    if($t8-$state8.last -lt [math]::Min(60,[math]::Pow(2,$state8.attempt))){return}
    if($t8-$state8.last -gt 120){$state8.attempt=0}
    $state8.last=$t8
    $state8.attempt++
    $err8="$root\$name8.err"
    if($Attach -or $state8.attempt -gt 1 -or $script:launched[$name8]){
        Write-Warning "$name8 unavailable; restarting attempt $($state8.attempt)"
        $params8+=@('--resume')
        $err8="$root\$name8-$t8.err"
    }
    $script:launched[$name8]=$true
    $p8=Start-Process $python -WindowStyle Hidden -PassThru -WorkingDirectory $root -ArgumentList (@("$root\$name8.py")+$params8) -RedirectStandardError $err8
    Set-Helper $name8 $p8 $python
    "$name8 pid $($p8.Id)"
}
$launched=@{}
try {
    if($Attach){
        $game=Get-LaneGame
        if(!$game -or (Get-Generation $game) -ne $Attach){throw 'wrong attach target'}
        $extra=@()
        if($lane){$extra=@('--target',$Attach)}
        "attached $Attach"
    }else{
    if($Day){Remove-Item "$root\progress.jsonl","$root\challenge.json" -ErrorAction SilentlyContinue}
    # A game left over from a broken start still holds the picture file.
    if($lane){Clear-LaunchOrphan}
    if(Test-Path "$root\field.rgb"){Remove-Item "$root\field.rgb" -ErrorAction Stop}
    $extra=@()
    $options=@('LARECOMP_SHADER_PREP=0','LARECOMP_FPS=30',"LARECOMP_SCREENSHOT_EVERY=$step",
        'LARECOMP_PREFETCH=0','LARECOMP_PCACHE_MB=64',
        'LARECOMP_UNIT_HEAP_SCALE=1','LARECOMP_SYNC_SHADERS=1')+$sound
    if($lane){
        if($Single){Assert-OtherClosed}
        Remove-Item "$root\rate.txt" -ErrorAction SilentlyContinue
        $line=& "$root\run.ps1" $Save @options
    }else{
        $line=& D:\swsh\run.ps1 link1 LARECOMP_NO_SCALE=1 LARECOMP_VK_SUBS=2 LARECOMP_SHOT_RAW=D:/swsh/link1/field.rgb @options
    }
    $line
    if ($line -notmatch '^pid (\d+)$'){throw 'start failed'}
    if($lane){
        $started=[int]$Matches[1]
        $owned=Get-LaneGame
        if(!$owned -or $owned.Id -ne $started){throw 'wrong launch'}
        $game=$owned
        $extra=@('--target',(Get-Generation $game))
    }else{$game=Get-Process -Id $Matches[1]}
    if($Day -and !$lane){
        $null=$game.Handle
        if($game.Path -ne $swordExe){$game=$null;throw 'unexpected executable'}
        @{lane='solo';pid=$game.Id;born=[string]$game.StartTime.ToFileTimeUtc();path=$game.Path}|ConvertTo-Json -Compress|Set-Content -Encoding ASCII "$root\game.tmp"
        Move-Item -Force "$root\game.tmp" "$root\game.json"
    }
    }
    $stopFile=if($Day){"$root\stop-$(Get-Generation $game)"}else{"$root\stop"}
    $null=$game.Handle   # without it the exit code cannot be read later
    $trim8=@()
    if($Air){$trim8=@('--trim')}
    while(!$game.HasExited){
      try{
        if(Test-Path $stopFile){
            $endReason='requested'
            try{$endReason+=" $(Get-Content "$root\why-$(Get-Generation $game)" -TotalCount 1)"}catch{}
            break
        }
        if(!$Day -and ((Get-Date)-$start).TotalMinutes -ge 105){$endReason='requested trial deadline';break}
        if($Day){try{[IO.File]::WriteAllText("$root\lease","$PID")}catch{Write-Warning 'lease write failed'}}
        try{Ensure-Reader observe (@('--speed',"$Speed")+$extra)}catch{Write-Warning "observe: $($_.Exception.Message)"}
        try{Ensure-Reader stills $trim8}catch{Write-Warning "stills: $($_.Exception.Message)"}
        try{Read-Load}catch{Write-Warning "reading: $($_.Exception.Message)"}
        if($endReason){break}
        if($Air -and ((Get-Date)-$staged).TotalSeconds -gt 60){
            # No window yet just after the start: asked again at once. Sound routing errors are warnings.
            try{"stage: $(& "$root\stage.ps1")"; $staged=Get-Date}catch{
                "stage: $($_.Exception.Message)"
                if($_.Exception.Message -ne 'no window yet'){$staged=Get-Date}
            }
        }
        if($lane -and ((Get-Date)-$start).TotalSeconds -gt 45 -and !(Test-Path "$root\field.rgb")){Write-Warning 'raw picture missing'}
        if(!$lane){Get-ChildItem $frames -Filter 'frame_*.png' | Where-Object Name -match '^frame_\d+\.png$' | Sort-Object LastWriteTime -Descending | Select-Object -Skip 4 | ForEach-Object { $_.Delete() }
        }
      }catch{Write-Warning "watch loop: $($_.Exception.Message)"}
      Start-Sleep -Milliseconds 900
    }
} finally {
    if($game -and ($game.HasExited -or $endReason)){
        if($game.HasExited){$endReason='game exited without watcher request'}
        else{
            "ending $($game.Id) by watcher $PID $endReason"
            if($lane){$game.Kill()}else{Stop-Process -InputObject $game -Force}
            $game.WaitForExit()
        }
        try{Write-GameExit $root $game "watcher $PID $endReason"}catch{Write-Warning 'exit code unavailable'}
        try{if($Day){Clear-NewPermit $Save}}catch{}
        New-Item -Path "$root\stop" -ItemType File -Force | Out-Null
        Remove-Item "$root\lease","$root\rate.txt" -ErrorAction SilentlyContinue
        foreach($name8 in 'observe','stills'){
            try{$p8=Get-Helper $name8;if($p8){$null=$p8.WaitForExit(3000)}}catch{}
        }
        'stopped'
    }
}
