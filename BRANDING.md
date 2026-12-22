# Branding: Axolotl Client

The name is set in one place: `NAME = "Axolotl Client"` and
`BYLINE = "by AXOLOCHI"` in `tools/brand.py`. The build runs that script on the
workspace before the Java compile.

## What the script changes

| Where | Before | After |
| --- | --- | --- |
| Main menu logo (`LogoRenderer.java`) | Minecraft logo texture and edition stripe | Large text `Axolotl Client` with `by AXOLOCHI` under it |
| Main menu background (`TitleScreen.java`) | Vanilla panorama and splash text | Dark starry night with a blue glow behind the logo and buttons |
| Menu version line | `Eaglercraft 26.2` | `Axolotl Client 26.2` |
| Page title (`index.html`) | `Eaglercraft 26.2 u1` | `Axolotl Client` |
| Boot / loading text | `Loading Eaglercraft 26.2 runtime…` | `Loading Axolotl Client…` |
| Crash and rotate messages | `Eaglercraft ...` | `Axolotl Client ...` |

The buttons (Singleplayer, Multiplayer, Mods, Options, Quit) are the normal
`TitleScreen` buttons; the patch does not move or remove them. The script stops
the build if a line it expects is missing.

## FancyMenu

FancyMenu, Konkrete and Melody are not included. The FancyMenu jar has 217
`java.awt` references, uses `ImageIO`, LWJGL and thread pools, and its custom
menus are made with its own editor. That does not run in the browser, so a build
with it would risk a black or clickable-only-in-name title screen. The same look
is made by patching the client's own title screen.

## Client icon

The single place for the icon is `icon/axolochi-icon.png`. The workflow copies
it to the page favicon when it exists. The menu does not draw the icon yet; it
draws the name and byline.

## Change the name later

Edit `NAME` and `BYLINE` in `tools/brand.py`. Run the workflow again.
