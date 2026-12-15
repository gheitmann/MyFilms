# My Films (MyFilms 6.1.2) — Port-Worksheet (MediaPortal 1.39) — Stand: Intake/Build-Start

## Quelle

| | |
|---|---|
| Repo | `github.com/GuzziMP/my-films` (Export von code.google.com/p/my-films), letzter Push 2017-10-08, HEAD `b14a9aa` |
| Klon | `C:\OpenCode\MyFilms` (depth 1, 199 MB) |
| Hauptprojekt | `MyFilms/MyFilmsPlugin.csproj` -> `MyFilms.dll`, OutputType Library, 89 `.cs`-Dateien, alt `PlatformTarget x86`, .NET 4.0 |
| Abhaengigkeiten | Core/Utils/Databases/Common.Utils/Dialogs/DirectShowLib/RemotePlugins (MP), **OnlineVideos** (1.6.1), **OnlineVideos.MediaPortal1**, **SubCentral** (1.2.2), **TraktPlugin** (3.1.0), NLog 4.0/4.2.3, Microsoft.Win32.TaskScheduler 6.2, COMReference `IWshRuntimeLibrary`, ProjectReference `..\Grabber\Grabber.csproj` |
| NuGet (packages.config) | MyFilms: ilmerge 2.14.1208, NLog 4.2.3 — Grabber: HtmlAgilityPack 1.4.9, MediaInfo 0.7.72, NLog 4.2.3, RestSharp 105.2.3, TMDbLib 0.7.7 |

## Bisher erledigt (Build-Infrastruktur)

1. NuGet-Restore des alten `.nuget\NuGet.targets` scheiterte (MSB3073, kein Feed/kein NuGet.exe) -> in allen csproj `RestorePackages=false`, `NuGet.targets`-Import entfernt, `PreBuildEvent` (subwcrev) auf `echo skip`.
2. Referenz-Frameworks aller csproj (`v4.0`/`v3.5`) auf `v4.7.2` gehoben (sonst MSB3644 wegen fehlender .NET-4.0-Verweisassemblys).
3. `Properties\VersionInfo.cs` (von subwcrev erzeugt) in `Build-All`, `Grabber`, `Grabber_Interface`, `Grabber_Interface_New`, `Grabber_Plugin`, `MyFilms` angelegt: `[assembly: System.Reflection.AssemblyVersion("6.1.2.999")]`.
4. Fehlende NuGet-Pakete nach `C:\OpenCode\MyFilms\packages\` geholt: HtmlAgilityPack 1.4.9, NLog 4.2.3, RestSharp 105.2.3, TMDbLib 0.7.7 (nuget.org), **MediaInfo 0.7.72** (nicht auf nuget.org -> MyGet-Feed `mediaportal`: `https://www.myget.org/F/mediaportal/api/v3/flatcontainer/mediainfo/0.7.72/mediainfo.0.7.72.nupkg`).
5. `Grabber` (ProjectReference) baut jetzt (DLLs in `Grabber\bin\Release`), d. h. `build_plugin.py ... x64 AnyCPU` kommt bis zum Projekt MyFilms.

## Geloeste Blocker (weiter)

- `COMReference IWshRuntimeLibrary` (AxImp.exe) entfernt; `CreateShortcut` in `MyFilmsSetup.cs` auf Late-Binding `WScript.Shell` (`Type.GetTypeFromProgID`) umgeschrieben.
- `CS0246 MediaInfoWrapper` -> Referenz auf 1.39 `MediaInfo.Wrapper.dll`, Aufrufe auf `global::MediaInfo.MediaInfoWrapper` (Property `VideoDuration` -> 1.39 `Duration`), Alias `MediaInfo = Grabber.Util.MediaInfo` in `GrabberMediaInfo` umbenannt.
- `CS0122 Load_Config` -> `public static`; `loadParams.MovieId` -> `MovieID`.
- NLog: MyFilms+Grabber gegen die 1.39-`NLog.dll` (1.0.0.505) gebaut; 27 NLog-4-Aufrufe `Logger.X(ex, ...)` auf NLog-1-API umgeschrieben (`mp-tools/myfilms_nlog*.py`).
- `CompatibleVersion("1.39.0.0", "1.5.100.0")`.
- Build x64/x86: 0 Fehler (46 Warnungen), `MyFilms.dll` AnyCPU 1.843.712 B; **Client x64 und x86: laedt** (`file version: 6.1.2.999`, `End loading` 85 ms x64 / 100 ms x86), Sprachdateien `data\language\MyFilms\*` aus `Installer\Language\MyFilms` noetig; MyFilms.log schreibt Version/Build.
- Hinweis: im x64-Testclient war `NLog.dll` (Root) auf 3.1.0 verdreht -> auf die 1.39-Datei (1.0.0.505) zurueckgesetzt (MovingPictures erwartet 1.0.0.505).

