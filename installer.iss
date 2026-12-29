; Inno Setup script. Run build.ps1, which compiles the game first.
#ifndef AppVersion
  #define AppVersion "1.0.0"
#endif

[Setup]
AppId={{C619E62F-4569-5CD2-869D-27B07D517FC5}
AppName=LED Reversi
AppVersion={#AppVersion}
AppVerName=LED Reversi {#AppVersion}
DefaultDirName={autopf}\LED Reversi
DefaultGroupName=LED Reversi
DisableProgramGroupPage=yes
; Installs for the current user, so no administrator password is needed.
PrivilegesRequired=lowest
ArchitecturesAllowed=x64compatible
ArchitecturesInstallIn64BitMode=x64compatible
MinVersion=10.0
OutputDir=dist
OutputBaseFilename=LEDReversiSetup-{#AppVersion}
UninstallDisplayIcon={app}\LEDReversi.exe
SetupIconFile=assets\icon.ico
Compression=lzma2
SolidCompression=yes
WizardStyle=modern

[Tasks]
Name: "desktopicon"; Description: "Put a shortcut on the &desktop"

[InstallDelete]
; Clear the old version's libraries when upgrading.
Type: filesandordirs; Name: "{app}\_internal"

[Files]
Source: "dist\LEDReversi\*"; DestDir: "{app}"; Flags: recursesubdirs ignoreversion

[Icons]
Name: "{autoprograms}\LED Reversi"; Filename: "{app}\LEDReversi.exe"
Name: "{autodesktop}\LED Reversi"; Filename: "{app}\LEDReversi.exe"; Tasks: desktopicon

[Run]
Filename: "{app}\LEDReversi.exe"; Description: "&Play LED Reversi now"; Flags: nowait postinstall skipifsilent
