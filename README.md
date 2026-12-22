# Axolotl Client 26.2

A browser client for Eaglercraft 26.2, built as one HTML file. The build puts
real Fabric 26.2 mods into the game during the GitHub Actions run, because a
browser cannot load a Java jar while the game is running.

The main menu is custom: a dark starry background, the name **Axolotl Client**
with **by AXOLOCHI** under it, and the normal buttons. It does not use the
vanilla panorama or the Minecraft logo.

**Launcher:** https://axellgamer.github.io/axolochis-craft-26.2/launcher.html
(see [docs/launcher.html](docs/launcher.html)).

This is a new project. The old 1.21.1 build in
`Axellgamer/neoforge-1.21.1-browser` is separate and is not changed.

## What the build does

1. Downloads the public Eaglercraft 26.2 workspace at a pinned commit.
2. Downloads the public mod pipeline (`eagler-modloader-26.2`) at a pinned commit.
3. Copies the known-good mods: Fabric API, Mod Menu 20.0.3, Placeholder API.
4. Runs `tools/brand.py`: the name, the byline, the starry title screen, the
   page title and the boot text.
5. Checks the mods, applies them to the game, compiles WebAssembly, and packages
   `axolochis-craft-26.2.html`.
6. Publishes the HTML as a GitHub Release.

The first build takes about 40 to 60 minutes. It needs the 16 GB memory of a
GitHub runner for a public repository.

## Build it

Open **Actions**, choose **Build Axolochi's Craft 26.2**, and press
**Run workflow**. GitHub asks you to sign in. Tick `release` for a normal
release, or leave it clear for a test pre-release.

The launcher page reads the last run and the latest release from the public
GitHub API. Its mod switches are saved in the browser only; they do not change
the build yet.

## FancyMenu

FancyMenu 3.11.2-26.2-fabric, Konkrete and Melody are not in the build. The
jars use desktop-only Java (217 `java.awt` references, `ImageIO`, LWJGL and
thread pools) and its layout preset needs the FancyMenu editor. The browser
build cannot be trusted to render it, so the menu is patched in the client's own
title-screen code instead. See [BRANDING.md](BRANDING.md).

## Client icon

Put the icon at `icon/axolochi-icon.png` (512 x 512 PNG). The build uses it as
the page icon when the file is there. No icon file is in the repo yet; the
attached picture did not reach the build machine. See
[icon/README.md](icon/README.md).

## Credits and licenses

This project does not include Minecraft code or assets. Each build downloads
what it needs.

- **Eaglercraft 26.2 Workspace** by kingjoeishere: the public 26.2 source
  workspace used by the build.
- **eagler-modloader-26.2** by omigabeta (Apache-2.0): the build-time Fabric mod
  pipeline. This repository pins it and does not copy its files.
- **Fabric** (loader and API) by FabricMC (Apache-2.0).
- **Mod Menu** by TerraformersMC (MIT).
- **Placeholder API** by Patbox (LGPL-3.0).
- **Eaglercraft 26.2 Client** by melonman106 and **eagler26source** by
  melonman106: reference for branding and the pre-game launcher.
- **Chromium Client** by maz_35, which first showed that Fabric mods can be
  compiled into Eaglercraft 26.2.

This repository's own files use the Apache-2.0 license in [LICENSE](LICENSE).

Not an official Minecraft product. Not approved by or associated with Mojang or
Microsoft.

## Private material

Aeronautics assets (the Simulated Team mod) are not in this repository and must
not be added. They are for private use only.
