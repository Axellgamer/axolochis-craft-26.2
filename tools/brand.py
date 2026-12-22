#!/usr/bin/env python3
"""Name the client "Axolochi's Craft" in the Eaglercraft 26.2 workspace.

Run this before the Java compile. It changes:
- the main-menu wordmark (LogoRenderer draws text instead of the Minecraft logo),
- the menu version line ("Axolochi's Craft 26.2" instead of "Eaglercraft 26.2"),
- the page title and the boot / loading text in the HTML shell.

Safe to run twice. It stops with an error if an expected line is missing, so a
workspace change cannot silently drop the branding.
"""
import os
import re
import sys

NAME = "Axolochi's Craft"
MARKER = "AXOLOCHI_BRAND"


def read(path):
    with open(path, encoding="utf-8") as f:
        return f.read()


def write(path, text):
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)


def replace_once(path, old, new, what):
    text = read(path)
    if new in text:
        return
    count = text.count(old)
    if count != 1:
        sys.exit("brand: %s matched %d times in %s; expected 1" % (what, count, path))
    write(path, text.replace(old, new, 1))


def patch_logo(ws):
    path = os.path.join(
        ws, "game/src/main/java/net/minecraft/client/gui/components/LogoRenderer.java"
    )
    old = """   public void extractRenderState(final GuiGraphicsExtractor graphics, final int width, final float alpha, final int heightOffset) {
      int logoX = width / 2 - 128;
      float effectiveAlpha = this.keepLogoThroughFade ? 1.0F : alpha;
      int color = ARGB.white(effectiveAlpha);
      graphics.blit(
         RenderPipelines.GUI_TEXTURED, this.showEasterEgg ? EASTER_EGG_LOGO : MINECRAFT_LOGO, logoX, heightOffset, 0.0F, 0.0F, 256, 44, 256, 64, color
      );
      int editionX = width / 2 - 64;
      int y = heightOffset + 44 - 7;
      graphics.blit(RenderPipelines.GUI_TEXTURED, MINECRAFT_EDITION, editionX, y, 0.0F, 0.0F, 128, 14, 128, 16, color);
   }"""
    new = """   public void extractRenderState(final GuiGraphicsExtractor graphics, final int width, final float alpha, final int heightOffset) {
      // AXOLOCHI_BRAND: the client name replaces the Minecraft logo wordmark.
      float effectiveAlpha = this.keepLogoThroughFade ? 1.0F : alpha;
      int color = ARGB.white(effectiveAlpha);
      net.minecraft.client.Minecraft mc = net.minecraft.client.Minecraft.getInstance();
      String name = "Axolochi's Craft";
      float scale = Math.min(4.0F, Math.max(1.0F, (width - 32.0F) / Math.max(1, mc.font.width(name))));
      graphics.pose().pushMatrix();
      graphics.pose().translate(width / 2.0F, heightOffset + 6.0F);
      graphics.pose().scale(scale, scale);
      graphics.centeredText(mc.font, name, 0, 0, color);
      graphics.pose().popMatrix();
   }"""
    replace_once(path, old, new, "main-menu logo")


def patch_version_line(ws):
    path = os.path.join(
        ws, "game/src/main/java/net/minecraft/client/gui/screens/TitleScreen.java"
    )
    replace_once(
        path,
        '"eagler.menu.brand", "Eaglercraft %s"',
        '"eagler.menu.brand", "Axolochi\'s Craft %s"',
        "menu version line",
    )


def patch_page(path):
    """Brand one HTML shell. The two shells differ, so only the title is required."""
    text = read(path)
    if MARKER in text:
        return
    changed = re.sub(r"<title>Eaglercraft[^<]*</title>", "<title>%s</title>" % NAME, text, count=1)
    changed = re.sub(
        r"Loading Eaglercraft [^<\u2026]*(\u2026|\.\.\.)?",
        "Loading %s\u2026" % NAME,
        changed,
        count=1,
    )
    changed = changed.replace('alt="EaglercraftX Wasm-GC"', 'alt="%s"' % NAME)
    changed = changed.replace("Eaglercraft could not continue.", "%s could not continue." % NAME)
    changed = changed.replace(
        "Eaglercraft requires landscape mode on phones.",
        "%s requires landscape mode on phones." % NAME,
    )
    changed = changed.replace("<!-- AXOLOCHI_BRAND -->", "")
    changed = changed.replace("</head>", "<!-- AXOLOCHI_BRAND -->\n</head>", 1)
    if "<title>%s</title>" % NAME not in changed:
        sys.exit("brand: %s has no Eaglercraft page title to replace" % path)
    write(path, changed)
    print("[brand] page text patched in %s" % os.path.relpath(path))


def main():
    if len(sys.argv) < 2:
        sys.exit("usage: brand.py WORKSPACE")
    ws = sys.argv[1]
    patch_logo(ws)
    patch_version_line(ws)
    pages = [
        "target_teavm_wasm_gc/src/web/index.html",
        "target_teavm/src/web/index.html",
    ]
    found = 0
    for rel in pages:
        path = os.path.join(ws, rel)
        if os.path.isfile(path):
            patch_page(path)
            found += 1
    if not found:
        sys.exit("brand: no index.html found in the workspace")
    print("[brand] %s branding applied" % NAME)


if __name__ == "__main__":
    main()