## Noch offen

- Paket: `Installer/MyFilms-12.xmp2` als Vorlage, Ziele `%Plugins%\Windows` (MyFilms.dll, Grabber.dll, Abhaengigkeiten), `%Language%\MyFilms`, `%Config%` (Defaults), Skin-Dateien fuer 1.39; MpeIndex/package.py.
- Client-Test des geoeffneten Fensters (Skin), optional Trailer-Unterstuetzung (loggt derzeit `InitializeQueuedTrailerDownloader ... NullReference`).
- Repo/Release + Liste/Wiki.

## Frueherer Blocker (historisch)

`error MSB3091: "AxImp.exe" wurde nicht gefunden ... Microsoft Windows SDK nicht installiert` — die `COMReference Include="IWshRuntimeLibrary"` (COM-Wrapper, `tlbimp`/`AxImp`) braucht das Windows SDK. Kandidaten fuer die Loesung:
- COMReference durch dynamisches COM (`Type.GetTypeFromProgID("WScript.Shell")`) oder `Interop.IWshRuntimeLibrary` ersetzen, falls der Gebrauch klein ist (nur Shell-Link-Erstellung),
- sonst `tlbimp` aus einem vorhandenen SDK/Netz nachziehen.

## Offene naechste Schritte

1. `IWshRuntimeLibrary`-Blocker loesen (siehe oben).
2. Referenzen auf 1.39 umbiegen: `Dialogs`, `Core`, `Utils`, `Databases`, `Common.Utils`, `DirectShowLib`, `RemotePlugins` (1.39); **OnlineVideos / OnlineVideos.MediaPortal1** (aus unserem 1.39-OnlineVideos-Port bzw. NuGet), **SubCentral** (unser 1.39-Port 1.2.7.999), **TraktPlugin** (unser 1.39-Port 6.0.7.999), NLog 4.2.3 aus packages.
3. Plattform: `x86` -> `AnyCPU`; x64-Testclient (API-Umbau pruefen). Native MTN/ffmpeg-x86-Pfade, falls referenziert, in x64-Prozess absichern.
4. Laufzeittest x86/x64 im portable Client, dann Paket (xmp2/Update.xml im `Installer\`-Ordner pruefen), Repo/Release, Liste/Wiki.

## Referenzen fuer den naechsten Lauf

- Bauversuch-Kommando: `python build_plugin.py "C:/OpenCode/MyFilms" "MyFilms/MyFilmsPlugin.csproj" x64 AnyCPU` (Log `%TEMP%\myfilms_build7.log`, letzte Meldung MSB3091 AxImp.exe).
- Helfer: `mp-tools/myfilms_prep.py` (NuGet/PreBuild/VersionInfo).

## Paket (erledigt)

`_other\` mit `%Plugins%\Windows` (MyFilms.dll, Grabber.dll, RestSharp.dll, TaskScheduler.dll, MyFilms.dll.config, Grabber.dll.config)
und `%Language%\MyFilms` (8 XMLs); `tools/build_template.py` (aus MPCleaner-Vorlage), MpeIndex `installable=14`,
`tools/package.py` -> 14 Dateien, 1.030.129 B, SHA-256
`c37bffe66c499d7735ec8d4def32b1727700b389d2b3c9457f93ca32d3f61ffe`.
`mpei_install.py` x64: 28 Dateien geschrieben, danach geladen (`End loading` 447,8 ms).
