# capture_window.ps1 - 제목에 글자가 들어 있는 창 하나를 앞으로 가져와 그 창 영역만 PNG 로 저장한다 (교안 화면 캡처용)
#   powershell -File tools\capture_window.ps1 -Title "Docker Desktop" -Out tools\annot_base\dk_containers.png
#   (원본은 tools/annot_base 에 두고, tools/annotate.py 가 가림·강조 상자를 그려 docs/images 로 낸다)
param(
    [Parameter(Mandatory = $true)][string]$Title,
    [Parameter(Mandatory = $true)][string]$Out,
    [int]$Delay = 700
)
Add-Type -AssemblyName System.Drawing
Add-Type @"
using System;
using System.Text;
using System.Collections.Generic;
using System.Runtime.InteropServices;
public class W {
  public delegate bool EnumProc(IntPtr h, IntPtr p);
  [DllImport("user32.dll")] public static extern bool EnumWindows(EnumProc f, IntPtr p);
  [DllImport("user32.dll", CharSet = CharSet.Unicode)] public static extern int GetWindowText(IntPtr h, StringBuilder s, int n);
  [DllImport("user32.dll")] public static extern bool IsWindowVisible(IntPtr h);
  [DllImport("user32.dll")] public static extern bool SetForegroundWindow(IntPtr h);
  [DllImport("user32.dll")] public static extern bool ShowWindow(IntPtr h, int n);
  [DllImport("user32.dll")] public static extern bool IsIconic(IntPtr h);
  [DllImport("dwmapi.dll")] public static extern int DwmGetWindowAttribute(IntPtr h, int a, out RECT r, int s);
  [DllImport("user32.dll")] public static extern bool GetWindowRect(IntPtr h, out RECT r);
  [DllImport("user32.dll")] public static extern bool SetProcessDPIAware();
  public struct RECT { public int L, T, R, B; }
  public static IntPtr Find(string part) {
    IntPtr found = IntPtr.Zero;
    EnumWindows(delegate (IntPtr h, IntPtr p) {
      if (!IsWindowVisible(h)) return true;
      var sb = new StringBuilder(512); GetWindowText(h, sb, 512);
      if (sb.ToString().Contains(part)) { found = h; return false; }
      return true;
    }, IntPtr.Zero);
    return found;
  }
}
"@
[W]::SetProcessDPIAware() | Out-Null
$h = [W]::Find($Title)
if ($h -eq [IntPtr]::Zero) { throw "창을 찾지 못함: $Title" }
if ([W]::IsIconic($h)) { [W]::ShowWindow($h, 9) | Out-Null }   # 9 = 최소화된 창 되살리기
[W]::SetForegroundWindow($h) | Out-Null
Start-Sleep -Milliseconds $Delay
$r = New-Object W+RECT
# 9 = DWMWA_EXTENDED_FRAME_BOUNDS : 그림자를 뺀 실제 창 테두리. 안 되면 보통 창 크기
$hr = [W]::DwmGetWindowAttribute($h, 9, [ref]$r, 16)
if ($hr -ne 0 -or $r.R -le $r.L) { [W]::GetWindowRect($h, [ref]$r) | Out-Null }
$w = $r.R - $r.L; $hh = $r.B - $r.T
$bmp = New-Object System.Drawing.Bitmap $w, $hh
$g = [System.Drawing.Graphics]::FromImage($bmp)
$g.CopyFromScreen($r.L, $r.T, 0, 0, $bmp.Size)
$bmp.Save($Out, [System.Drawing.Imaging.ImageFormat]::Png)
$g.Dispose(); $bmp.Dispose()
"saved: $Out ($w x $hh)"
