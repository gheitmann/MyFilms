# My Films for MediaPortal 1.39

## Original project

- Original repository: https://github.com/GuzziMP/my-films
- Original author(s): Guzzi
- Licence: See LICENSE in the original repository (unchanged).
- This repository is an unofficial MediaPortal 1.39 port maintained by the
  Mediaportal-Plugin-Team. All credit for the original work remains with its authors.

My Films (MyFilms) is a movie catalog plugin for MediaPortal: it manages a movie
database (Ant Movie Catalog XML / AMCUpdater), shows details, covers, fanart,
trailers and subtitles, and integrates with Trakt, OnlineVideos and SubCentral.

This repository is an **unofficial MediaPortal 1.39 port** of My Films 6.1.2
(author Guzzi; original source `github.com/GuzziMP/my-films`, last commit
`b14a9aa`, 2017-10-08).

## Version and package

| Item | Value |
|---|---|
| Version | **6.1.5.3** |
| Package | `dist/MyFilms-6.1.5.3-MP139.mpe1` - 15 payload files, 1,045,918 B |
| Plugin | `%Plugins%\Windows\MyFilms.dll` - AnyCPU, 1.845.760 B, .NET 4.7.2 (+ `Grabber.dll` 423.936 B) |
| More | `%Plugins%\Windows\RestSharp.dll`, `TaskScheduler.dll`, `GoogleTranslateAPI.dll` (0.3.0.100), `MyFilms.dll.config`, `Grabber.dll.config` |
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
- 6.1.3.0: `Grabber.dll` references strong-named `GoogleTranslateAPI 0.3.0.100`,
  which the 6.1.2.999 package did not contain; the DLL from `Externals` is now
  installed to `%Plugins%\Windows`. `Grabber.dll` still references
  `HtmlAgilityPack 1.4.9.0`; MediaPortal 1.39 ships 1.12.4.0 and its
  `MediaPortal.exe.config` redirects 0.0.0.0-1.11.999.0 to 1.12.4.0.
- 6.1.4.0: `GetUserOnlineStatus` reads the Trakt account state via reflection,
  so MyFilms initializes with the Trakt 6.x plugin (its `ConnectionState` enum
  lives in `TraktAPI.Enums` instead of the old `TraktPlugin.TraktAPI.Enums`).

- 6.1.5.1: package no longer ships `%Skin%` files. The per-skin MyFilms layouts and media (MyFilms.xml, MyFilmsActors.xml, MyFilmsActorsInfo.xml, MyFilmsDetail.xml, MyFilmsDialogRating.xml, MyFilmsThumbs.xml, Media/MyFilms/*) are owned by the 1.39 skin packages (Titan and DefaultWideHD in the MediaPortal-1 `titan-overhaul` branch); the generated `Skins/` tree and `tools/generate_skins.py` were removed. The package ships the 15 plugin files (7 under `%Plugins%\Windows`, 8 language files under `%Language%\MyFilms`).

- 6.1.5.2: `TraktSettings.UserLogins` (Trakt 5.x API) wrapped in a
  `MissingMethodException` guard - not sufficient, because the CLR resolves the
  missing member while compiling the method, so the exception is raised before
  the guard can run. Superseded by 6.1.5.3.

- 6.1.5.3: `Helper.GetTraktUserList()` and `Helper.ChangeTraktUser()` read
  `TraktSettings.UserLogins` (and the login list) late-bound via reflection and
  return an empty list / false when the member does not exist. With the
  MediaPortal 1.39 TraktPlugin 6.0.x `Load_Config()`/`OnPageLoad()` no longer
  abort with a `MissingMethodException`, so the movie list is built and the
  MyFilms facade is filled again.

## Verification

| Check | Result |
|---|---|
| Build (MSBuild, Build Tools 18, Release AnyCPU) | **0 errors** (MyFilms project, Release AnyCPU), `MyFilms.dll` 1,845,248 B 6.1.4.0, `Grabber.dll` 423,936 B 6.1.3.0 |
| Client x64 (clean 1.39) | PluginManager loads `GoogleTranslateAPI.dll` 0.3.0.100, `Grabber.dll` 6.1.3.0, `MyFilms.dll` 6.1.4.0; `MyFilms.log`: `MyFilms.Init() completed`, 1 fixture movie loaded, no MyFilms/Trakt initialization error 0 log errors |
| Client x86 (clean 1.39) | same; only baseline FilterChecker/SQLiteClient log lines |
| Package install probe | 15 files written (7 plugin files + 8 language files), uninstall clean |

Notes:
- `data\language\MyFilms\` is required (the package installs it); without it the
  window init fails with "Ein Teil des Pfades ... konnte nicht gefunden werden".
- The optional trailer downloader logs once
  `InitializeQueuedTrailerDownloader() - Error starting trailer download threads:
  NullReferenceException` when no MyFilms configuration is loaded (`conf == null`)
  or OnlineVideos is not fully available; the plugin otherwise works.
- Without a MyFilms configuration/catalog the plugin opens a modal OK dialog right
  after `MyFilms.Init()` and MediaPortal never shows the main window. Configure
  MyFilms first (or provide `data\MyFilms.xml` + a catalog) before opening it.
- Skin files (MyFilms window XMLs) are not part of the package - use the files a
  1.39 skin ships for My Films, or the old skin files in `Installer/Skin.12/`.
- AMCUpdater.exe, MyFilms_Grabber_Interface.exe, MTN tools and the old-skin
  packages from the upstream installer are not included.

Origin and licence: see `NOTICE.md`.

<!-- final-verification-screenshots -->
## Screenshots

Curated fullscreen screenshots from the MediaPortal 1.39 end-to-end verification (MyFilms, x64, 1920x1080, neutral demo data):

| Skin | View | Screenshot |
| --- | --- | --- |
| Apollo | Main window | ![MyFilms - Apollo - Main window](docs/screenshots/x64-Apollo-main-01.png) |
| Ares | Main window | ![MyFilms - Ares - Main window](docs/screenshots/x64-Ares-main-01.png) |
