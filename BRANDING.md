# Branding: Axolochi's Craft

The name is set in one place: `NAME = "Axolochi's Craft"` in `tools/brand.py`.
The build runs that script on the workspace before the Java compile.

## What the script changes

| Where | Before | After |
| --- | --- | --- |
| Main menu wordmark (`LogoRenderer.java`) | Minecraft logo texture and edition stripe | Large centered text `Axolochi's Craft`, scaled to the screen width |
| Menu version line (`TitleScreen.java`) | `Eaglercraft 26.2` | `Axolochi's Craft 26.2` |
| Page title (`index.html`) | `Eaglercraft 26.2 u1` | `Axolochi's Craft` |
| Boot / loading text (`index.html`) | `Loading Eaglercraft 26.2 runtime…` | `Loading Axolochi's Craft…` |
| Boot image alt text | `EaglercraftX Wasm-GC` | `Axolochi's Craft` |
| Crash and rotate messages | `Eaglercraft ...` | `Axolochi's Craft ...` |

The script stops the build if a line it expects is missing. That way a workspace
update cannot silently remove the name.

## Not changed

- The "Rewritten by" credit line stays, because the Eaglercraft authors require
  credit.
- The in-game loading screen still draws the Mojang Studios wordmark from the
  game assets. That is a texture, not text, and this step does not replace it.
- The output file name is fixed in `.github/workflows/build.yml`:
  `axolochis-craft-26.2.html`.

## Client icon

The single place for the icon is `icon/axolochi-icon.png`. The build copies it
to the page favicon when it exists. No icon is included yet.

## Change the name later

Edit `NAME` in `tools/brand.py`. Run the workflow again. The release gets the new
name; the file name stays the same.
