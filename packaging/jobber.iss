; Inno Setup script: wraps dist\Jobber\ into Jobber-Setup.exe.  CI runs:  iscc /DAppVersion=1.2.3 packaging\jobber.iss
#ifndef AppVersion
  #define AppVersion "0.0.0"
#endif

[Setup]
AppId={{6F1E2B9A-4C1D-4E7A-9B53-3A9C2E7D10AB}
AppName=Jobber
AppVersion={#AppVersion}
AppPublisher=Jobber (open source)
AppPublisherURL=https://github.com/fourthgenius/jobber
DefaultDirName={localappdata}\Programs\Jobber
DefaultGroupName=Jobber
DisableProgramGroupPage=yes
PrivilegesRequired=lowest
OutputDir=..\dist
OutputBaseFilename=Jobber-Setup
SetupIconFile=..\dist\icon.ico
UninstallDisplayIcon={app}\Jobber.exe
Compression=lzma2
SolidCompression=yes
WizardStyle=modern
CloseApplications=yes

[Tasks]
Name: "desktopicon"; Description: "Create a desktop shortcut"; GroupDescription: "Shortcuts:"
Name: "autostart"; Description: "Start Jobber when I sign in to Windows"; GroupDescription: "Shortcuts:"; Flags: unchecked

[Files]
Source: "..\dist\Jobber\*"; DestDir: "{app}"; Flags: recursesubdirs ignoreversion

[Icons]
Name: "{group}\Jobber"; Filename: "{app}\Jobber.exe"
Name: "{userdesktop}\Jobber"; Filename: "{app}\Jobber.exe"; Tasks: desktopicon
Name: "{userstartup}\Jobber"; Filename: "{app}\Jobber.exe"; Tasks: autostart

[Run]
Filename: "{app}\Jobber.exe"; Description: "Open Jobber now"; Flags: nowait postinstall skipifsilent

[UninstallRun]
; Remove the daily 8:30 task if it was set up. Your data in %APPDATA%\Jobber is kept.
Filename: "schtasks"; Parameters: "/Delete /TN JobberDaily /F"; Flags: runhidden; RunOnceId: "DelDaily"
