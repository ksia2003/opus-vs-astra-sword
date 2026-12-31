# cable.ps1 on|off|before|check|mix : puts our SDL3.dll in front of the port's own one, or takes it away again. Only while Sword is off.
# on: the present build (two games share the cable, one heard at a time). before: the build from before that (no mixing; watch.ps1
# then leaves lane b without sound). check prints 'cable' only when both files are exactly ones we know; nothing may unmute the game
# otherwise. mix prints 'mix' only when the present build is in place.
param([ValidateSet('on','off','before','check','mix')][string]$Do='check')
$ErrorActionPreference='Stop'
$app='D:\swsh\app\SwShRecomp'
$own='7c856cc78c474d4b6463502ecfcfdf2b5f331c6aab14309fcca374a73009305a'
$ours='36f04dc07c177317d3de95758367e882f3f118db958c29a3fbe3774f629fe6bb'
$old='c634714a3bbedc6d309d00de7afd214483ad797e5648ce0867a5f12d200e4c2f'
function Sum($f){ if(Test-Path $f){ (Get-FileHash $f -Algorithm SHA256).Hash.ToLower() } else { '' } }
if($Do -notin 'check','mix' -and (Get-Process SwShRecomp -ErrorAction SilentlyContinue)){ throw 'Sword is running' }
if($Do -in 'on','before'){
    $from,$sum=if($Do -eq 'on'){"$PSScriptRoot\SDL3-cable.dll",$ours}else{"$PSScriptRoot\SDL3-cable-before.dll",$old}
    if((Sum $from) -ne $sum){ throw 'not our build' }
    if((Sum "$app\SDL3_real.dll") -ne $own){
        if((Sum "$app\SDL3.dll") -ne $own){ throw 'the port own SDL3.dll is not there' }
        Copy-Item "$app\SDL3.dll" "$app\SDL3_real.dll"
    }
    Copy-Item $from "$app\SDL3.dll" -Force
}
if($Do -eq 'off' -and (Sum "$app\SDL3_real.dll") -eq $own){ Copy-Item "$app\SDL3_real.dll" "$app\SDL3.dll" -Force }
$now=Sum "$app\SDL3.dll"
$real=(Sum "$app\SDL3_real.dll") -eq $own
if($Do -eq 'mix'){ if($real -and $now -eq $ours){'mix'}else{'no'} }
elseif($real -and $now -in $ours,$old){ 'cable' } elseif($now -eq $own){ 'original' } else { 'unknown' }
