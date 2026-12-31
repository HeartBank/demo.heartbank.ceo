#!/usr/bin/env python3
"""The icon set and the web app manifest (/build Defaults 7 and 38). Writes favicon.svg · favicon-96x96.png · apple-touch-icon.png · icon-192.png ·
icon-512.png · site.webmanifest. ⛔ No drawing here: every picture is the brand layer's, copied and stamped by MA's shared tools (register M-0074).

    python3 build-icons.py
"""
import io, json, os, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))

SITE = {
 "accent": "#15803d",
 "bg": "#fcfbfe",
 "url": "https://demo.heartbank.ceo/",
 "name": "HeartBank® Shops: design",
 "short": "demo.heartbank.ceo",
 "desc": "A storefront platform, drawn screen by screen. Nothing in it charges anyone."
}

BG = SITE["bg"]
ACCENT = SITE["accent"]
manifest = {
    "name": SITE["name"], "short_name": SITE["short"], "description": SITE["desc"],
    "start_url": "./", "scope": "./", "display": "standalone",
    "background_color": BG, "theme_color": ACCENT,
    "icons": [{"src": "icon-192.png", "sizes": "192x192", "type": "image/png", "purpose": "any"},
              {"src": "icon-512.png", "sizes": "512x512", "type": "image/png", "purpose": "any"},
              {"src": "icon-512.png", "sizes": "512x512", "type": "image/png", "purpose": "maskable"}],
}
io.open(os.path.join(HERE, "site.webmanifest"), "w", encoding="utf-8").write(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n")
print("site.webmanifest written")

# The pictures (founder 2026-12-26, /build Default 38), by MA's shared tools, which stamp what they write: the home-screen icon is HeartBank®'s heart in
# this domain's color, from brand.333.eco/logos/social; the browser tab icon is the emblem on no ground, light or dark, from brand.333.eco/logos.
_LIB = os.path.join(HERE, "..", "..", "..", ".claude", "lib", "logos")
_ENV = {**os.environ, "HOST": "https://demo.heartbank.ceo/"}
subprocess.run([sys.executable, os.path.join(_LIB, "app-icon.py"), "heartbank-green", HERE], check=True, env=_ENV)
subprocess.run([sys.executable, os.path.join(_LIB, "icons.py"), "heartbank-green", HERE, "favicon.svg=svg", "favicon-96x96.png=96", "favicon.ico=ico"], check=True, env=_ENV)
