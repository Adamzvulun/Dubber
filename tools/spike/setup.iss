; Throwaway spike (PLAN 5.1, #83): a per-user Inno Setup install with a hidden step, no admin, no console.
#define AppName "Dubber Spike"
[Setup]
AppId={{6F1D2B9A-0C1E-4E59-9E43-5D1C0A0B5A01}
AppName={#AppName}
AppVersion=0.0.1
AppPublisher=Dubber
DefaultDirName={autopf}\DubberSpike
PrivilegesRequired=lowest
OutputBaseFilename=DubberSpikeSetup
WizardStyle=modern
DisableProgramGroupPage=yes
[Languages]
Name: "en"; MessagesFile: "compiler:Default.isl"
Name: "ru"; MessagesFile: "compiler:Languages\Russian.isl"
Name: "he"; MessagesFile: "compiler:Languages\Hebrew.isl"
[Files]
Source: "window_check.py"; DestDir: "{app}"
[Icons]
Name: "{autoprograms}\{#AppName}"; Filename: "{app}\window_check.py"; AppUserModelID: "Dubber.App"
[Run]
Filename: "{cmd}"; Parameters: "/c echo hidden-step-ran > ""{app}\hidden.txt"""; Flags: runhidden
