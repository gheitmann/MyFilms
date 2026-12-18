# NOTICE

My Films for MediaPortal 1.39 is an unofficial community port of My Films 6.1.2
(MyFilms) by Guzzi.

## Original project

- Name: My Films (MyFilms plugin for MediaPortal, with AMCUpdater, Grabber, MyFilmsLauncher)
- Source: https://github.com/GuzziMP/my-films (depth-1 clone used here; last commit
  b14a9aa "fix new catalog format", 2017-10-08; exported from code.google.com/p/my-films)
- Author: Guzzi
- Licence: see `LICENSE` in the original repository (unchanged).

## Changes made for this port

1. Build infrastructure (all csproj): NuGet restore from 2017 (`NuGet.targets`)
   disabled (`RestorePackages=false`, import removed), `subwcrev` PreBuildEvent
   replaced, target framework raised from .NET 4.0 to .NET 4.7.2, missing
   `Properties\VersionInfo.cs` files created (AssemblyVersion 6.1.3.0).
   NuGet packages restored into `packages\` (HtmlAgilityPack 1.4.9, NLog 4.2.3,
   RestSharp 105.2.3, TMDbLib 0.7.7 from nuget.org; MediaInfo 0.7.72 from the
   MyGet feed `mediaportal`).
2. References to the MediaPortal 1.39 assemblies (Core, Utils, Databases,
   Common.Utils, Dialogs, DirectShowLib, RemotePlugins, NLog 1.0.0.505,
   MediaInfo.Wrapper). NLog 4.2.3 is not compatible with the NLog 1.x that
   MediaPortal ships, so MyFilms and Grabber compile against the 1.39
   `NLog.dll`; the 27 `Logger.X(exception, ...)` NLog-4 calls were rewritten to
   the NLog 1.x call shape.
3. `COMReference IWshRuntimeLibrary` (needs AxImp.exe/Windows SDK) removed;
   `CreateShortcut()` in `MyFilmsSetup.cs` now uses late-bound `WScript.Shell`
   (`Type.GetTypeFromProgID` + `InvokeMember`).
4. `MediaInfoWrapper` -> 1.39 `MediaInfo.MediaInfoWrapper` (property
   `VideoDuration` -> `Duration`), the `MediaInfo` alias in `MyFilmsDetail.cs`
   renamed to `GrabberMediaInfo`.
5. `Load_Config` made `public static` (called from `Configuration.cs`),
   `loadParams.MovieId` -> `MovieID`.
6. `CompatibleVersion("1.39.0.0", "1.5.100.0")`.
7. New installer package (trimmed from `Installer/MyFilms-12.xmp2`):
   `tools/build_template.py`, `MpeIndex`, `tools/package.py`. Ships the plugin
   (`MyFilms.dll`, `Grabber.dll`, `RestSharp.dll`, `TaskScheduler.dll` + config
   files) to `%Plugins%\Windows` and the 8 language files to
   `%Language%\MyFilms`. 6.1.3.0 also installs `GoogleTranslateAPI.dll`
   (0.3.0.100, from `Externals`) to `%Plugins%\Windows`.

MediaPortal is a trademark of its respective owners. This port is not affiliated
with or endorsed by the MediaPortal team.
