<h1 align="center">OBSIDIAN</h1>

<p align="center">
  <a href="https://creativecommons.org/licenses/by-nc-sa/4.0/"><img src="https://img.shields.io/badge/license-CC%20BY--NC--SA%204.0-lightgrey" alt="License: CC BY-NC-SA 4.0"></a>
  <img src="https://img.shields.io/badge/tested%20on-RetroPie-red" alt="Tested on RetroPie">
  <img src="https://img.shields.io/badge/screen-16%3A9-informational" alt="Screen: 16:9">
  <img src="https://img.shields.io/badge/EmulationStation-RetroPie-success" alt="EmulationStation, RetroPie">
  <a href="https://github.com/lioneil/obsidian-es-theme-retropie/actions/workflows/ci.yml"><img src="https://github.com/lioneil/obsidian-es-theme-retropie/actions/workflows/ci.yml/badge.svg" alt="CI status"></a>
  <a href="https://github.com/lioneil/obsidian-es-theme-retropie/releases"><img src="https://img.shields.io/github/v/release/lioneil/obsidian-es-theme-retropie" alt="Latest release"></a>
</p>

Obsidian is an EmulationStation theme for RetroPie. Every layout is built for 16:9 screens.

> [!TIP]
> Using a 4:3 handheld on Rocknix or Batocera? Try the sister theme [Arc Stones](https://github.com/lioneil/arc-stones-es-theme) instead.

## Table of Contents

- [✨ Features](#-features)
- [🎨 Theme Configuration](#-theme-configuration)
- [📦 Installation](#-installation)
- [🎬 Scraping Game Assets](#-scraping-game-assets)
- [🚀 Launch Images](#-launch-images)
- [📚 Custom Collections](#-custom-collections)
- [💡 Splashscreens](#-splashscreens)
- [🎮 Pause Overlays](#-pause-overlays)
- [🧰 Development](#-development)
- [🙏 Credits](#-credits)
- [📄 License](#-license)

## ✨ Features

The theme supports all four of EmulationStation's gamelist view styles:

- 📋 Basic
- 🖼️ Detailed
- 🎞️ Video
- 🔲 Grid

### System View

Platforms use the colorful logos from the Carbon theme. Each supported custom collection ships with its own artwork, and custom systems such as ROM hacks, OpenBOR, homebrews and bootlegs have their own logos.

<table style="width: 100%">
  <tbody>
    <tr>
      <td> <img src="./assets/screenshots/ui.system.platform.png" alt="System view, platform"> </td>
      <td> <img src="./assets/screenshots/ui.system.collection.png" alt="System view, custom collection"> </td>
    </tr>
    <tr>
      <td> <img src="./assets/screenshots/ui.system.custom-system.png" alt="System view, custom system"> </td>
      <td> <img src="./assets/screenshots/ui.system.bootleg.png" alt="System view, bootleg games"> </td>
    </tr>
  </tbody>
</table>

### Basic View

<table style="width: 100%">
  <tbody>
    <tr>
      <td colspan="2"> <img src="./assets/screenshots/ui.basic.collection.png" alt="Basic view, custom collection"> </td>
    </tr>
    <tr>
      <td> <img src="./assets/screenshots/ui.basic.png" alt="Basic view"> </td>
      <td> <img src="./assets/screenshots/ui.basic.snes.png" alt="Basic view, SNES"> </td>
    </tr>
  </tbody>
</table>

### Detailed / Video View

The Detailed view shows scraped media (cover, screenshot, marquee) alongside the gamelist.

<table style="width: 100%">
  <tbody>
    <tr>
      <td colspan="2"> <img src="./assets/screenshots/ui.detailed.png" alt="Detailed view"> </td>
    </tr>
    <tr>
      <td> <img src="./assets/screenshots/ui.detailed.metalslug.png" alt="Detailed view, Metal Slug"> </td>
      <td> <img src="./assets/screenshots/ui.detailed.sonic.png" alt="Detailed view, Sonic"> </td>
    </tr>
  </tbody>
</table>

> [!NOTE]
> Video View uses the same layout as Detailed View, and plays a video in the background after a delay. It needs videos scraped for your games. On a Raspberry Pi, turn off OMX Player in the menu.

### Grid View

<table style="width: 100%">
  <tbody>
    <tr>
      <td colspan="2"> <img src="./assets/screenshots/ui.grid.scraped.png" alt="Grid view, scraped"> </td>
    </tr>
    <tr>
      <td> <img src="./assets/screenshots/ui.grid.allgames.png" alt="Grid view, all games"> </td>
      <td> <img src="./assets/screenshots/ui.grid.romhacks.png" alt="Grid view, ROM hacks"> </td>
    </tr>
  </tbody>
</table>

### RetroPie Menu

The RetroPie setup menu is themed in every view style.

<table style="width: 100%">
  <tbody>
    <tr>
      <td colspan="3">
        <div style="margin-bottom: 4px; text-align: center"><strong>System View</strong></div>
        <img src="./assets/screenshots/ui.system.retropie.png" alt="RetroPie menu, system view">
      </td>
    </tr>
    <tr>
      <td>
        <div style="margin-bottom: 4px; text-align: center"><strong>Basic View</strong></div>
        <img src="./assets/screenshots/ui.basic.retropie.png" alt="RetroPie menu, basic view">
      </td>
      <td>
        <div style="margin-bottom: 4px; text-align: center"><strong>Detailed / Video View</strong></div>
        <img src="./assets/screenshots/ui.detailed.retropie.png" alt="RetroPie menu, detailed view">
      </td>
      <td>
        <div style="margin-bottom: 4px; text-align: center"><strong>Grid View</strong></div>
        <img src="./assets/screenshots/ui.grid.retropie.png" alt="RetroPie menu, grid view">
      </td>
    </tr>
  </tbody>
</table>

## 🎨 Theme Configuration

RetroPie's EmulationStation has no theme options menu, so the theme reads its options from [settings.xml](./settings.xml). Edit the file in the theme folder, then restart EmulationStation.

| Variable | Values |
| --- | --- |
| `showCustomCollectionLineart` | `true` (default), `false` |
| `gridLayoutType` | `artbook` (default), `bg-image`, `bg-video`, `framed-image`, `framed-video` |
| `viewMetadata` | `true` (default), `false` |
| `systemTurnOnGuides` | `false` (default), `true` |

- `showCustomCollectionLineart` shows the line art behind each custom collection.
- `gridLayoutType` picks the Grid layout. `artbook` adds a sidebar with the selected game's metadata; the `framed-` layouts drop the gradient and add a border.
- `viewMetadata` set to `false` hides the metadata in the Detailed and Video views, leaving the image and marquee.
- `systemTurnOnGuides` draws positioning guides, for debugging or extending the theme.

## 📦 Installation

The theme folder goes in `~/.emulationstation/themes/obsidian` on RetroPie.

**Release zip (recommended)**

1. Download the latest zip from the [releases page](https://github.com/lioneil/obsidian-es-theme-retropie/releases).
2. Extract it to `~/.emulationstation/themes/obsidian`.

**Git**

From `~/.emulationstation/themes`, run:

```bash
git clone --depth=1 https://github.com/lioneil/obsidian-es-theme-retropie.git obsidian
```

**Enable the theme**

Pick it under _UI Settings > Theme Set_, then restart EmulationStation.

The scripts in `.bin/` run on the device, from the theme folder.

## 🎬 Scraping Game Assets

The theme is designed around scraped media (covers, screenshots, marquees). EmulationStation's built-in scraper does not produce the artwork the layouts expect. [Skyscraper](https://github.com/Gemba/skyscraper), available from RetroPie Setup, does.

A minimal `~/.skyscraper/artwork.xml`:

```xml
<?xml version="1.0" encoding="UTF-8"?>
<artwork>
  <output type="cover"/>
  <output type="screenshot"/>
  <output type="texture"/>
  <output type="wheel"/>
  <output type="marquee" resource="wheel"/>
</artwork>
```

## 🚀 Launch Images

Launch images are optional. They replace RetroPie's default runcommand screen (the screen shown while runcommand starts your emulator) with a per-system image.

<table style="width: 100%">
  <tbody>
    <tr>
      <td>
        <div style="margin-bottom: 4px; text-align: center"><strong>Default runcommand screen</strong></div>
        <img src="./assets/screenshots/launching-default.png" alt="Default runcommand screen">
      </td>
      <td>
        <div style="margin-bottom: 4px; text-align: center"><strong>Obsidian launch image (Neo Geo)</strong></div>
        <img src="./assets/launching/neogeo/launching.png" alt="Neo Geo launch image">
      </td>
    </tr>
  </tbody>
</table>

**Installation**

From the theme folder (`~/.emulationstation/themes/obsidian`), make the script executable:

```bash
chmod a+x .bin/install-launch-images.sh
```

Run it:

```bash
.bin/install-launch-images.sh
```

The script copies the files from `assets/launching/` to `/opt/retropie/configs/`. You can also copy them by hand.

Then turn off launch menu art, or the game's scraped box art shows on the runcommand screen instead. In EmulationStation, go to _RetroPie Setup > Configuration / Tools > runcommand_ and set _Launch menu art_ to Disabled. The [RetroPie docs](https://retropie.org.uk/docs/Runcommand/#adding-custom-launching-images) have more on launch images.

**Uninstall**

The uninstall script removes every `/opt/retropie/configs/*/launching.png` file. From the theme folder, make it executable:

```bash
chmod a+x .bin/uninstall-launch-images.sh
```

Run it:

```bash
.bin/uninstall-launch-images.sh
```

## 📚 Custom Collections

The theme ships artwork for game collections and series. In EmulationStation, go to _Menu > Game Collection Settings > Create New Custom Collection from Theme_, pick a collection and start adding games. A script can fill most of them for you.

**Filled by the script**

| Folder | Series |
| --- | --- |
| `artoffighting` | Art of Fighting |
| `asterix` | Asterix |
| `contra` | Contra |
| `darkstalkers` | Darkstalkers |
| `earthwormjim` | Earthworm Jim |
| `fatalfury` | Fatal Fury |
| `finalfight` | Final Fight |
| `jojo` | JoJo's Bizarre Adventure |
| `kof` | The King of Fighters |
| `marvelvscapcom` | Marvel vs. Capcom |
| `megamanx` | Mega Man X |
| `metalslug` | Metal Slug |
| `metroid` | Metroid |
| `pokemon` | Pokemon |
| `powerinstinct` | Power Instinct |
| `romhacks` | ROM Hacks |
| `samuraishodown` | Samurai Shodown |
| `sonic` | Sonic the Hedgehog |
| `streetfighter` | Street Fighter |
| `streetsofrage` | Streets of Rage |
| `supermario` | Super Mario |
| `tmnt` | Teenage Mutant Ninja Turtles |
| `zelda` | The Legend of Zelda |

**Filled by hand** (use _Create New Custom Collection from Theme_)

| Folder | Series |
| --- | --- |
| `beatemup` | Beat 'em Up |
| `bootlegs` | Bootleg Games |

### Automatic Custom Collections

The theme comes with a low-tech script that fills the collections for you.

From the theme folder (`~/.emulationstation/themes/obsidian`), make the script executable:

```bash
chmod a+x .bin/generate-custom-collections.sh
```

Run it:

```bash
.bin/generate-custom-collections.sh
```

Flags:

- `-f` deletes all the supported `custom-<name>.cfg` files first, then regenerates them.
- `-n <name>` scans for one supported collection only.
- `-fn <name>` forces regeneration of a single collection.
- `-l` prints the list of supported collections.

> [!CAUTION]
> `-f` deletes the `.cfg` files of every supported collection in `~/.emulationstation/collections` before regenerating them. Your own `custom-*.cfg` files are left alone.

For example, to force regeneration of one collection:

```bash
.bin/generate-custom-collections.sh -fn streetfighter
```

The script writes `custom-<collection-name>.cfg` files to `~/.emulationstation/collections`. Then in EmulationStation, go to Main Menu (press start) > Game Collection Settings > Custom Game Collections, and check the collections you want.

**How it works**

The script reads your `roms` directory and regex-matches the file names it finds against a preset of known file names for each collection. It is low-tech: the link between a collection and its games is hardcoded in the [script](./.bin/generate-custom-collections.sh), which also lists the file names for each collection. [SUPPORTED_CUSTOM_COLLECTIONS.txt](./SUPPORTED_CUSTOM_COLLECTIONS.txt) lists the collections it fills.

## 💡 Splashscreens

The theme comes with three [RetroPie splashscreens](https://retropie.org.uk/docs/Splashscreen/). Pick one, or let RetroPie show one at random on boot.

> [!NOTE]
> Splashscreens only work on a Raspberry Pi.

<table style="width: 100%">
  <tbody>
    <tr>
      <td> <img src="./assets/splashscreens/splashscreen.png" alt="Splashscreen"> </td>
      <td> <img src="./assets/splashscreens/splashscreen.now-loading.png" alt="Splashscreen, now loading"> </td>
      <td> <img src="./assets/splashscreens/splashscreen-now-loading-with-retropie-logo.png" alt="Splashscreen, now loading with RetroPie logo"> </td>
    </tr>
  </tbody>
</table>

**Installation**

From the theme folder (`~/.emulationstation/themes/obsidian`), make the script executable:

```bash
chmod a+x .bin/install-splashscreens.sh
```

Run it:

```bash
.bin/install-splashscreens.sh
```

The script copies the files from `assets/splashscreens/` to `~/RetroPie/splashscreens`. Then pick a splashscreen in RetroPie Setup, as described in the [docs](https://retropie.org.uk/docs/Splashscreen).

## 🎮 Pause Overlays

RetroArch supports [overlays](https://docs.libretro.com/guides/libretro-overlays/), most commonly used for bezels (border artwork, marquees and the like). Pause overlays combine RetroArch's pause state with toggling an overlay. Here is another repository that does the same thing: [svera/arcade-pause-overlays](https://github.com/svera/arcade-pause-overlays).

The theme offers a simple pause overlay in two colors, plus a Neo Geo one:

<table style="width: 100%">
  <tbody>
    <tr>
      <td colspan="2">
        <img src="./assets/pause/generic/pause-yellow-transparent-overlay.png" alt="Generic pause overlay, yellow">
      </td>
    </tr>
    <tr>
      <td colspan="2"><strong>Other Pause Overlays</strong></td>
    </tr>
    <tr>
      <td>
        <img src="./assets/pause/generic/pause-white-transparent-overlay.png" alt="Generic pause overlay, white">
      </td>
      <td>
        <img src="./assets/pause/neogeo/pause-neogeo-overlay.png" alt="Neo Geo pause overlay">
      </td>
    </tr>
  </tbody>
</table>

Pausing a game run by RetroArch looks like this:

![Pause overlay in game](./assets/screenshots/ui.pause.png)

**Installation**

The available overlays are `generic` and `neogeo`, or `all` for both. The [assets/pause](./assets/pause/) directory holds them all.

> [!WARNING]
> The installer edits your RetroArch config (`/opt/retropie/configs/all/retroarch.cfg` for `generic`, or the system's own `retroarch.cfg` for a system overlay) and backs it up to `retroarch.cfg.bak` first.

From the theme folder (`~/.emulationstation/themes/obsidian`), make the script executable:

```bash
chmod a+x .bin/install-pause-overlay.sh
```

Install an overlay by name, for example `generic`:

```bash
.bin/install-pause-overlay.sh generic
```

The script writes the following to your RetroArch config (the path shown is for the `generic` overlay):

```env
input_overlay_enable = true
input_overlay = "~/.config/retroarch/overlays/pause/generic/obsidian-generic-pause-overlay.cfg"
```

Then a bit of manual setup is left. In `/opt/retropie/configs/all/retroarch.cfg`, set the overlay trigger to the same key as the pause toggle:

```env
input_pause_toggle = "p"  # keyboard "P"
input_overlay_next = "p"  # same as the pause toggle key

input_pause_toggle_btn = "10" # specify your controller pause, 10 might not be the correct value for your controller
input_overlay_next_btn = "10" # specify your controller pause
```

The input settings can also be changed in RetroArch's GUI under Configuration > Input.

Once installed, feel free to go into the `~/.config/retroarch/overlays/pause/` directory and edit the `.cfg` file to your liking.

## 🧰 Development

The theme is plain XML and image files. CI checks that every XML file is well-formed and that every file the XML references exists.

> [!TIP]
> [MAINTENANCE.md](./MAINTENANCE.md) has how to test a change on a device, how to run the checks locally and how to cut a release.

## 🙏 Credits

Obsidian is based on [art-book](https://github.com/anthonycaccese/es-theme-art-book) by anthonycaccese, Carbon v2.5 by Tomaz, Carbon v2.4 by Rookervik (Eric Hettervik), and Simple by Nils Bonenberger. [CARBON_CHANGELOG.txt](./CARBON_CHANGELOG.txt) has the Carbon history.

**Artwork**

- System logos are from the [Carbon theme](https://github.com/RetroPie/es-theme-carbon-2021).
- Additional system, platform and console logos are from [Dan Patrick](https://archive.org/details/console-logos-professionally-redrawn-plus-official-versions).
- The [Bootleg Games](./bootlegs/marquee.png) logo was created by the author.
- The "ROM" text in the [ROMHacks](./romhacks/marquee.png) logo was generated with [Text Studio](https://www.textstudio.com/).
- The "Hacks" text in the [ROMHacks](./romhacks/marquee.png) logo uses Lazer '84, a free font inspired by the 80s, designed by [Juan Hodgson](https://www.behance.net/gallery/31261857/LAZER-84-Free-Font).

**Fonts**

- Cabin by Pablo Impallari (SIL Open Font License 1.1, from Google Fonts).
- Changa One by Eduardo Tunni (SIL Open Font License 1.1, from Google Fonts).

**Trademarks**

Game, console and company names, logos and artwork belong to their respective owners. They are used here for identification and are outside the theme's license.

## 📄 License

The theme's own XML, layouts and original art are licensed under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). See [LICENSE](./LICENSE). Bundled fonts keep their SIL Open Font License 1.1.
