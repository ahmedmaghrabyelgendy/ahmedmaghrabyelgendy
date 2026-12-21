#!/usr/bin/env python3
"""Draw Ahmed's GitHub profile README as SVG cards (light + dark).
Identity: deep teal + amber on warm paper / charcoal — calm motion, no shake.
Stats come from assets/stats.json, refreshed nightly by GitHub Actions."""
import json, os

ROOT = os.path.join(os.path.dirname(__file__), "..", "assets")
THEMES = {
    "light": dict(bg="#FAF6EF", card="#FFFFFF", ink="#14201F", muted="#5C6B68",
                  teal="#0E7C7B", amber="#E8A33D", line="#E5DCCB"),
    "dark":  dict(bg="#101614", card="#182019", ink="#F2EDE3", muted="#9DB0AA",
                  teal="#2EC4B6", amber="#F0B45A", line="#2A352E"),
}
SPECS = [("01", "Canva Motion Graphics", "Arabic voiceover, calm movement"),
         ("02", "Video Editing & Reels", "clean cuts, synced captions"),
         ("03", "Scripts & Prompts", "hooks that hold attention"),
         ("04", "Websites & Stores", "Arabic RTL, department pages"),
         ("05", "Vibe Coding", "fast, shippable builds"),
         ("06", "Programming & Systems", "business systems with depth")]

def esc(s): return s.replace("&", "&amp;").replace("<", "&lt;")

def card(theme, w, h, body):
    t = THEMES[theme]
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" '
            f'viewBox="0 0 {w} {h}" font-family="Segoe UI, Arial, sans-serif">'
            f'<rect width="{w}" height="{h}" rx="18" fill="{t["bg"]}"/>'
            f'<rect x="10" y="10" width="{w-20}" height="{h-20}" rx="14" fill="{t["card"]}" '
            f'stroke="{t["line"]}"/>'
            f'<circle cx="{w-46}" cy="46" r="16" fill="none" stroke="{t["amber"]}" stroke-width="3"/>'
            f'<circle cx="{w-46}" cy="46" r="5" fill="{t["teal"]}"/>'
            + body(t) + "</svg>")

def photo_data_uri():
    """Ahmed's LinkedIn photo, embedded as text (assets/profile-photo.b64)
    so the card survives text-only pushes and nightly regeneration."""
    path = os.path.join(ROOT, "profile-photo.b64")
    if not os.path.exists(path):
        return ""
    b64 = "".join(open(path).read().split())
    return f"data:image/jpeg;base64,{b64}"

def hero(t):
    uri = photo_data_uri()
    photo = ""
    if uri:
        photo = (f'<defs><clipPath id="avatarClip">'
                 f'<circle cx="118" cy="115" r="70"/></clipPath></defs>'
                 f'<image href="{uri}" x="48" y="45" width="140" height="140" '
                 f'preserveAspectRatio="xMidYMid slice" clip-path="url(#avatarClip)"/>'
                 f'<circle cx="118" cy="115" r="70" fill="none" '
                 f'stroke="{t["amber"]}" stroke-width="4"/>')
    x = 222 if uri else 48
    return (photo
            + f'<text x="{x}" y="86" font-size="42" font-weight="700" fill="{t["ink"]}">Ahmed Maghraby</text>'
            f'<text x="{x}" y="124" font-size="20" fill="{t["teal"]}">Motion Graphics · Video Editor · Builder</text>'
            f'<text x="{x}" y="162" font-size="16" fill="{t["muted"]}">Calm motion, honest samples, delivery quality. Faiyum, Egypt.</text>'
            f'<rect x="{x}" y="186" width="120" height="6" rx="3" fill="{t["amber"]}"/>')

def specs(t):
    out = [f'<text x="48" y="58" font-size="24" font-weight="700" fill="{t["ink"]}">Specialties, ranked</text>']
    for i, (n, name, note) in enumerate(SPECS):
        y = 104 + i * 52
        out.append(f'<text x="48" y="{y}" font-size="18" font-weight="700" fill="{t["amber"]}">{n}</text>'
                   f'<text x="96" y="{y}" font-size="19" font-weight="600" fill="{t["ink"]}">{esc(name)}</text>'
                   f'<text x="470" y="{y}" font-size="15" fill="{t["muted"]}">{esc(note)}</text>')
    return "".join(out)

def stats_card(data):
    def body(t):
        items = [("Public repos", data.get("public_repos", "—")),
                 ("Followers", data.get("followers", "—")),
                 ("Following", data.get("following", "—")),
                 ("Updated", data.get("updated", "nightly"))]
        out = [f'<text x="48" y="58" font-size="24" font-weight="700" fill="{t["ink"]}">GitHub, real numbers</text>']
        for i, (k, v) in enumerate(items):
            x = 48 + i * 205
            out.append(f'<text x="{x}" y="128" font-size="34" font-weight="700" fill="{t["teal"]}">{esc(str(v))}</text>'
                       f'<text x="{x}" y="158" font-size="14" fill="{t["muted"]}">{k}</text>')
        return "".join(out)
    return body

def main():
    os.makedirs(ROOT, exist_ok=True)
    stats_path = os.path.join(ROOT, "stats.json")
    data = json.load(open(stats_path)) if os.path.exists(stats_path) else {}
    cards = {"hero": (880, 230, hero), "specialties": (880, 430, specs),
             "stats": (880, 200, stats_card(data))}
    for name, (w, h, fn) in cards.items():
        for theme in THEMES:
            with open(os.path.join(ROOT, f"{name}-{theme}.svg"), "w") as f:
                f.write(card(theme, w, h, fn))
    print("cards written:", sorted(os.listdir(ROOT)))

if __name__ == "__main__":
    main()
