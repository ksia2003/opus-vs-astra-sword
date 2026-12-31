# check.ps1 <save name> : what day.py on wants to know about the PC, as one line of JSON. Changes nothing.
param([string]$Save='link1')
$ErrorActionPreference='Stop'
$root='D:\swsh\link1'
if($PSScriptRoot -like 'D:\swsh\lane-*'){. "$PSScriptRoot\lane.ps1"; Assert-LaneSave $Save}
$os=Get-CimInstance Win32_OperatingSystem
try{
    $v=& C:\Windows\System32\nvidia-smi.exe --query-gpu=memory.used --format=csv,noheader,nounits
    if($LASTEXITCODE -eq 0 -and $v -match '^\d+$'){$gpu=[int]$v/1024}
}catch{Write-Verbose "GPU meter unavailable"}
$names='SwShRecomp','azahar','StarRail','GenshinImpact','YuanShen','ZenlessZoneZero','LeagueClient','LeagueOfLegends','League of Legends','LeagueClientUx*','TFTClient*','VALORANT*','Overwatch','eldenring','cs2','LostArk','MapleStory','eden','yuzu'
$games=@(Get-Process $names -ErrorAction SilentlyContinue | ForEach-Object ProcessName | Sort-Object -Unique)
# what an earlier run may have left behind; matched by its full place on the disk
$left=@(Get-CimInstance Win32_Process | Where-Object { $_.ProcessId -ne $PID -and ($_.CommandLine -match 'swsh\\(link1|lane-[ab])\\(watch|day)\.ps1|swsh\\(link1|lane-[ab])\\(observe|stills|maintenance|bridge|near)\.py') } | ForEach-Object { "$($_.ProcessId) $([regex]::Match($_.CommandLine,'(?:link1|lane-[ab])\\([a-z]+\.(ps1|py))').Groups[1].Value)" })
$raw=0; if(Test-Path "$root\field.rgb"){$raw=(Get-Item "$root\field.rgb").Length/1GB}
$frames=@(Get-ChildItem 'D:\swsh\app\SwShRecomp\build' -Filter 'frame_*.png' -ErrorAction SilentlyContinue).Count
$cable=& "$root\cable.ps1" check
$sound=@(Get-CimInstance Win32_SoundDevice | Where-Object { $_.Name -like 'VB-Audio Virtual Cable*' -and $_.Status -eq 'OK' }).Count
$exe=(Get-FileHash 'D:\swsh\app\SwShRecomp\SwShRecomp.exe' -Algorithm SHA256).Hash.ToLower()
$room=if($lane){Get-LaneRoom $os}else{$os.FreeVirtualMemory/1MB}
@{free=$os.FreeVirtualMemory/1MB;room=$room;ram=$os.FreePhysicalMemory/1MB;gpu=$gpu;disk=(Get-PSDrive D).Free/1GB+$raw;c=(Get-PSDrive C).Free/1GB
  games=$games;left=$left;frames=$frames;cable="$cable";sound=$sound;exe=$exe;obs=[bool](Get-Process obs64 -ErrorAction SilentlyContinue)
  saved=(Test-Path "D:\swsh\save-$Save\save_0\main");new=((Test-Path "$root\new.allow") -and "$(Get-Content "$root\new.allow" -TotalCount 1)".Trim() -eq $Save)}|ConvertTo-Json -Compress
