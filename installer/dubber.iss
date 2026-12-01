; DubberSetup.exe (PLAN 5.4, ADR-051): a per-user install with no console window at any step.
; Build: see installer/README.md (CI: .github/workflows/installer.yml). This file is UTF-8 with a BOM (Cyrillic, Hebrew).

#if Ver < EncodeVer(7, 0, 0)
  #error Inno Setup 7 or newer is required (SetupArchitecture, ExecAndLogOutput, ArchiveExtraction=full)
#endif
#ifndef AppVersion
  #error Pass the version: ISCC /DAppVersion=x.y.z installer\dubber.iss (it is __version__ in dubber/__init__.py)
#endif
#define ShortcutName "Дубляж видео"

[Setup]
; Never change AppId: Windows finds the installed Dubber (upgrade, uninstall) by it.
AppId={{FD80435C-0F36-439D-92F4-54A7DDF97C5A}
AppName=Dubber
AppVersion={#AppVersion}
AppPublisher=Dubber
AppPublisherURL=https://ledubber.com
DefaultDirName={autopf}\Dubber
DisableProgramGroupPage=yes
PrivilegesRequired=lowest
SetupArchitecture=x64
ArchitecturesAllowed=x64compatible
ArchitecturesInstallIn64BitMode=x64compatible
WizardStyle=modern dynamic
SetupIconFile=..\dubber\assets\dubber.ico
UninstallDisplayIcon={app}\app\dubber\assets\dubber.ico
LicenseFile=..\LICENSE
OutputDir=Output
OutputBaseFilename=DubberSetup
Compression=lzma2/max
SolidCompression=yes
; full: ExtractArchive reads .zip (the ffmpeg download)
ArchiveExtraction=full
; pythonw.exe has no window to close politely; Restart Manager stops a running Dubber before its files are replaced
CloseApplications=force
SetupLogging=yes

[Languages]
Name: "ru"; MessagesFile: "compiler:Languages\Russian.isl"
Name: "en"; MessagesFile: "compiler:Default.isl"
Name: "he"; MessagesFile: "compiler:Languages\Hebrew.isl"

[CustomMessages]
ru.StepsTitle=Установка компонентов
ru.StepsDesc=Скачиваются и устанавливаются компоненты программы (около 1 ГБ). Это займёт 10–15 минут.
ru.StepFfmpeg=Распаковка ffmpeg…
ru.StepVC=Установка библиотек Microsoft Visual C++. Если Windows спросит разрешение, нажмите «Да».
ru.StepWebView2=Установка Microsoft Edge WebView2…
ru.StepPackages=Установка компонентов программы (попытка %1 из 3)…
ru.DownloadFailed=Не удалось скачать компоненты. Проверьте подключение к интернету и нажмите «Повтор».
ru.FfmpegFailed=Не удалось установить ffmpeg. Запустите установку ещё раз.
ru.VCFailed=Не удалось установить библиотеки Microsoft Visual C++. Перезагрузите компьютер и запустите установку ещё раз.
ru.PackagesFailed=Не удалось установить компоненты программы. Проверьте подключение к интернету и нажмите «Повтор».%n%nПодробный журнал: %1
ru.LaunchDubber=Запустить «Дубляж видео»
ru.ShortcutComment=Дубляж видео: озвучка видео на русском и других языках
ru.DeleteData=Удалить также настройки и кэш «Дубляжа»?%n%n%1%n%nГотовые видео в папке «Видео\Dubber» останутся.

en.StepsTitle=Installing components
en.StepsDesc=Downloading and installing the program's components (about 1 GB). This takes 10–15 minutes.
en.StepFfmpeg=Unpacking ffmpeg…
en.StepVC=Installing the Microsoft Visual C++ libraries. If Windows asks for permission, click Yes.
en.StepWebView2=Installing Microsoft Edge WebView2…
en.StepPackages=Installing the program's components (attempt %1 of 3)…
en.DownloadFailed=Couldn't download the components. Check your internet connection and click Retry.
en.FfmpegFailed=Couldn't install ffmpeg. Run Setup again.
en.VCFailed=Couldn't install the Microsoft Visual C++ libraries. Restart the computer and run Setup again.
en.PackagesFailed=Couldn't install the program's components. Check your internet connection and click Retry.%n%nDetailed log: %1
en.LaunchDubber=Launch Dubber
en.ShortcutComment=Dubber: dub videos into Russian and other languages
en.DeleteData=Also delete Dubber's settings and cache?%n%n%1%n%nYour finished videos in Videos\Dubber are kept.

he.StepsTitle=התקנת רכיבים
he.StepsDesc=מוריד ומתקין את רכיבי התוכנה (כ-1 GB). זה ייקח 10–15 דקות.
he.StepFfmpeg=פורס את ffmpeg…
he.StepVC=מתקין את ספריות Microsoft Visual C++. אם Windows יבקש אישור, לחצו "כן".
he.StepWebView2=מתקין את Microsoft Edge WebView2…
he.StepPackages=מתקין את רכיבי התוכנה (ניסיון %1 מתוך 3)…
he.DownloadFailed=לא ניתן היה להוריד את הרכיבים. בדקו את החיבור לאינטרנט ולחצו "נסה שוב".
he.FfmpegFailed=לא ניתן היה להתקין את ffmpeg. הפעילו את ההתקנה שוב.
he.VCFailed=לא ניתן היה להתקין את ספריות Microsoft Visual C++. הפעילו מחדש את המחשב והפעילו את ההתקנה שוב.
he.PackagesFailed=לא ניתן היה להתקין את רכיבי התוכנה. בדקו את החיבור לאינטרנט ולחצו "נסה שוב".%n%nיומן מפורט: %1
he.LaunchDubber=הפעל את Dubber
he.ShortcutComment=Dubber: דיבוב סרטונים לרוסית ולשפות נוספות
he.DeleteData=למחוק גם את ההגדרות והמטמון של Dubber?%n%n%1%n%nהסרטונים המוכנים בתיקייה Videos\Dubber יישמרו.

[Tasks]
Name: "desktopicon"; Description: "{cm:CreateDesktopIcon}"; GroupDescription: "{cm:AdditionalIcons}"

[Files]
; Both folders are prepared by CI (installer/README.md): python-build-standalone and `git archive` of the repo
Source: "build\python\*"; DestDir: "{app}\python"; Flags: ignoreversion recursesubdirs createallsubdirs
Source: "build\app\*"; DestDir: "{app}\app"; Flags: ignoreversion recursesubdirs createallsubdirs

[Icons]
Name: "{autoprograms}\{#ShortcutName}"; Filename: "{app}\python\pythonw.exe"; Parameters: "-m dubber.app"; WorkingDir: "{app}\app"; IconFilename: "{app}\app\dubber\assets\dubber.ico"; Comment: "{cm:ShortcutComment}"; AppUserModelID: "Dubber.App"
Name: "{autodesktop}\{#ShortcutName}"; Filename: "{app}\python\pythonw.exe"; Parameters: "-m dubber.app"; WorkingDir: "{app}\app"; IconFilename: "{app}\app\dubber\assets\dubber.ico"; Comment: "{cm:ShortcutComment}"; AppUserModelID: "Dubber.App"; Tasks: desktopicon

[Run]
Filename: "{app}\python\pythonw.exe"; Parameters: "-m dubber.app"; WorkingDir: "{app}\app"; Description: "{cm:LaunchDubber}"; Flags: postinstall nowait skipifsilent; Check: InstallOK
; After a silent update (dubber/update.py passes /LAUNCH=1), start Dubber again
Filename: "{app}\python\pythonw.exe"; Parameters: "-m dubber.app"; WorkingDir: "{app}\app"; Flags: nowait runasoriginaluser; Check: InstallOK and WantLaunch

[UninstallDelete]
; What pip, Python and the program created beside the installed files.
; User data lives in Videos\Dubber and %LocalAppData%\Dubber (ADR-051 addendum); see CurUninstallStepChanged.
Type: filesandordirs; Name: "{app}\python"
; {app}\app: everything but user data goes in CurUninstallStepChanged (RemoveProgramFiles); updates add files Inno
; didn't install, and data the migration couldn't move (or a folder the user chose there) must stay.
Type: files; Name: "{app}\install.log"

[Code]
const
  FfmpegUrl1 = 'https://www.gyan.dev/ffmpeg/builds/ffmpeg-release-essentials.zip';
  FfmpegUrl2 = 'https://github.com/BtbN/FFmpeg-Builds/releases/download/latest/ffmpeg-master-latest-win64-gpl.zip';
  VCRedistUrl = 'https://aka.ms/vs/17/release/vc_redist.x64.exe';
  WebView2Url = 'https://go.microsoft.com/fwlink/p/?LinkId=2124703';
  WebView2Key = 'SOFTWARE\Microsoft\EdgeUpdate\Clients\{F3017226-FE2A-4295-8BDF-00C3A9A7E4C5}';
  PipAttempts = 3;

var
  DownloadPage: TDownloadWizardPage;
  StepPage: TOutputMarqueeProgressWizardPage;
  NeedFfmpeg, NeedVC, NeedWebView2, InstallFailed: Boolean;

// Same rule as Test-VCRuntime in scripts/windows/dubber.ps1: all four DLLs, msvcp140 14.40+
function VCRuntimeOK: Boolean;
var
  Major, Minor, Rev, Build: Word;
begin
  Result := FileExists(ExpandConstant('{sys}\msvcp140_1.dll')) and
    FileExists(ExpandConstant('{sys}\vcruntime140.dll')) and
    FileExists(ExpandConstant('{sys}\vcruntime140_1.dll')) and
    GetVersionComponents(ExpandConstant('{sys}\msvcp140.dll'), Major, Minor, Rev, Build) and
    ((Major > 14) or ((Major = 14) and (Minor >= 40)));
end;

// Microsoft's documented check: a "pv" value that is present and not 0.0.0.0, machine-wide or per-user
function WebView2OK: Boolean;
var
  V: String;
begin
  Result := RegQueryStringValue(HKLM32, WebView2Key, 'pv', V) and (V <> '') and (V <> '0.0.0.0');
  if not Result then
  begin
    V := '';
    Result := RegQueryStringValue(HKCU, WebView2Key, 'pv', V) and (V <> '') and (V <> '0.0.0.0');
  end;
end;

function FfmpegPresent(const AppDir: String): Boolean;
begin
  Result := FileExists(AppDir + '\app\ffmpeg\bin\ffmpeg.exe') and FileExists(AppDir + '\app\ffmpeg\bin\ffprobe.exe');
end;

function WantLaunch: Boolean;
begin
  Result := WizardSilent and (ExpandConstant('{param:LAUNCH|0}') = '1');
end;

function InstallOK: Boolean;
begin
  Result := not InstallFailed;
end;

procedure Fail(const Msg: String);
begin
  InstallFailed := True;
  Log(Msg);
  SuppressibleMsgBox(Msg, mbCriticalError, MB_OK, IDOK);
end;

procedure InitializeWizard;
begin
  DownloadPage := CreateDownloadPage(SetupMessage(msgWizardPreparing), SetupMessage(msgPreparingDesc), nil);
  DownloadPage.ShowBaseNameInsteadOfUrl := True;
  StepPage := CreateOutputMarqueeProgressPage(CustomMessage('StepsTitle'), CustomMessage('StepsDesc'));
end;

function TryDownload(const Url, BaseName: String): Boolean;
begin
  DownloadPage.Clear;
  DownloadPage.Add(Url, BaseName, '');
  try
    DownloadPage.Download;  // into {tmp}
    Result := True;
  except
    Log(Format('Download failed: %s: %s', [Url, GetExceptionMessage]));
    Result := False;
  end;
end;

// Downloads what this PC lacks into {tmp}; the install steps after the file copy use them
function DownloadAll: Boolean;
begin
  NeedFfmpeg := not FfmpegPresent(RemoveBackslash(WizardDirValue));
  NeedVC := not VCRuntimeOK;
  NeedWebView2 := not WebView2OK;
  Log(Format('Needs: ffmpeg=%d vc=%d webview2=%d', [Ord(NeedFfmpeg), Ord(NeedVC), Ord(NeedWebView2)]));
  Result := True;
  if not (NeedFfmpeg or NeedVC or NeedWebView2) then
    Exit;
  DownloadPage.Show;
  try
    if NeedFfmpeg then
    begin
      Result := TryDownload(FfmpegUrl1, 'ffmpeg.zip');
      if not Result then
        Result := TryDownload(FfmpegUrl2, 'ffmpeg.zip');
    end;
    if Result and NeedVC then
      Result := TryDownload(VCRedistUrl, 'vc_redist.x64.exe');
    // Optional: without WebView2 the program still works in the browser
    if Result and NeedWebView2 then
      NeedWebView2 := TryDownload(WebView2Url, 'MicrosoftEdgeWebview2Setup.exe');
  finally
    DownloadPage.Hide;
  end;
end;

function NextButtonClick(CurPageID: Integer): Boolean;
begin
  Result := True;
  if CurPageID = wpReady then
    repeat
      Result := DownloadAll;
    until Result or (SuppressibleMsgBox(CustomMessage('DownloadFailed'), mbError, MB_RETRYCANCEL, IDCANCEL) <> IDRETRY);
end;

function ExtractProgress(const ArchiveName, FileName: String; const Progress, ProgressMax: Int64): Boolean;
begin
  StepPage.Animate;
  Result := True;
end;

// The folder inside the zip that holds bin\ffmpeg.exe (its name changes with every ffmpeg build)
function FindFfmpegTop(const Dir: String): String;
var
  FR: TFindRec;
begin
  Result := '';
  if FindFirst(Dir + '\*', FR) then
    try
      repeat
        if ((FR.Attributes and FILE_ATTRIBUTE_DIRECTORY) <> 0) and (FR.Name <> '.') and (FR.Name <> '..') and
           FileExists(Dir + '\' + FR.Name + '\bin\ffmpeg.exe') then
          Result := Dir + '\' + FR.Name;
      until (Result <> '') or not FindNext(FR);
    finally
      FindClose(FR);
    end;
end;

// Into {app}\app\ffmpeg\bin, which dubber/config.py use_local_ffmpeg() puts on PATH
procedure InstallFfmpeg;
var
  Unpack, Top, Dest: String;
begin
  StepPage.SetText(CustomMessage('StepFfmpeg'), '');
  Unpack := ExpandConstant('{tmp}\ffmpeg');
  Dest := ExpandConstant('{app}\app\ffmpeg\bin');
  try
    ExtractArchive(ExpandConstant('{tmp}\ffmpeg.zip'), Unpack, '', True, @ExtractProgress);
  except
    Log('ffmpeg extraction failed: ' + GetExceptionMessage);
  end;
  Top := FindFfmpegTop(Unpack);
  ForceDirectories(Dest);
  if (Top = '') or not CopyFile(Top + '\bin\ffmpeg.exe', Dest + '\ffmpeg.exe', False) or
     not CopyFile(Top + '\bin\ffprobe.exe', Dest + '\ffprobe.exe', False) or
     not FfmpegPresent(ExpandConstant('{app}')) then
    Fail(CustomMessage('FfmpegFailed'));
end;

// vc_redist asks for admin itself (Windows' own prompt); ShellExec so that prompt can appear. The re-check decides.
procedure InstallVC;
var
  Code: Integer;
begin
  StepPage.SetText(CustomMessage('StepVC'), '');
  if not ShellExec('', ExpandConstant('{tmp}\vc_redist.x64.exe'), '/install /passive /norestart', '',
                   SW_SHOWNORMAL, ewWaitUntilTerminated, Code) then
    Log('vc_redist did not start: ' + SysErrorMessage(Code));
  if not VCRuntimeOK then
    Fail(CustomMessage('VCFailed'));
end;

procedure InstallWebView2;
var
  Code: Integer;
begin
  StepPage.SetText(CustomMessage('StepWebView2'), '');
  if not ShellExec('', ExpandConstant('{tmp}\MicrosoftEdgeWebview2Setup.exe'), '/silent /install', '',
                   SW_HIDE, ewWaitUntilTerminated, Code) then
    Log('WebView2 setup did not start: ' + SysErrorMessage(Code));
  if not WebView2OK then
    Log('WebView2 still missing; the program falls back to the browser');
end;

procedure PipLine(const S: String; const Error, FirstLine: Boolean);
begin
  if Trim(S) <> '' then
    StepPage.Msg2Label.Caption := Trim(S);
  StepPage.Animate;
end;

function RunPip(const Attempt: Integer): Boolean;
var
  Code: Integer;
begin
  StepPage.SetText(FmtMessage(CustomMessage('StepPackages'), [IntToStr(Attempt)]), '');
  try
    Result := ExecAndLogOutput(ExpandConstant('{app}\python\python.exe'),
      '-m pip install --disable-pip-version-check --no-input --progress-bar off' +
      ' --log "' + ExpandConstant('{app}\install.log') + '" "setuptools>=68" -e "' + ExpandConstant('{app}\app') + '"',
      ExpandConstant('{app}\app'), SW_HIDE, ewWaitUntilTerminated, Code, @PipLine) and (Code = 0);
    if not Result then
      Log(Format('pip attempt %d failed, exit code %d', [Attempt, Code]));
  except
    Log('pip did not start: ' + GetExceptionMessage);
    Result := False;
  end;
end;

// ~1 GB from PyPI: up to 3 tries, then the user chooses Retry (3 more) or Cancel
procedure InstallPackages;
var
  Attempt: Integer;
  OK: Boolean;
begin
  repeat
    Attempt := 0;
    repeat
      Attempt := Attempt + 1;
      OK := RunPip(Attempt);
    until OK or (Attempt >= PipAttempts);
  until OK or (SuppressibleMsgBox(FmtMessage(CustomMessage('PackagesFailed'), [ExpandConstant('{app}\install.log')]),
                                  mbError, MB_RETRYCANCEL, IDCANCEL) <> IDRETRY);
  if not OK then
    InstallFailed := True;
end;

// Before the old launcher's «Дубляж видео» shortcut is replaced: note its folder, so Dubber moves the videos and
// settings from there on its first start (dubber/migrate.py, ADR-051 addendum).
procedure NoteLegacyRoot;
var
  Dir, Note: String;
  Shell, Item: Variant;
  Places, Lines: TArrayOfString;
  I: Integer;
begin
  Note := ExpandConstant('{localappdata}\Dubber\legacy-root.txt');
  if FileExists(Note) then
    Exit;
  SetArrayLength(Places, 2);
  Places[0] := ExpandConstant('{autodesktop}');
  Places[1] := ExpandConstant('{autoprograms}');
  for I := 0 to 1 do
    if FileExists(Places[I] + '\{#ShortcutName}.lnk') then
    try
      // Shell.Application reads a Cyrillic .lnk safely (ADR-025: not WScript.Shell)
      Shell := CreateOleObject('Shell.Application');
      Item := Shell.Namespace(Places[I]).ParseName('{#ShortcutName}.lnk');
      Dir := RemoveBackslashUnlessRoot(Item.GetLink.WorkingDirectory);
      Log('The old shortcut in ' + Places[I] + ' starts in ' + Dir);
      if FileExists(Dir + '\dubber\__init__.py') and (CompareText(Dir, ExpandConstant('{app}\app')) <> 0) then
      begin
        ForceDirectories(ExtractFileDir(Note));
        SetArrayLength(Lines, 1);
        Lines[0] := Dir;
        if SaveStringsToUTF8File(Note, Lines, False) then
          Log('Old Dubber folder noted: ' + Dir);
        Exit;
      end;
    except
      Log('Could not read the old shortcut in ' + Places[I] + ': ' + GetExceptionMessage);
    end;
end;

procedure CurStepChanged(CurStep: TSetupStep);
begin
  if CurStep = ssInstall then
    NoteLegacyRoot;
  if CurStep <> ssPostInstall then
    Exit;
  StepPage.Show;
  try
    if NeedFfmpeg then
      InstallFfmpeg;
    if NeedVC and not InstallFailed then
      InstallVC;
    if NeedWebView2 then
      InstallWebView2;
    if not InstallFailed then
      InstallPackages;
  finally
    StepPage.Hide;
  end;
end;

// Files are in place but the program can't run: tell scripts (and the future silent update) with exit code 10
function GetCustomSetupExitCode: Integer;
begin
  if InstallFailed then
    Result := 10
  else
    Result := 0;
end;

// The uninstaller has no Restart Manager step: stop the Pythons that run from this folder (WMI, no console)
procedure StopDubber;
var
  Locator, Service, Procs, P: Variant;
  I: Integer;
  Prefix, Path: String;
begin
  Prefix := ExpandConstant('{app}\python\');
  Log('Stopping the pythons under ' + Prefix);
  try
    Locator := CreateOleObject('WbemScripting.SWbemLocator');
    Service := Locator.ConnectServer('.', 'root\CIMV2');
    Procs := Service.ExecQuery('SELECT * FROM Win32_Process WHERE Name = ''python.exe'' OR Name = ''pythonw.exe''');
    for I := 0 to Procs.Count - 1 do
    begin
      P := Procs.ItemIndex(I);
      if not VarIsNull(P.ExecutablePath) then
      begin
        Path := P.ExecutablePath;
        Log('Found ' + Path);
        // the exact path first: Lowercase alone did not match a Cyrillic folder in CI
        if (Pos(Prefix, Path) = 1) or (Pos(Lowercase(Prefix), Lowercase(Path)) = 1) then
        begin
          Log('Stopping ' + Path);
          P.Terminate(0);
        end
        else
          Log(Format('Not ours (%d vs %d chars)', [Length(Path), Length(Prefix)]));
      end;
    end;
    Sleep(1000);  // let Windows release the files
  except
    Log('Could not stop a running Dubber: ' + GetExceptionMessage);
  end;
end;

// The same names as dubber/update.py KEEP that hold user data: never deleted by uninstall.
function IsUserData(const Name: String): Boolean;
begin
  Result := (CompareText(Name, 'output') = 0) or (CompareText(Name, 'work') = 0) or
            (CompareText(Name, 'models') = 0) or (CompareText(Name, '.env') = 0) or
            (CompareText(Name, 'glossary.txt') = 0) or (CompareText(Name, 'cookies.txt') = 0);
end;

procedure RemoveProgramFiles;
var
  Dir: String;
  F: TFindRec;
begin
  Dir := ExpandConstant('{app}\app');
  if FindFirst(Dir + '\*', F) then
  try
    repeat
      if (F.Name <> '.') and (F.Name <> '..') and not IsUserData(F.Name) then
      begin
        if (F.Attributes and FILE_ATTRIBUTE_DIRECTORY) <> 0 then
          DelTree(Dir + '\' + F.Name, True, True, True)
        else
          DeleteFile(Dir + '\' + F.Name);
      end
      else if IsUserData(F.Name) then
        Log('Kept user data: ' + Dir + '\' + F.Name);
    until not FindNext(F);
  finally
    FindClose(F);
  end;
  RemoveDir(Dir);  // only if nothing was kept
end;

procedure CurUninstallStepChanged(CurUninstallStep: TUninstallStep);
begin
  if CurUninstallStep = usUninstall then
    StopDubber;
  if CurUninstallStep = usPostUninstall then
    RemoveProgramFiles;
  // The videos (Videos\Dubber) are never deleted; settings and cache only when the user says so (default: keep).
  if (CurUninstallStep = usPostUninstall) and not UninstallSilent and
     DirExists(ExpandConstant('{localappdata}\Dubber')) and
     (MsgBox(FmtMessage(CustomMessage('DeleteData'), [ExpandConstant('{localappdata}\Dubber')]),
             mbConfirmation, MB_YESNO or MB_DEFBUTTON2) = IDYES) then
    DelTree(ExpandConstant('{localappdata}\Dubber'), True, True, True);
end;
