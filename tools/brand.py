#!/usr/bin/env python3
"""Rebrand the Eaglercraft 26.2 workspace as Axolotl Client and draw its menu.

Run before the Java compile. It changes:
- the main-menu logo: "Axolotl Client" with "by AXOLOCHI" under it,
- the menu version line,
- the title screen background: a dark starry night instead of the vanilla panorama,
- the page title and the boot / loading text.

Safe to run twice. It stops with an error if an expected line is missing.
"""
import os
import re
import sys

NAME = "Axolotl Client"
BYLINE = "by AXOLOCHI"
MARKER = "AXOLOTL_BRAND"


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
      // AXOLOTL_BRAND: the client name and byline replace the Minecraft logo.
      float effectiveAlpha = this.keepLogoThroughFade ? 1.0F : alpha;
      int color = ARGB.white(effectiveAlpha);
      net.minecraft.client.Minecraft mc = net.minecraft.client.Minecraft.getInstance();
      String name = "Axolotl Client";
      String byline = "by AXOLOCHI";
      float scale = Math.min(3.2F, Math.max(1.0F, (width - 40.0F) / Math.max(1, mc.font.width(name))));
      float byScale = Math.max(1.0F, scale * 0.5F);
      graphics.pose().pushMatrix();
      graphics.pose().translate(width / 2.0F, heightOffset + 4.0F);
      graphics.pose().scale(scale, scale);
      graphics.centeredText(mc.font, name, 0, 0, color);
      graphics.pose().popMatrix();
      graphics.pose().pushMatrix();
      graphics.pose().translate(width / 2.0F, heightOffset + 8.0F + mc.font.lineHeight * scale);
      graphics.pose().scale(byScale, byScale);
      graphics.centeredText(mc.font, byline, 0, 0, 0xFF9FD8F5);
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
        '"eagler.menu.brand", "Axolotl Client %s"',
        "menu version line",
    )


BACKGROUND = """
   // AXOLOTL_BRAND: a dark starry night instead of the vanilla panorama.
   private static void axolotlBackground(final GuiGraphicsExtractor graphics, final int w, final int h) {
      graphics.fill(0, 0, w, h, 0xFF050A1E);
      graphics.fill(0, 0, w, Math.max(1, h / 3), 0xFF0B1636);
      int count = 110;
      for (int i = 0; i < count; ++i) {
         int x = (i * 7919 + 137) % Math.max(1, w);
         int y = (i * 104729 + 71) % Math.max(1, h);
         int size = (i % 13 == 0) ? 2 : 1;
         int star = (i % 6 == 0) ? 0xFFBDEBFF : 0xFFE8F4FF;
         graphics.fill(x, y, x + size, y + size, star);
      }
      // Soft glow behind the logo, then a wide one behind the buttons.
      graphics.fill(w / 2 - 140, 18, w / 2 + 140, 86, 0x1A0B84D6);
      graphics.fill(w / 2 - 110, h / 4 + 36, w / 2 + 110, h / 4 + 160, 0x14004E8A);
   }
"""


def patch_title_screen(ws):
    path = os.path.join(
        ws, "game/src/main/java/net/minecraft/client/gui/screens/TitleScreen.java"
    )
    replace_once(
        path,
        "      this.extractPanorama(graphics, a);\n",
        "      axolotlBackground(graphics, this.width, this.height); // AXOLOTL_BRAND\n",
        "title background",
    )
    replace_once(
        path,
        "      if (this.splash != null && !this.minecraft.options.hideSplashTexts().get()) {\n"
        "         this.splash.extractRenderState(graphics, this.width, this.font, widgetFade);\n"
        "      }\n",
        "      // AXOLOTL_BRAND: no vanilla splash text over the custom logo.\n",
        "title splash",
    )
    text = read(path)
    if "private static void axolotlBackground" not in text:
        end = text.rstrip().rfind("}")
        if end < 0:
            sys.exit("brand: could not find the end of TitleScreen.java")
        write(path, text[:end] + BACKGROUND + text[end:])
    if "private static void axolotlBackground" not in read(path):
        sys.exit("brand: title background was not added")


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
    changed = changed.replace("<!-- AXOLOCHI_BRAND -->", "").replace("<!-- AXOLOTL_BRAND -->", "")
    changed = changed.replace("</head>", "<!-- AXOLOTL_BRAND -->\n</head>", 1)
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
    patch_title_screen(ws)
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
