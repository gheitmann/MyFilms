# My Films for MediaPortal 1.39

My Films (MyFilms) is a movie catalog plugin for MediaPortal: it manages a movie
database (Ant Movie Catalog XML / AMCUpdater), shows details, covers, fanart,
trailers and subtitles, and integrates with Trakt, OnlineVideos and SubCentral.

This repository is an **unofficial MediaPortal 1.39 port** of My Films 6.1.2
(author Guzzi; original source `github.com/GuzziMP/my-films`, last commit
`b14a9aa`, 2017-10-08).

## Version and package

| Item | Value |
|---|---|
| Version | **6.1.2.999** |
| Package | `dist/MyFilms-6.1.2.999-MP139.mpe1` - 14 payload files, 1.030.129 B |
| Plugin | `%Plugins%\Windows\MyFilms.dll` - AnyCPU, 1.843.712 B, .NET 4.7.2 (+ `Grabber.dll` 423.936 B) |
| More | `%Plugins%\Windows\RestSharp.dll`, `TaskScheduler.dll`, `MyFilms.dll.config`, `Grabber.dll.config` |
| Languages | `%Language%\MyFilms\strings_{cs,de,en,es,...}.xml` (8 files) |

## Port changes (short)

- .NET 4.0 -> 4.7.2 for all projects; old NuGet restore / subwcrev prebuild
  removed; missing `VersionInfo.cs` created; NuGet packages restored
  (HtmlAgilityPack 1.4.9, NLog 4.2.3, RestSharp 105.2.3, TMDbLib 0.7.7 from
  nuget.org, MediaInfo 0.7.72 from the MyGet feed `mediaportal`).
- References to the 1.39 assemblies; **NLog**: compiled against the NLog
  1.0.0.505 that MediaPortal 1.39 ships (27 NLog-4 call sites rewritten).
- `COMReference IWshRuntimeLibrary` replaced by late-bound `WScript.Shell`.
- `MediaInfoWrapper` -> `MediaInfo.MediaInfoWrapper` (1.39
  `MediaInfo.Wrapper.dll`, `Duration`), `MediaInfo` alias renamed.
- `Load_Config` public, `loadParams.MovieId` -> `MovieID`,
  `CompatibleVersion("1.39.0.0", "1.5.100.0")`.
- Installer trimmed from `Installer/MyFilms-12.xmp2` (no old default/DefaultWide
  skins, no Thumbs/MTN tools, no AMCUpdater/Base tools): plugin files, language
  files.

## Verification

| Check | Result |
|---|---|
| Build x64 / x86 (MSBuild, Build Tools 18) | **0 errors** (44-46 warnings), `MyFilms.dll` AnyCPU 1.843.712 B |
| Client x64 | `MyFilms.dll file version: 6.1.2.999`, `End loading` 85 ms; `MyFilms.log`: `MyFilms Version: 'V6.1.2.999'`, `MediaPortal Version: 'V1.39.0.0'`, `MyFilms.Init() completed` |
| Client x86 | same, `End loading` 100 ms |
| Package install (x64) | 28 files written; plugin loads from the package (447 ms) |

Notes:
- `data\language\MyFilms\` is required (the package installs it); without it the
  window init fails with "Ein Teil des Pfades ... konnte nicht gefunden werden".
- The optional trailer downloader logs once
  `InitializeQueuedTrailerDownloader() - Error starting trailer download threads:
  NullReferenceException` when OnlineVideos is not fully available; the plugin
  otherwise works.
- Skin files (MyFilms window XMLs) are not part of the package - use the files a
  1.39 skin ships for My Films, or the old skin files in `Installer/Skin.12/`.
- AMCUpdater.exe, MyFilms_Grabber_Interface.exe, MTN tools and the old-skin
  packages from the upstream installer are not included.

Origin and licence: see `NOTICE.md`.
