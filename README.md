# Axolochi's Craft 26.2

A browser client for Eaglercraft 26.2, built as one HTML file and named
**Axolochi's Craft**. The build puts real Fabric 26.2 mods into the game during
the GitHub Actions run, because a browser cannot load a Java jar while the game
is running.

This is a new project. The old 1.21.1 build in
`Axellgamer/neoforge-1.21.1-browser` is separate and is not changed.

## What the build does

1. Downloads the public Eaglercraft 26.2 workspace at a pinned commit.
2. Downloads the public mod pipeline (`eagler-modloader-26.2`) at a pinned commit.
3. Copies the known-good mods: Fabric API, Mod Menu 20.0.3, Placeholder API.
4. Renames the client with `tools/brand.py` (menu wordmark, version line, page title,
   boot text).
5. Checks the mods, applies them to the game, compiles WebAssembly, and packages
   `axolochis-craft-26.2.html`.
6. Publishes the HTML as a GitHub Release.

The first build takes about 40 to 60 minutes. It needs the 16 GB memory of a
GitHub runner for a public repository.

## Build it

Open **Actions**, choose **Build Axolochi's Craft 26.2**, and press
**Run workflow**. Tick `release` for a normal release, or leave it clear for a
test pre-release.

## Branding

See [BRANDING.md](BRANDING.md). The name appears in `tools/brand.py` and in the
workflow file.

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

## Client icon

Put the finished icon at `branding/axolochi-icon.png` (512 x 512 PNG). The build
uses it as the page icon when the file is there. See
[branding/README.md](branding/README.md).

## Private material

Aeronautics assets (the Simulated Team mod) are not in this repository and must
not be added. They are for private use only.
