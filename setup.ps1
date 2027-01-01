# Starts Screen Recorder in Blood Language with Windows and pins its folder in File Explorer. Safe to run again.
# Undo: delete "Screen Recorder in Blood Language" from shell:startup, and right-click the folder > Unpin.
$exe = "$HOME\bin\screen-recorder-in-blood-language.exe"
$folder = "$HOME\Videos\Recordings"
New-Item -ItemType Directory -Force $folder | Out-Null
$link = (New-Object -ComObject WScript.Shell).CreateShortcut("$([Environment]::GetFolderPath('Startup'))\Screen Recorder in Blood Language.lnk")
$link.TargetPath = $exe
$link.WorkingDirectory = "$HOME\bin"
$link.Save()
$shell = New-Object -ComObject Shell.Application
$pins = 'shell:::{679f85cb-0220-4080-b29b-5540cc05aab6}'
function Test-Pinned { @($shell.Namespace($pins).Items() | Where-Object { $_.Path -eq $folder }).Count -gt 0 }
if (-not (Test-Pinned)) { $shell.Namespace($folder).Self.InvokeVerb('pintohome'); Start-Sleep 2 }
# Swap out the copy under the old name, if there is one.
Get-Process blood-recorder -ErrorAction SilentlyContinue | Stop-Process
Start-Sleep 1
$old = "$([Environment]::GetFolderPath('Startup'))\Blood Recorder.lnk"
if (Test-Path $old) { Remove-Item $old }
Start-Process $exe
Start-Sleep 1
"startup link: $(Test-Path $link.FullName)"
"pinned: $(Test-Pinned)"
"running: $([bool](Get-Process screen-recorder-in-blood-language -ErrorAction SilentlyContinue))"
"old link gone: $(-not (Test-Path $old))"
