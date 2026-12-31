# stage.ps1 : the running Sword as the broadcast needs it. Its window (started hidden) is shown without taking the focus, below
# every other window and beyond the monitors, where OBS can still take its picture; its sound may only be on the virtual cable.
# An unexpected sound session is reported. Prints one line. Run once after the start and again every minute (the sound every half hour).
param([int]$Width=1536,[int]$Height=864,[switch]$SoundOnly)
if($env:OS -eq 'Windows_NT'){[Diagnostics.Process]::GetCurrentProcess().PriorityClass='BelowNormal'}
$ErrorActionPreference='Stop'
$lane=$null
if($PSScriptRoot -like 'D:\swsh\lane-*'){
    . "$PSScriptRoot\lane.ps1"
    $game=Get-LaneGame
    if(!$game){throw 'no game in lane'}
}else{$game=Get-Process SwShRecomp -ErrorAction Stop | Select-Object -First 1}
if(!('Stage' -as [type])){
Add-Type 'using System;using System.Text;using System.Runtime.InteropServices;public class Stage{public delegate bool E(IntPtr h,IntPtr l);[StructLayout(LayoutKind.Sequential)]public struct R{public int l,t,r,b;}
[DllImport("user32.dll")]public static extern bool SetWindowPos(IntPtr h,IntPtr a,int x,int y,int cx,int cy,uint f);[DllImport("user32.dll")]public static extern bool ShowWindowAsync(IntPtr h,int c);[DllImport("user32.dll")]public static extern bool GetClientRect(IntPtr h,out R r);
[DllImport("user32.dll")]public static extern bool GetWindowRect(IntPtr h,out R r);[DllImport("user32.dll")]public static extern bool EnumWindows(E e,IntPtr l);[DllImport("user32.dll")]public static extern bool SetProcessDPIAware();[DllImport("user32.dll")]public static extern bool IsWindowVisible(IntPtr h);[DllImport("user32.dll")]public static extern bool IsIconic(IntPtr h);
[DllImport("user32.dll")]public static extern uint GetWindowThreadProcessId(IntPtr h,out uint p);[DllImport("user32.dll",CharSet=CharSet.Unicode)]public static extern int GetClassName(IntPtr h,StringBuilder s,int n);[DllImport("user32.dll")]public static extern IntPtr GetForegroundWindow();[DllImport("user32.dll",EntryPoint="GetWindowLongPtrW")]public static extern IntPtr GetLong(IntPtr h,int i);[DllImport("user32.dll",EntryPoint="SetWindowLongPtrW")]public static extern IntPtr SetLong(IntPtr h,int i,IntPtr v);
[DllImport("user32.dll",CharSet=CharSet.Unicode)]public static extern bool SetWindowText(IntPtr h,string text);
public static IntPtr Find(uint pid){IntPtr f=IntPtr.Zero;EnumWindows((h,l)=>{uint p;GetWindowThreadProcessId(h,out p);var s=new StringBuilder(64);GetClassName(h,s,64);if(p==pid&&s.ToString()=="SDL_app"){f=h;return false;}return true;},IntPtr.Zero);return f;}}'
}
[Stage]::SetProcessDPIAware()|Out-Null
$note=''
if(!$SoundOnly){
    $h=[Stage]::Find($game.Id)
    if($h -eq 0){throw 'no window yet'}
    if($lane){[Stage]::SetWindowText($h,"Sword lane $lane")|Out-Null}
    $r=New-Object Stage+R; $c=New-Object Stage+R
    # A window that can never become the active one (WS_EX_NOACTIVATE): with nothing else open Windows once made it the front window by itself.
    $x=[Stage]::GetLong($h,-20).ToInt64()
    if(!($x -band 0x08000000)){[Stage]::SetLong($h,-20,[IntPtr]($x -bor 0x08000000))|Out-Null}
    [Stage]::GetWindowRect($h,[ref]$r)|Out-Null; [Stage]::GetClientRect($h,[ref]$c)|Out-Null
    if($r.l -ne 5000 -or $r.t -ne 3000 -or $c.r -ne $Width -or $c.b -ne $Height -or ![Stage]::IsWindowVisible($h) -or [Stage]::IsIconic($h)){
        # moved away while it is still hidden, shown only then
        for($i=0;$i -lt 2;$i++){
            $w=$Width+($r.r-$r.l)-$c.r; $t=$Height+($r.b-$r.t)-$c.b
            [Stage]::SetWindowPos($h,[IntPtr]1,5000,3000,$w,$t,0x10)|Out-Null
            [Stage]::ShowWindowAsync($h,4)|Out-Null; Start-Sleep -Milliseconds 400
            [Stage]::GetWindowRect($h,[ref]$r)|Out-Null; [Stage]::GetClientRect($h,[ref]$c)|Out-Null
        }
        [Stage]::SetWindowPos($h,[IntPtr]1,5000,3000,0,0,0x11)|Out-Null
        $note=' placed'
    }
    $f=0; [Stage]::GetWindowThreadProcessId([Stage]::GetForegroundWindow(),[ref]$f)|Out-Null
    if($f -eq $game.Id){ [Stage]::ShowWindowAsync($h,0)|Out-Null; Start-Sleep -Milliseconds 300; [Stage]::ShowWindowAsync($h,4)|Out-Null; Start-Sleep -Milliseconds 300; [Stage]::GetWindowThreadProcessId([Stage]::GetForegroundWindow(),[ref]$f)|Out-Null }
    $note="window $($r.l),$($r.t) $($c.r)x$($c.b)$note front=$($f -eq $game.Id) "
}
# Listing every sound device touches them all, also Bluetooth earphones, and can be heard there. Our SDL3.dll opens nothing but the
# cable, so one good look at a game is enough for half an hour.
$seen="$PSScriptRoot\sound-$($game.Id).ok"
if(!$SoundOnly -and (Test-Path $seen) -and ((Get-Date)-(Get-Item $seen).LastWriteTime).TotalMinutes -lt 30){"${note}sound looked at before"; exit}
$csv="$env:TEMP\sword-sound$lane.csv"
# Waited for with a limit: the watcher runs this inside its own loop. At BelowNormal on a full PC the scan did not come back, and the
# watcher stood for 170 s (12-27).
$scan=Start-Process 'C:\Users\player\.herta-bb2\broadcast\svcl.exe' -ArgumentList '/scomma',$csv,'/Columns','"Name,Type,Direction,Device Name,Process ID,Process Path,Volume Percent"' -PassThru -WindowStyle Hidden
if(!$scan.WaitForExit(15000)){$scan.Kill(); throw 'sound look timed out'}
$mine=@(Get-Content $csv | Where-Object { $_ -like '*SwShRecomp.exe*' -and $_ -like "*,$($game.Id),*" })
$away=@($mine | Where-Object { $_ -notlike '*VB-Audio Virtual Cable*' })
if($away.Count){ Write-Warning "sound outside the cable: $($away -join ' / ')"; exit 1 }
# A game started without sound has no session ever. After two minutes none means none: looking again every minute is heard on his earphones.
if($mine.Count -or $lane -eq 'b' -or ((Get-Date)-$game.StartTime).TotalMinutes -ge 2){Get-ChildItem "$PSScriptRoot\sound-*.ok" -ErrorAction SilentlyContinue | Remove-Item -ErrorAction SilentlyContinue; New-Item -ItemType File -Force $seen | Out-Null}
"${note}sound sessions=$($mine.Count) all on the cable"
