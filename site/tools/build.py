#!/usr/bin/env python3
"""Builds every page of the Cureocity Fitness Hub site into ../ (site root).

Run:  python3 tools/build.py
Pages share one header, footer, stylesheet (assets/css/site.css) and script (assets/js/site.js).
Copy comes from the approved plan (Fitness Hub Website Plan.md) and wireframe v3.
"""
from pathlib import Path
from urllib.parse import quote
import html, json
from nearby import nearby_map   # the near-you map on Home (tools/nearby.py)

ROOT = Path(__file__).resolve().parent.parent
PHONE = "+91 89218 46821"
WA_NUM = "918921846821"
ADDRESS = "Door 56, RCC Building, G-355, Panampilly Nagar, Kochi 682036"
HOURS = "Monday to Saturday, 6 am – 9 pm"
ORB_SITE = "https://orb-website-xi.vercel.app"
MAPS = "https://www.google.com/maps/search/?api=1&query=" + quote("Cureocity, RCC Building, Panampilly Nagar, Kochi")
DIRS = "https://www.google.com/maps/dir/?api=1&destination=" + quote("Cureocity, RCC Building, Panampilly Nagar, Kochi")
MAP_EMBED = "https://www.google.com/maps?q=" + quote("RCC Building, Panampilly Nagar, Kochi") + "&output=embed"
WA_DEFAULT = "Hi, I'd like to book a trial session at Cureocity Fitness Hub."
GOOGLE = "https://share.google/sasVofdVzcooWa12t"  # the hub's Google profile (reviews)
IG_FIT = "https://www.instagram.com/cureocityfitness/"
IG_MAIN = "https://www.instagram.com/cureocity.in/"
# YouTube and LinkedIn: to confirm with Cureocity (no address in the project yet); until then their pills show dashed, with no link
YT_URL = ""
LI_URL = ""
SOCIAL = [("Instagram", IG_FIT, "ig"), ("YouTube", YT_URL, "yt"), ("LinkedIn", LI_URL, "li")]
RATING, REVIEWS = "4.8", "25"  # Google rating as shown on the profile, 6 Dec 2026

e = html.escape

# ---------------------------------------------------------------- icons
P = {
    "arrow": '<path d="M5 12h14M13 6l6 6-6 6"/>',
    "out": '<path d="M7 17 17 7M8 7h9v9"/>',
    "check": '<path d="m5 12.5 4.5 4.5L19 7.5"/>',
    "menu": '<path d="M4 8h16M4 16h16"/>',
    "x": '<path d="M6 6l12 12M18 6 6 18"/>',
    "down": '<path d="m6 9 6 6 6-6"/>',
    "pin": '<path d="M12 21s-7-6.2-7-11.5A7 7 0 0 1 19 9.5C19 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/>',
    "clock": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
    "phone": '<path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2"/>',
    "scan": '<path d="M4 8V5a1 1 0 0 1 1-1h3M16 4h3a1 1 0 0 1 1 1v3M20 16v3a1 1 0 0 1-1 1h-3M8 20H5a1 1 0 0 1-1-1v-3M7 12h10"/>',
    "team": '<circle cx="9" cy="8" r="3"/><path d="M3 20a6 6 0 0 1 12 0"/><circle cx="17" cy="9" r="2.5"/><path d="M15.5 14.2A5 5 0 0 1 21 19"/>',
    "chat": '<path d="M4 12a8 8 0 1 1 3.2 6.4L4 19.5l1-3.4A7.9 7.9 0 0 1 4 12z"/><path d="M9 11h6M9 14h4"/>',
    "drag": '<path d="M9 7 4 12l5 5M15 7l5 5-5 5"/>',
    "target": '<circle cx="12" cy="12" r="6.5"/><path d="M12 2.5v5M12 16.5v5M2.5 12h5M16.5 12h5"/>',
    "user": '<circle cx="12" cy="8" r="4"/><path d="M4 21a8 8 0 0 1 16 0"/>',
    "cal": '<rect x="4" y="5" width="16" height="15" rx="2"/><path d="M4 10h16M9 3v4M15 3v4"/>',
    "log": '<path d="M10 6h10M10 12h10M10 18h10"/><path d="m3.5 6 1.3 1.3L7.2 5M3.5 12l1.3 1.3L7.2 11M3.5 18l1.3 1.3L7.2 17"/>',
    "cam": '<path d="M4 8h3l2-3h6l2 3h3v11H4z"/><circle cx="12" cy="13" r="3.5"/>',
    "bell": '<path d="M6 16v-5a6 6 0 0 1 12 0v5l1.5 2h-15z"/><path d="M10 20a2 2 0 0 0 4 0"/>',
    "device": '<rect x="7" y="3" width="10" height="18" rx="2.5"/><path d="M11 18h2"/>',
    "info": '<circle cx="12" cy="12" r="9"/><path d="M12 11v5M12 8h.01"/>',
    "trend": '<path d="M4 17l5-5 4 3 7-8"/><path d="M15 7h5v5"/>',
    "insta": '<rect x="3.5" y="3.5" width="17" height="17" rx="5"/><circle cx="12" cy="12" r="4"/><path d="M17.3 6.7h.01"/>',
    "ticket": '<path d="M6.5 3h11v11.2a2.3 2.3 0 0 0 0 4.6V21h-11v-2.2a2.3 2.3 0 0 0 0-4.6z"/><path d="M10 16.5h1M13 16.5h1"/>',
    "dumbbell": '<path d="M6.5 6.5v11M17.5 6.5v11M3.5 9.5v5M20.5 9.5v5M6.5 12h11"/>',
    "gauge": '<path d="M4 16.5a8 8 0 1 1 16 0"/><path d="m12 16.5 3.6-4.6M7 16.5h.01M17 16.5h.01"/>',
    "watch": '<rect x="6.5" y="7" width="11" height="10" rx="3"/><path d="M9 7l.6-3.5h4.8L15 7M9 17l.6 3.5h4.8L15 17M12 10v2.2l1.4 1"/>',
    "flask": '<path d="M9.5 3h5M10.5 3v6.2L5.2 18.6A1.6 1.6 0 0 0 6.6 21h10.8a1.6 1.6 0 0 0 1.4-2.4L13.5 9.2V3"/><path d="M7.6 15h8.8"/>',
    "doc": '<path d="M7 3h7l5 5v13H7z"/><path d="M14 3v5h5M10 13h6M10 17h4"/>',
    "bowl": '<path d="M3.5 11.5h17a8.5 8.5 0 0 1-17 0z"/><path d="M9.5 8c0-1.6 1.2-1.6 1.2-3.5M13.5 8c0-1.6 1.2-1.6 1.2-3.5"/>',
    "drop": '<path d="M12 3.2s6 6.4 6 10.8a6 6 0 0 1-12 0c0-4.4 6-10.8 6-10.8z"/>',
    "moon": '<path d="M19.5 14.6A8 8 0 0 1 9.4 4.5a8 8 0 1 0 10.1 10.1z"/>',
    "spark": '<path d="M12 3v4M12 17v4M3 12h4M17 12h4M6 6l2.5 2.5M15.5 15.5 18 18M6 18l2.5-2.5M15.5 8.5 18 6"/>',
    "steth": '<path d="M6 3v5a4 4 0 0 0 8 0V3"/><path d="M10 12v3a4.5 4.5 0 0 0 9 0v-1"/><circle cx="19" cy="12" r="2"/>',
    "mind": '<path d="M15.5 21v-3.2h2.3a1.7 1.7 0 0 0 1.7-1.7v-2.6l1.5-.6-1.6-3.4A7.5 7.5 0 1 0 7 15.6V21"/><path d="M9.2 10.6c.9-1 1.9-1 2.8 0s1.9 1 2.8 0"/>',
}
WA_PATH = '<path d="M17.47 14.38c-.3-.15-1.76-.87-2.03-.97-.27-.1-.47-.15-.67.15-.2.3-.77.97-.94 1.16-.17.2-.35.22-.64.08-.3-.15-1.26-.46-2.39-1.48-.88-.79-1.48-1.76-1.65-2.06-.17-.3-.02-.46.13-.6.13-.14.3-.35.45-.52.15-.18.2-.3.3-.5.1-.2.05-.37-.03-.52-.07-.15-.67-1.61-.92-2.2-.24-.58-.49-.5-.67-.51h-.57c-.2 0-.52.07-.79.37-.27.3-1.04 1.02-1.04 2.48 0 1.46 1.07 2.88 1.21 3.07.15.2 2.1 3.2 5.08 4.49.71.3 1.26.49 1.7.63.71.22 1.36.2 1.87.12.57-.09 1.76-.72 2-1.41.25-.7.25-1.29.18-1.41-.08-.13-.27-.2-.57-.35M12.05 21.79h-.01a9.87 9.87 0 0 1-5.03-1.38l-.36-.21-3.74.98 1-3.65-.24-.37a9.86 9.86 0 0 1-1.51-5.26c0-5.45 4.44-9.88 9.89-9.88 2.64 0 5.12 1.03 6.99 2.9a9.82 9.82 0 0 1 2.89 6.99c0 5.45-4.44 9.88-9.88 9.88m8.41-18.3A11.82 11.82 0 0 0 12.05 0C5.5 0 .16 5.34.16 11.89c0 2.1.55 4.14 1.59 5.95L.06 24l6.3-1.65a11.88 11.88 0 0 0 5.69 1.45h.01c6.55 0 11.89-5.34 11.89-11.89a11.82 11.82 0 0 0-3.48-8.41Z"/>'
PLAY_PATH = '<path d="M8 5v14l11-7z"/>'
FILL = {"play": PLAY_PATH, "pause": '<path d="M7 5h3.5v14H7zM13.5 5H17v14h-3.5z"/>',
        "star": '<path d="m12 2.8 2.8 5.8 6.3.9-4.6 4.4 1.1 6.3L12 17.2l-5.6 3 1.1-6.3-4.6-4.4 6.3-.9z"/>',
        # the three networks' marks, drawn simply
        "ig": '<path fill-rule="evenodd" d="M7.5 2h9A5.5 5.5 0 0 1 22 7.5v9a5.5 5.5 0 0 1-5.5 5.5h-9A5.5 5.5 0 0 1 2 16.5v-9A5.5 5.5 0 0 1 7.5 2zm0 2A3.5 3.5 0 0 0 4 7.5v9A3.5 3.5 0 0 0 7.5 20h9a3.5 3.5 0 0 0 3.5-3.5v-9A3.5 3.5 0 0 0 16.5 4zM12 7a5 5 0 1 1 0 10 5 5 0 0 1 0-10zm0 2a3 3 0 1 0 0 6 3 3 0 0 0 0-6zm5.25-3.25a1.25 1.25 0 1 1 0 2.5 1.25 1.25 0 0 1 0-2.5z"/>',
        "yt": '<path fill-rule="evenodd" d="M21.58 7.19a2.51 2.51 0 0 0-1.77-1.77C18.25 5 12 5 12 5s-6.25 0-7.81.42a2.51 2.51 0 0 0-1.77 1.77C2 8.75 2 12 2 12s0 3.25.42 4.81a2.51 2.51 0 0 0 1.77 1.77C5.75 19 12 19 12 19s6.25 0 7.81-.42a2.51 2.51 0 0 0 1.77-1.77C22 15.25 22 12 22 12s0-3.25-.42-4.81zM10 15V9l5.2 3z"/>',
        "li": '<path d="M6.94 5a1.94 1.94 0 1 1-3.88 0 1.94 1.94 0 0 1 3.88 0zM3.3 8.6h3.4V21H3.3zM9.2 8.6h3.26v1.7h.05c.45-.86 1.56-1.77 3.22-1.77 3.44 0 4.07 2.27 4.07 5.21V21h-3.4v-6.4c0-1.53-.03-3.49-2.12-3.49-2.13 0-2.46 1.66-2.46 3.38V21H9.2z"/>'}


def I(name, cls=""):
    if name == "wa":
        return f'<svg class="ic fill {cls}" viewBox="0 0 24 24" aria-hidden="true">{WA_PATH}</svg>'
    if name in FILL:
        return f'<svg class="ic fill {cls}" viewBox="0 0 24 24" aria-hidden="true">{FILL[name]}</svg>'
    extra = " ic-arrow" if name in ("arrow", "out") else ""
    return f'<svg class="ic{extra} {cls}" viewBox="0 0 24 24" aria-hidden="true">{P[name]}</svg>'


# ---------------------------------------------------------------- helpers
def wa(msg=WA_DEFAULT):
    return f"https://wa.me/{WA_NUM}?text={quote(msg)}"


def btn(label, kind="ink", href=None, open=None, icon="arrow", wa_msg=None, ext=False, cls="", toast=None):
    k = f"btn btn-{kind} {cls}".strip()
    if wa_msg is not None:
        return f'<a class="{k} btn-wa" href="{e(wa(wa_msg))}" target="_blank" rel="noopener">{I("wa")}{e(label)}</a>'
    ic = I(icon) if icon else ""
    if open:
        return f'<button type="button" class="{k}" data-open="{open}">{e(label)}{ic}</button>'
    if toast:
        return f'<button type="button" class="{k}" data-toast="{e(toast)}">{e(label)}{ic}</button>'
    tgt = ' target="_blank" rel="noopener"' if ext else ""
    return f'<a class="{k}" href="{href}"{tgt}>{e(label)}{ic}</a>'


def link(label, href, quiet=False, ext=False, icon="arrow"):
    tgt = ' target="_blank" rel="noopener"' if ext else ""
    return f'<a class="link{" link-quiet" if quiet else ""}" href="{href}"{tgt}>{e(label)}{I(icon)}</a>'


def walink(label, msg=WA_DEFAULT):
    return f'<a href="{e(wa(msg))}" target="_blank" rel="noopener">{e(label)}</a>'


def tbc(t="details"):
    return f'<span class="tbc-note">To confirm: {e(t)}</span>'


def img(src, alt, cls="", pos=None, lazy=True, eager=False):
    st = f' style="object-position:{pos}"' if pos else ""
    ld = ' fetchpriority="high"' if eager else (' loading="lazy" decoding="async"' if lazy else "")
    return f'<img class="{cls}" src="/assets/img/{src}.webp" alt="{e(alt)}"{st}{ld}>'


def plate(src, alt, cls="", pos=None, ph=False, inner="", eager=False):
    chip = '<span class="ph-chip">Placeholder photo</span>' if ph else ""
    return f'<div class="plate {cls}">{img(src, alt, pos=pos, lazy=not eager, eager=eager)}{inner}{chip}</div>'


# name: (poster, vertical poster, vertical, 720p, 1080p). "film" is Cureocity's own 46 s hub film (7 Dec); "hero" the earlier reel.
FILMS = {"hero": ("hero-poster", "hero-v-poster", "hero-v", "hero-720", "hero-1080"),
         "film": ("film-poster", "film-v-poster", "film-v", "film-720", "film-1080")}


def film(cls="", eager=False, name="hero"):
    """A muted hub film loop. site.js picks the vertical, 720p or 1080p file."""
    po, pv, v, sm, lg = FILMS[name]
    ld = 'fetchpriority="high"' if eager else 'loading="lazy"'
    return f'''<div class="film {cls}" data-film><picture class="film-poster"><source media="(max-aspect-ratio: 4/5)" srcset="/assets/img/{pv}.webp">
      <img src="/assets/img/{po}.webp" alt="" {ld}></picture>
      <video muted loop playsinline preload="none" aria-hidden="true" data-v="/assets/video/{v}.mp4" data-s="/assets/video/{sm}.mp4" data-l="/assets/video/{lg}.mp4"></video></div>'''


def loop_bg(src="close-720", poster="close-poster"):
    """A short muted loop that only plays while it is on screen."""
    return f'<div class="bg" data-loop><img src="/assets/img/{poster}.webp" alt="" loading="lazy"><video muted loop playsinline preload="none" aria-hidden="true" data-src="/assets/video/{src}.mp4"></video></div>'


def gbadge(cls=""):
    return (f'<a class="gbadge {cls}" href="{GOOGLE}" target="_blank" rel="noopener"><span class="stars" aria-hidden="true">{I("star") * 5}</span>'
            f'<b>{RATING}</b><span>on Google · {REVIEWS} reviews</span>{I("out")}</a>')


def social(name, url, ic):
    if url:
        return f'<a class="soc" href="{url}" target="_blank" rel="noopener">{I(ic)}<span>{name}</span></a>'
    return f'<span class="soc tbc" title="Link to confirm">{I(ic)}<span>{name}</span></span>'


def chips(items, dashed=False):
    return '<ul class="chips">' + "".join(f'<li class="{"tbc" if dashed else ""}">{x}</li>' for x in items) + "</ul>"


def checks(items):
    return '<ul class="checks">' + "".join(f'<li>{I("check")}<span>{x}</span></li>' for x in items) + "</ul>"


def faq(items, c=False):
    out = []
    for q, a in items:
        out.append(f'<details><summary>{e(q)}<span class="pm" aria-hidden="true"></span></summary><div class="ans"><p>{a}</p></div></details>')
    return f'<div class="faq{" c" if c else ""}">' + "".join(out) + "</div>"


def head(h, sub=None, mode="c", tag="h2", cls="d2"):
    s = f'<p class="lead">{sub}</p>' if sub else ""
    return f'<div class="head {mode}"><{tag} class="{cls}">{h}</{tag}>{s}</div>'


def sec(body, cls="", id=None, wrap=True):
    i = f' id="{id}"' if id else ""
    inner = f'<div class="wrap">{body}</div>' if wrap else body
    return f'<section class="sec {cls}"{i}>{inner}</section>'


# ---------------------------------------------------------------- data
TIERS = {
    "mem": dict(name="Membership", line="Train on your own, with a plan.", tag="The easiest way in",
                y=("₹35,000", "a year", "about ₹2,917 a month"), m=("₹7,000", "for one month", "or ₹35,000 a year"),
                ics=["scan", "dumbbell", "bowl", "pin", "device"],
                best="The easiest way in. Self-directed lifters, and anyone who wants to start now and add support later.",
                inc=["Fitness Assessment and your Fitness Report", "Personalised training plan", "Personalised nutrition plan",
                     "Strength, cardio and functional training areas", "Orb support"]),
    "pt": dict(name="Personal Training", line="A coach beside you, every session.", price="₹82,500",
               y=("₹82,500", "a year", "incl. GST"), m=None, frm=True, ics=["user", "scan", "dumbbell", "chat", "pin"],
               best="Plateaus, technique, accountability, busy schedules.",
               inc=["One-to-one training sessions", "Fitness Assessment and your Fitness Report",
                    "Workout plan and technique guidance", "Dedicated health coach", "Full facility access"]),
    "comp": dict(name="Comprehensive", line="Training, food and health, handled together.", price="₹85,000",
                 y=("₹85,000", "a year", "incl. GST"), m=None, frm=True, ics=["scan", "steth", "bowl", "trend", "chat", "pin"],
                 best="Weight loss, lifestyle conditions, anyone who wants the full team.",
                 inc=["Baseline Assessment and your Health Blueprint", "Doctor consultation",
                      "Nutrition plan and dietitian follow-ups", "Progress tracking",
                      "Dedicated health coach", "Full facility access"]),
}


def tier(k, full=True, hl=None, cta=None):
    """One plan card (the user, 8 Dec, after a reference of soft pricing cards): name, one line, the price for the chosen billing,
    one full-width button, the inclusions each with an icon, and a quiet way to try a session first. The highlighted card carries a
    soft glow behind its top half. Each card holds its yearly and its monthly price; the switch in pricing() shows one of them.
    A monthly price nobody has confirmed yet is never invented: the card keeps showing its yearly price."""
    T = TIERS[k]
    hl = (k == "mem") if hl is None else hl

    def price(pz, attr):
        if pz is None:  # no monthly price confirmed yet: show the yearly one, never a note (the user, 8 Dec: no visible To-confirm)
            pz = T["y"]
        n, a, b = pz
        frm = '<em>From</em>' if T.get("frm") else ""
        return f'<p class="pc-pr" {attr}><b>{frm}{n}</b><span>{a}<br>{b}</span></p>'
    kind = "ink" if hl else "soft"
    if cta is None:
        cta = {"mem": btn("Join Membership", kind, open="join", icon=None),
               "pt": btn("Talk to a coach", kind, wa_msg="Hi, I'd like to know about Personal Training at Cureocity Fitness Hub."),
               "comp": btn("Book a consultation", kind, open="consult", icon=None)}[k]
    tag = f'<span class="pc-tag">{T["tag"]}</span>' if hl and T.get("tag") else ""
    glow = '<span class="pc-glow" aria-hidden="true"></span>' if hl else ""
    inc = '<ul class="pc-inc">' + "".join(f'<li>{I(ic)}<span>{t}</span></li>' for ic, t in zip(T["ics"], T["inc"])) + "</ul>"
    best = f'<p class="pc-best"><b>Best for</b> {T["best"]}</p>' if full else ""
    foot = '<p class="pc-ft">Not sure yet? <button type="button" class="pc-lk" data-open="trial">Book your first session</button></p>'
    return f'''<article class="pc{' hl' if hl else ''}">{glow}<div class="pc-top"><div class="pc-hd"><h3 class="pc-n">{T["name"]}</h3>{tag}</div>
      <p class="pc-l">{T["line"]}</p><div class="pc-prs">{price(T["y"], "data-y")}{price(T.get("m"), "data-m")}</div><div class="pc-cta">{cta}</div></div>
      {inc}{best}{foot}</article>'''


def pricing(full=True):
    """The three plans under one Monthly / Yearly switch (yearly first: it is the value story). Without JavaScript the switch is
    hidden and the yearly prices show."""
    sw = ('<div class="bill" role="group" aria-label="Show prices"><span class="bill-th" aria-hidden="true"></span>'
          '<button type="button" data-bill="m" aria-pressed="false">Monthly</button><button type="button" data-bill="y" aria-pressed="true">Yearly</button></div>')
    return f'<div class="pricing" data-pricing data-bill="y">{sw}<div class="tiers">{tier("mem", full)}{tier("pt", full)}{tier("comp", full)}</div></div>'


# ---------------------------------------------------------------- chrome
# the header keeps three links (the user, 8 Dec, twelfth pass: "only Orb, Programmes and Prices & plans"); the rest live in the footer
NAV = [("Orb", "/orb/"), ("Programmes", None), ("Prices & plans", "/membership/")]
PROGS = [("Body Transformation", "/body-transformation/", "Build muscle on a plan made from your numbers."),
         ("Strength & Performance", "/strength-performance/", "Break a plateau. Strength, conditioning and performance."),
         ("Weight Loss", "/weight-loss/", "Lose fat, keep muscle, with a dietitian and a trainer on one plan."),
         ("Lifestyle Conditions", "/lifestyle-conditions/", "PCOS / PCOD, thyroid, diabetes, BP, cholesterol or fatty liver.")]


def logo():
    return ('<a class="logo" href="/" aria-label="Cureocity Fitness Hub, home">'
            '<img class="lw" src="/assets/img/logo-hub-white.png" alt="" width="170" height="44">'
            '<img class="lk" src="/assets/img/logo-hub-ink.png" alt="" width="170" height="44"></a>')


LOCKUP_W, LOCKUP_H = 1544.9, 154.1  # viewBox of assets/img/logo-hub-line.svg


def logo_line():
    """The one-line lockup from the user's drawing: Cureocity logo + 'fitness hub'. Takes the header's colour."""
    return ('<a class="logo logo-line" href="/" aria-label="Cureocity Fitness Hub, home">'
            f'<svg viewBox="0 0 {LOCKUP_W} {LOCKUP_H}" fill="currentColor" aria-hidden="true"><use href="/assets/img/logo-hub-line.svg#l" width="{LOCKUP_W}" height="{LOCKUP_H}"/></svg></a>')


def header(slug, mode, lp=None):
    dark = " dark" if mode == "dark" else ""
    if lp:
        return f'''<header class="hdr lp{dark}"><div class="wrap">{logo_line()}<span class="lp-note">{e(lp["note"])}</span>
          <div class="hdr-cta">{btn("WhatsApp", "line btn-sm", wa_msg=lp["wa"]).replace("btn-line", "btn-line hide-s")}{btn(lp["cta"], "cta btn-sm", open=lp["open"], icon=None)}</div></div></header>'''
    items = []
    for label, href in NAV:
        if href is None:
            cur = slug in ("programmes", "body-transformation", "strength-performance", "weight-loss", "lifestyle-conditions")
            links = "".join(f'<a href="{h}"><b>{e(t)}</b><span>{e(d)}</span></a>' for t, h, d in PROGS[:2])
            links2 = "".join(f'<a href="{h}"><b>{e(t)}</b><span>{e(d)}</span></a>' for t, h, d in PROGS[2:])
            items.append(f'''<div class="dd"><button type="button" aria-expanded="false" aria-haspopup="true"{' aria-current="page"' if cur else ''}>Programmes{I("down")}</button>
              <div class="ddm"><div><div class="grp">Train</div>{links}</div><div><div class="grp">Specific goals</div>{links2}</div>
              <a class="all" href="/programmes/">All programmes{I("arrow")}</a></div></div>''')
        else:
            cur = ' aria-current="page"' if href.strip("/") == slug else ""
            items.append(f'<a href="{href}"{cur}>{e(label)}</a>')
    home = " home top" if slug == "" else ""
    return f'''<header class="hdr{dark}{home}"><div class="wrap">{logo_line()}<nav class="nav" aria-label="Main"><i class="nav-ind" aria-hidden="true"></i>{"".join(items)}</nav>
      <div class="hdr-cta"><button type="button" class="hdr-touch" data-open="contact">{I("chat")}<span>Get in touch</span></button>
      <button type="button" class="burger" aria-label="Open menu" aria-expanded="false">{I("menu")}</button></div></div></header>
      <div class="mm" role="dialog" aria-modal="true" aria-label="Menu"><div class="mm-top">{logo_line()}<button type="button" class="mm-x" aria-label="Close menu">{I("x")}</button></div>
      <nav aria-label="Mobile"><a href="/orb/">Orb</a><a href="/programmes/">Programmes</a>
      {"".join(f'<a class="sub" href="{h}">{e(t)}</a>' for t, h, d in PROGS)}<a href="/membership/">Prices &amp; plans</a></nav>
      <div class="stack" style="gap:10px">{btn("Book your first session", "white", open="trial")}{btn("WhatsApp us", "line-d", wa_msg=WA_DEFAULT)}</div></div>'''


def footer():
    col = lambda h, links: f'<div><h3>{h}</h3><ul>' + "".join(f'<li><a href="{u}">{e(t)}</a></li>' for t, u in links) + "</ul></div>"
    return f'''<footer class="ftr"><div class="wrap"><div class="ftr-grid">
      <div>{logo()}<address>{e(ADDRESS)}<br>{e(HOURS)} · Closed on Sunday<br><a href="tel:+918921846821">{PHONE}</a> · {walink("WhatsApp")}</address></div>
      {col("Explore", [("How it works", "/how-it-works/"), ("Assessments", "/assessments/"), ("Membership", "/membership/"), ("The Hub", "/the-hub/"), ("Orb", "/orb/")])}
      {col("Programmes", [(t, h) for t, h, d in PROGS])}
      {col("Visit", [("Visit the hub", "/visit/"), ("Questions", "/faq/"), ("Orb website", ORB_SITE)])}
      </div><div class="ftr-social"><a href="{IG_FIT}" target="_blank" rel="noopener">{I("insta")}@cureocityfitness</a><a href="{IG_MAIN}" target="_blank" rel="noopener">{I("insta")}@cureocity.in</a>
      <a href="{GOOGLE}" target="_blank" rel="noopener">{I("star")}{RATING} on Google · {REVIEWS} reviews</a></div>
      <div class="ftr-bot"><span>© 2026 Cureocity. Cureocity Fitness Hub, Panampilly Nagar, Kochi.</span></div></div></footer>'''


def contact_tpl():
    """The header's "Get in touch" sheet: WhatsApp, call or visit, then the first session."""
    row = lambda ic, k, v, href, ext: (f'<a class="ct-row" href="{e(href)}"' + (' target="_blank" rel="noopener"' if ext else "")
                                       + f'>{I(ic)}<span><small>{k}</small><b>{v}</b></span>{I("out" if ext else "arrow")}</a>')
    return f'''<template id="tpl-contact"><div class="stack" style="gap:10px"><h2 class="d3" id="sheet-t">Get in touch</h2>
      <p class="p">Questions about training, membership or a health condition? Message us, call, or come by the hub.</p></div>
      <div class="ct"><div class="ct-rows">{row("wa", "WhatsApp", "Chat with the team", wa("Hi, I have a question about Cureocity Fitness Hub."), True)}
      {row("phone", "Call", PHONE, "tel:" + PHONE.replace(" ", ""), False)}
      {row("pin", "Visit", "RCC Building, Panampilly Nagar", MAPS, True)}</div>
      <p class="small ct-hours">{e(HOURS)} · Closed on Sunday</p></div>
      {btn("Book your first session", "ink", open="trial")}</template>'''


def mbar(open_="trial", label="Book your first session", msg=WA_DEFAULT):
    return f'<div class="mbar">{btn(label, "white", open=open_, icon=None)}<a class="btn btn-line-d btn-wa" href="{e(wa(msg))}" target="_blank" rel="noopener" aria-label="WhatsApp us">{I("wa")}</a></div>'


LD = {
    "@context": "https://schema.org", "@type": "HealthClub", "name": "Cureocity Fitness Hub",
    "description": "Kochi's assessment-first fitness hub, with trainers, dietitians, doctors and health coaches working on one plan.",
    "telephone": PHONE,
    "address": {"@type": "PostalAddress", "streetAddress": "Door 56, RCC Building, G-355, Panampilly Nagar", "addressLocality": "Kochi",
                "addressRegion": "Kerala", "postalCode": "682036", "addressCountry": "IN"},
    "openingHoursSpecification": [{"@type": "OpeningHoursSpecification", "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"], "opens": "06:00", "closes": "21:00"}],
    "priceRange": "₹7,000 – ₹85,000",
}


def page(slug, title, desc, body, mode="solid", lp=None, bar=None, noindex=False):
    out = ROOT / ("index.html" if slug == "" else f"{slug}/index.html")
    out.parent.mkdir(parents=True, exist_ok=True)
    ld = f'<script type="application/ld+json">{json.dumps(LD, ensure_ascii=False)}</script>' if slug in ("", "visit") else ""
    robots = '<meta name="robots" content="noindex">' if noindex else ""
    bar = bar or {}
    doc = f'''<!doctype html>
<html lang="en-IN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
{robots}
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:type" content="website">
<meta property="og:image" content="/assets/img/film-poster.webp">
<meta name="theme-color" content="#0E0E10">
<link rel="preload" href="/assets/fonts/Manrope-Medium.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/assets/fonts/Inter-Regular.woff2" as="font" type="font/woff2" crossorigin>
{'<link rel="preload" href="/assets/fonts/Manrope-Bold.woff2" as="font" type="font/woff2" crossorigin>' if slug == "" else ""}
<link rel="icon" href="/assets/img/favicon.png">
<link rel="stylesheet" href="/assets/css/site.css">
{ld}
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
{header(slug, mode, lp)}
<main id="main">
{body}
</main>
{footer()}
{mbar(**bar) if slug != "thanks" else ""}
{contact_tpl()}
<script src="/assets/js/site.js" defer></script>
</body>
</html>
'''
    out.write_text(doc, encoding="utf-8")
    print("wrote", out.relative_to(ROOT))


# ================================================================ HOME
HOW = [
    ("Assess", "Body composition, muscle mass, body fat, strength, endurance, mobility, posture and how you move, plus your history, sleep, stress and routine.",
     "as-bodycomp", "A member on the body-composition scanner while a coach reads the results", ["Body composition", "Strength", "Mobility", "Posture"], "50% 30%"),
    ("Plan", "Your Fitness Report turns the findings into training priorities, nutrition targets and milestones you can see.",
     "as-vitals", "A coach recording a member’s readings at the laptop", ["Fitness Report", "Training priorities", "Nutrition targets"], "50% 45%"),
    ("Train", "Structured programming set to your level. Trainers coach technique, breathing and load, one-to-one if you want it.",
     "rider", "A member training on a Technogym bike at the hub", ["Technique", "Breathing", "Load"], "60% 50%"),
    ("Support", "Doctors, dietitians and health coaches join when your goal needs them. Orb keeps the plan with you.",
     "as-bp", "A coach checking a member’s blood pressure", ["Doctors", "Dietitians", "Health coaches", "Orb"], "50% 50%"),
    ("Review", "Regular reassessments show what’s working and what to change next.",
     "as-step", "A coach timing a member’s step test", ["Reassessment", "What changed", "What’s next"], "50% 55%"),
]

# Cureocity's own story videos on Vimeo: id, name, role (as shown in the video), length
MEMBERS = [
    ("1243747537", "Dinesh A", "Advocate", "2:26"),
    ("1243753283", "Tom Thomas", "Business Consultant", "2:09"),
    ("1243756037", "Neha V Nair", "Student", "1:43"),
    ("1243746974", "Shazal Salam", "Member story", "1:48"),
    ("1243746284", "Sanjana George", "Member story", "1:54"),
    ("1243753749", "Sayuj M", "Member story", "1:10"),
    ("1243746318", "“So last year, when I…”", "Member story", "2:09"),
    ("1243747176", "On the floor", "Members training at the hub", "1:05"),
    ("1243747404", "Training together", "Members training at the hub", "0:58"),
]
# Instagram reels by Kochi creators who visited (captions as posted)
CREATORS = [
    ("1245465921", "@amitha_jobin", "“Egane tudaganam? Evide tudaganam?”", "1:27"),
    ("1245465915", "Instagram reel", "“They actually do a proper deep dive…”", "1:55"),
    ("1245465922", "Instagram reel", "“I have been working out with @cureocity.in…”", "1:29"),
    ("1245465917", "Instagram reel", "“Most people start with workouts, diets and random advice.”", "1:48"),
    ("1245465995", "Instagram reel", "“A space that actually makes you want to show up.”", "1:20"),
]

# stations in assessment.mp4: start second, name, what it shows
CHAPTERS = [
    (0, "Body composition", "Muscle and fat, measured on the scanner."),
    (12, "Body measurements", "Waist and body measurements with a tape."),
    (18, "Spine &amp; posture", "A scan along the spine for posture."),
    (27, "Blood pressure &amp; vitals", "Resting readings before any effort."),
    (48, "Push-up test", "Upper-body strength endurance."),
    (63, "Flexibility", "Sit and reach."),
    (72, "Treadmill test", "Cardio fitness at a steady effort."),
    (81, "Step test", "Cardio fitness and recovery."),
]

# the hub in numbers: SAMPLE figures from the user's brief (7 Dec night: "this many clients onboarded, this many assessments, this many
# reached their results"), shown labelled until Cureocity supplies real ones. value, suffix, caption
# the team, connected (home): key, icon, name. Only the icon and the name are shown (the user, 7 Dec night)
TEAM = [
    ("doc", "steth", "Doctor"),
    ("diet", "bowl", "Dietitian"),
    ("train", "dumbbell", "Trainer"),
    ("coach", "chat", "Health coach"),
    ("psy", "mind", "Psychologist"),
]
NUMBERS = [
    (2400, "+", "Members onboarded"),
    (3100, "+", "Assessments completed"),
    (1800, "+", "Reached their first goal"),
    (48000, "+", "Sessions coached"),
    (92, "%", "Stay on after their first plan"),
    (14, "", "Experts on one team"),
]

# the floors, in the order you climb them (the user's list, 7 Dec night): key, name, what it is for, side label, side value
FLOORS = [
    ("lounge", "The lounge", "Where it starts: a conversation about your goals, your day and your health.", "This is", "Your first<br>experience point"),
    ("assess", "Assessment floor", "Body composition, vitals, flexibility and cardio fitness, measured before you train.", "It ends in", "Your Baseline Report"),
    ("cardio", "Cardio floor", "Bikes and treadmills by the glass, for steady work and intervals.", "Equipped with", "technogym"),
    ("strength", "Strength floor", "Machines, plate-loaded stations and free weights, for every kind of lifting.", "Equipped with", "technogym"),
    ("func", "Functional floor", "Air bikes and rowers for intervals and conditioning.", "Built for", "Conditioning"),
]


def story_card(vid, name, role, dur, kind):
    return f'''<li class="sc" data-kind="{kind}"><button type="button" class="sc-b" data-vimeo="{vid}" data-title="{e(name)} · {e(role)}" aria-label="Play: {e(name)}, {e(role)} ({dur})">
        <img src="/assets/img/story-{vid}.webp" alt="" loading="lazy" decoding="async">
        <span class="sc-play">{I("play")}<span>{dur}</span></span>
        <span class="sc-t"><b>{name}</b><span>{role}</span></span></button></li>'''


def home():
    # the hero (the user's drawing, 7 Dec night): the line on the left with the two glass pills under it, three facts at the bottom right.
    # Scrolling on, the film shrinks into one card in the centre, with the hub in one paragraph on its left and the four pointers on its right.
    facts = [("ticket", "Annual fitness membership", '₹28,000 <s><span class="sr">was </span>₹35,000</s>', "/membership/", False),
             ("clock", "Monday to Saturday", "6 am – 9 pm", None, False),
             ("pin", "Find the hub", "Panampilly Nagar", MAPS, True)]
    fx = ""
    for i, (ic, sm, b, href, ext) in enumerate(facts):
        inner = f'{I(ic)}<span><small>{sm}</small><b>{b}</b></span>'
        tgt = ' target="_blank" rel="noopener"' if ext else ""
        fx += f'<li style="--i:{i}">' + (f'<a href="{href}"{tgt}>{inner}</a>' if href else f'<div>{inner}</div>') + "</li>"
    said = "Kochi’s assessment-first fitness hub. We measure how you move, what you’re built of and how you live. Then we build your training and nutrition around it."
    words = said.split(" ")
    ws = " ".join(f'<span class="w" style="--i:{n}">{w}</span>' for n, w in enumerate(words))
    # the right of the film card (the user, 7 Dec night, third pass): only the hub's one-line logo, level with the paragraph,
    # both on the card's centre line
    hx = f'''<section class="hx" data-hx aria-label="Cureocity Fitness Hub, Kochi">
  <div class="hx-pin">
    <div class="hx-film" data-dark-hero>
      {film("hero-film", eager=True, name="film")}
      <div class="hero-in">
        <h1 class="hero-h"><span class="ln"><span>Know your body.</span></span> <span class="ln"><span>Then train it.</span></span></h1>
        <div class="hero-cta">{btn("Book your first session", "white", open="trial", icon=None, cls="btn-pill")}<button type="button" class="btn btn-pill btn-black" data-film-open>Watch hub tour</button></div>
      </div>
      <ul class="hero-facts" aria-label="At a glance">{fx}</ul>
    </div>
    <div class="hx-grid">
      <h2 class="sr">About the hub</h2>
      <p class="hx-said" style="--n:{len(words)}">{ws}</p>
      <div class="hx-slot"><span class="hx-tag"><i aria-hidden="true"></i>Inside the hub · Panampilly Nagar</span>
        <button type="button" class="hx-play" data-film-open>{I("play")}<span>Watch hub tour</span></button></div>
      <div class="hx-side"><svg class="hx-logo" viewBox="0 0 {LOCKUP_W} {LOCKUP_H}" role="img" aria-label="Cureocity Fitness Hub"><use href="/assets/img/logo-hub-line.svg#l" width="{LOCKUP_W}" height="{LOCKUP_H}"/></svg></div>
    </div>
  </div>
</section>'''

    # where to start (7 Dec night, fourth pass: the user's own design, built to it exactly, with the user's gradients and cutouts):
    # one centred group of 972px at most, two portrait cards (a centred title, a light pill, the member at the bottom) over one wide
    # Orb card. The weight loss card carries the user's "↓ 32 lbs*" under one warm falling line, after their reference (8 Dec; the
    # asterisk points to the note under the cards), which draws down while the figure counts up when the card comes into view. The pills name where each card goes (the design said
    # "Explore Orb" on all three). On the Orb card a conversation with Orb rises out of the member's phone, as on the Orb website's
    # hero (the user, same night); site.js writes it.
    bs_graph = '''<svg class="bs-graph" viewBox="0 0 134 52" aria-hidden="true" focusable="false"><defs><linearGradient id="bsLn" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#F2A143"/><stop offset=".6" stop-color="#F8BE70"/><stop offset="1" stop-color="#FFE0B6"/></linearGradient></defs><path class="ln" d="M3 5L32 7C52 9 64 31 90 39C104 43 114 45 125 46" pathLength="1"/><circle class="en" cx="127" cy="46" r="5.6"/></svg>'''
    # phones (the user, 16 Dec): on a phone the Orb card shows the Orb app instead of the member with his phone, as a phone mockup
    # rising out of the card. Its screen follows the real Orb app chat (Orb Website assets, phone-app-chat): a question, the signals
    # Orb connected, its answer, and "Ask anything…" at the foot. site.js types each question into the bar, sends it and lets Orb
    # answer, a conversation at a time, while the card is on screen. The first exchange is in the page, so without JavaScript or
    # with reduced motion the phone shows it complete. The mockup is a picture (aria-hidden); the card's title carries the meaning.
    wave = '<svg class="bs-wv" viewBox="0 0 24 24"><path d="M4 10v4M8 7v10M12 4v16M16 8v8M20 10.5v3"/></svg>'
    send = '<svg class="bs-sd" viewBox="0 0 24 24"><path d="M12 19V5M6 11l6-6 6 6"/></svg>'
    bs_app = f'''<div class="bs-app" aria-hidden="true"><div class="bs-dev"><div class="bs-scr">
            <div class="bs-chat"><p class="bs-q">Why do I feel so tired today?</p>
              <div class="bs-a"><p class="bs-k"><b>Connected 7 health signals</b><span>Worked across your health data</span></p><p class="bs-r">Late dinner and low recovery yesterday are the most likely reasons.</p></div></div>
            <div class="bs-ask"><span class="bs-in"><span class="bs-ph">Ask anything…</span><span class="bs-ty"></span></span><span class="bs-go">{wave}{send}</span></div>
            <i class="bs-hm"></i></div></div></div>'''
    start = f'''<section class="sec bs" id="start"><div class="wrap">
      <h2 class="bs-head">Your best starts here</h2>
      <div class="bs-box"><div class="bs-grid">
        <a class="bs-card bs-wl" href="/weight-loss/">
          <h3 class="bs-t">Start your<br> weight loss journey</h3>
          <span class="bs-pill">Explore weight loss</span>
          <img class="bs-cut" src="/assets/img/bs-woman.webp" alt="" width="720" height="853" loading="lazy" decoding="async">
          <div class="bs-drop" data-bs-drop>{bs_graph}
            <p class="bs-lbs"><span class="bs-dn" aria-hidden="true"><svg viewBox="0 0 12 16"><path d="M6 1.5v12.5M1.5 9.5 6 14l4.5-4.5"/></svg></span><span class="sr">Down </span><span class="bs-n"><b data-v="32">32</b> lbs</span><span class="sr"> (an example)</span></p></div></a>
        <a class="bs-card bs-mb" href="/membership/">
          <h3 class="bs-t">One Membership for<br> your fitness</h3>
          <span class="bs-pill">Explore membership</span>
          <img class="bs-cut" src="/assets/img/bs-stretch.webp" alt="" width="800" height="785" loading="lazy" decoding="async"></a>
        <a class="bs-wide" href="{ORB_SITE}" target="_blank" rel="noopener">
          <h3 class="bs-wt">What works for<br> your health?<br> Orb tells you first.</h3>
          <img class="bs-cut" src="/assets/img/bs-phone-man.webp" alt="" width="920" height="598" loading="lazy" decoding="async">
          <span class="bs-glow" aria-hidden="true"></span><div class="bs-thread" aria-hidden="true"></div>
          <span class="bs-pill">Explore Orb<span class="sr"> (opens the Orb website)</span></span>
          {bs_app}</a>
      </div></div></div></section>'''

    # the baseline (the user's brief, 7 Dec night, second pass, after small glass cards on a photo, a "Thinking…" orb and an "Ask" pill):
    # the member stands exactly in the middle of the page the whole way. One heading at a time on the left; on the right, small glass
    # cards: collecting (diet, then fitness with a scan over the member, then doctor), connecting (the cards fly into an AI pill and a
    # glow passes over the member), prioritising (one short list), then "Your plan", with the member's photo where the 3D body was.
    # Pinned and driven by scroll above 1100px (site.js adds .live); below that, and with reduced motion, it stacks, centred and complete.
    # No numbers and no step badges: the rows are examples of what a plan holds.
    # Third pass (same night): the connecting pill names Cureocity Intelligence, with a progress ring round its orb and a slot for each
    # card it takes in; "What comes first" says where each need came from and sorts itself; the member flies into the plan without a swap.
    # 8 Dec: the user's new member photo (red tee, arms crossed, fading out at the waist) and the white-to-pink background.
    tick = I("check")
    collect = [("bowl", "Diet consultation", "Collecting your meals and habits"),
               ("scan", "Fitness assessment", "Scanning your posture and strength"),
               ("steth", "Doctor consultation", "Reviewing your history and sleep")]
    c_cards = "".join(f'''<li class="bj-c"><span class="bj-ci">{I(ic)}</span><span class="bj-cb"><b>{t}</b><span>{s}</span></span>
            <span class="bj-cs" aria-hidden="true"><i class="bj-spin"></i>{tick}</span></li>''' for ic, t, s in collect)
    marks = [("r", .53, .43, "Posture"), ("l", .5, .56, "Body composition"), ("r", .2, .655, "Strength")]  # on the 8 Dec photo
    # what comes first, in priority order; each says which consultation it came from. --o is how many rows it moves when the list
    # sorts itself (live): the rows first stand in the order they were collected (diet, fitness, doctor), then slide into this order.
    needs = [("dumbbell", "Lower-body strength", "Fitness assessment", "now", 2),
             ("bowl", "Protein at every meal", "Diet consultation", "now", -1),
             ("moon", "Sleep and recovery", "Doctor consultation", "next", 1),
             ("bowl", "Fewer meals out", "Diet consultation", "later", -2)]
    n_rows = "".join(f'<li style="--o:{o};--k:{k}"><span class="bj-ni">{I(ic)}</span><span class="bj-nt"><b>{t}</b><small>{src}</small></span>'
                     f'<span class="bj-tw"><em class="bj-tag {tg}">{tg.title()}</em></span></li>' for k, (ic, t, src, tg, o) in enumerate(needs))
    plan_rows = [("now", "Lower-body strength", "With your trainer"), ("now", "Protein at every meal", "With your dietitian"),
                 ("next", "Sleep and recovery", "With your health coach"), ("later", "Fewer meals out", "With your dietitian")]
    p_rows = "".join(f'<li><em class="bj-tag {tg}">{tg.title()}</em><span><b>{t}</b><small>{w}</small></span></li>' for tg, t, w in plan_rows)
    p_team = "".join(f'<li>{I(ic)}{t}</li>' for ic, t in [("dumbbell", "Trainer"), ("bowl", "Dietitian"), ("steth", "Doctor"), ("chat", "Health coach")])
    says = ["Connecting your data", "Prioritising your needs", "Preparing your plan"]
    baseline = f'''<section class="bj" id="baseline" data-bj aria-labelledby="bj-h">
      <div class="bj-pin">
        <div class="bj-ph p0"><div class="bj-tx"><h2 class="bj-h" id="bj-h">Start with a clear baseline</h2>
          <p class="bj-p">Before you train, we collect what shapes your food and your plan.</p></div></div>
        <figure class="bj-fig" aria-hidden="true"><img src="/assets/img/baseline-member.webp" srcset="/assets/img/baseline-member-900.webp 698w, /assets/img/baseline-member.webp 1315w" sizes="(min-width: 1101px) 46vh, 70vw" alt="" width="1315" height="1696" loading="lazy" decoding="async">
          <i class="bj-glow"></i><i class="bj-scan"><b></b></i>{"".join(f'<span class="bj-mk {k}" style="--mx:{x};--my:{y}"><i></i><b>{t}</b></span>' for k, x, y, t in marks)}</figure>
        <div class="bj-ph p1"><div class="bj-tx"><h3 class="bj-t">Collecting your health information</h3></div>
          <ol class="bj-vis bj-cards">{c_cards}</ol></div>
        <div class="bj-ph p2"><div class="bj-tx"><h3 class="bj-t">Connecting all this data</h3></div>
          <div class="bj-vis bj-ai" aria-hidden="true"><span class="bj-orb"><i></i><svg class="bj-ring" viewBox="0 0 48 48"><circle class="t" cx="24" cy="24" r="22.5"/><circle class="v" cx="24" cy="24" r="22.5" pathLength="100"/></svg></span>
            <span class="bj-aib"><small>Cureocity Intelligence</small><span class="bj-say">{"".join(f'<span>{s}</span>' for s in says)}</span></span>
            <span class="bj-src">{"".join(f'<i style="--i:{n}">{I(ic)}</i>' for n, (ic, _t, _s) in enumerate(collect))}</span></div></div>
        <div class="bj-ph p3"><div class="bj-tx"><h3 class="bj-t">Prioritising your health needs</h3></div>
          <div class="bj-vis bj-pri"><p class="bj-ph-h"><b>What comes first</b><span>Sorted from your consultations</span></p><ol>{n_rows}</ol></div></div>
        <div class="bj-ph p4"><div class="bj-tx"><h3 class="bj-t">Preparing your plan</h3></div>
          <div class="bj-vis bj-plan" role="group" aria-labelledby="bj-plan-h">
            <div class="bj-pf"><img src="/assets/img/baseline-member-900.webp" alt="" loading="lazy" decoding="async"></div>
            <div class="bj-pb"><p class="bj-pk">From your Baseline Assessment</p><h3 class="bj-pt" id="bj-plan-h">Your plan</h3>
              <ol class="bj-pl">{p_rows}</ol>
              <ul class="bj-team" aria-label="Your team">{p_team}</ul>
              <div class="bj-cta">{btn("Book a Baseline Assessment", "ink", open="baseline", icon=None, cls="btn-pill")}{btn("View sample report", "white", href="/assessments/#reports", icon=None, cls="btn-pill")}</div>
              <p class="bj-fine">Every membership includes the Fitness Assessment. The diet and doctor consultations come with the Baseline Assessment.</p></div></div></div>
      </div>
    </section>'''

    # member stories (the user, 7 Dec night): one mixed rail, a creator first, then members and creators in turn; a smaller head that
    # sits level with its line; the foot is "Follow us" with Instagram, YouTube and LinkedIn, each named, and the rail's arrows
    mixed = [x for pair in zip([("c",) + c for c in CREATORS], [("m",) + m for m in MEMBERS]) for x in pair]
    mixed += [("m",) + m for m in MEMBERS[len(CREATORS):]] + [("c",) + c for c in CREATORS[len(MEMBERS):]]
    cards = "".join(story_card(v, n, r, d, k) for k, v, n, r, d in mixed)
    follow = "".join(social(nm, url, ic) for nm, url, ic in SOCIAL)
    stories = f'''<section class="sec night stories-sec" id="stories"><div class="wrap">
      <div class="head split st-head"><h2 class="st-h">Real members. In their own words.</h2>
        <div class="stack"><p class="lead">Kochi creators who came to see for themselves, and members on what changed: an advocate, a business consultant, a student. Tap a story to watch it with sound.</p>{gbadge()}</div></div></div>
      <ul class="rail" data-rail>{cards}</ul>
      <div class="wrap rail-foot"><div class="follow"><p>Follow us</p>{follow}</div>
        <div class="rail-nav"><button type="button" class="rn prev" data-rail-prev>{I("arrow")}Previous</button><button type="button" class="rn" data-rail-next>Next{I("arrow")}</button></div></div>
    </section>'''

    # the hub in numbers (the user, 8 Dec, ninth pass, after a strip of fitness-tracker logos: "write it like WHOOP, fading out like
    # this"). One line of words, then a single row of the six figures, each over its label, that drifts slowly sideways with its ends
    # fading out; the figure nearest the middle is ink and the rest pale grey, like the logos. It holds still while the pointer is on it;
    # with reduced motion it stands still, centred; without JavaScript it stands still with every figure in ink.
    # SAMPLE figures until Cureocity supplies its own: they must be replaced before the page goes live.
    nm_items = "".join(f'<li class="nm"><b class="nm-v">{v:,}{suf}</b><span class="nm-c">{cap}</span></li>' for v, suf, cap in NUMBERS)
    nums = f'''<section class="sec nms-sec" aria-labelledby="nms-h"><div class="nms" data-nums>
      <h2 class="nms-h" id="nms-h">The hub in numbers.</h2>
      <div class="nms-vp"><div class="nms-tr"><ol class="nms-cp">{nm_items}</ol><ol class="nms-cp" aria-hidden="true">{nm_items}</ol></div></div>
    </div></section>'''

    # not the regular gym you expect (the user, 8 Dec: only "the same 90 days, two ways", a smaller head, and one rounded box you drag
    # across). Left of the handle, a regular gym in black and white with its problems popping up over it, scattered; right of it,
    # Cureocity in colour, the member calm, with his assessment, plan, team, Orb and body composition in neat cards, each joined to
    # him by a thin rose line (site.js draws the lines from the photo's real box). The user's own photos: source-images/vs-*.
    # Second pass (same day, the user): the head in Manrope SemiBold; the pop-ups straight, not tilted; the member in the centre of
    # the box, as the photo was framed; no lines, the cards simply stand either side of him.
    vs_pops = [  # text, desktop x, y, phone x, y (box %); "" = not on phones. Two tidy rows, above the heads and below the feet (8 Dec)
        ("No assessment", 16, 14, 27, 19), ("Random workouts", 37, 14, 27, 91), ("Guesswork diet", 21, 87, 27, 82),
        ("Crowded floor", 40, 87, "", ""), ("Nobody tracks progress", 66, 14, "", ""), ("Same plan for everyone", 75, 87, "", "")]
    pops = "".join(f'<li class="vp{" nph" if px == "" else ""}" style="--x:{x}%;--y:{y}%;--k:{k}'
                   + (f';--px:{px}%;--py:{py}%' if px != "" else "") + f'"><span class="vx">{I("x")}</span>{t}</li>'
                   for k, (t, x, y, px, py) in enumerate(vs_pops))
    up, dn = ('<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="M7 17 17 7M9 7h8v8"/></svg>',
              '<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="M7 7l10 10M17 9v8H9"/></svg>')
    team3 = "".join(f'<span class="vt">{I(ic)}<small>{nm}</small></span>' for ic, nm in (("dumbbell", "Trainer"), ("bowl", "Dietitian"), ("steth", "Doctor")))
    vs_cards = [  # class, inner html, desktop x, y, side (1: the card's right edge at x, 0: its left edge), phone x, y, side
        ("v-base", f'<span class="vok">{I("check")}</span><p class="vv">Baseline Assessment<small>Done</small></p>', 61, 25, 0, 97, 17, 1),
        ("v-team", f'<p class="vk">Your team</p><div class="vts">{team3}</div>', 35, 31, 1, 3, 21, 0),
        ("v-plan", '<p class="vk">Your plan</p><p class="vv">Week 6 of 12</p><span class="vbar"><i></i></span>', 61, 50, 0, "", "", ""),
        ("v-body", f'<p class="vk">Body composition</p><div class="vtags"><span class="vtag dn">Fat{dn}</span><span class="vtag up">Muscle{up}</span></div>', 35, 63, 1, 3, 85, 0),
        ("v-orb", '<span class="vav" aria-hidden="true"></span><p class="vv">Today’s session is ready</p>', 61, 76, 0, 97, 89, 1),
    ]
    cards = "".join(f'<li class="vc {c}{" nph" if px == "" else ""}" style="--x:{x}%;--y:{y}%;--dax:{ax};--k:{k}'
                    + (f';--px:{px}%;--py:{py}%;--pax:{pax}' if px != "" else "") + f'">{h}</li>'
                    for k, (c, h, x, y, ax, px, py, pax) in enumerate(vs_cards))
    knob = ('<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M9.5 7 4.5 12l5 5M14.5 7l5 5-5 5"/></svg>')
    cmp = f'''<section class="sec vs-sec" aria-labelledby="vs-h"><div class="wrap" id="cmp">
      <div class="vs-head"><h2 class="vs-h" id="vs-h">Not the regular gym you expect.</h2><p class="vs-sub">The same 90 days, two ways.</p></div>
      <div class="vs" data-vs style="--x:50%">
        <div class="vs-side vs-cur">
          <div class="vs-stage"><img src="/assets/img/vs-cureocity.webp" srcset="/assets/img/vs-cureocity-1200.webp 1200w, /assets/img/vs-cureocity.webp 2000w" sizes="(max-width: 700px) 230vw, 64vw" width="2000" height="1125" alt="At Cureocity: a member doing a lunge with a dumbbell, calm and in control" loading="lazy" decoding="async"></div>
          <p class="vs-tag cur"><img src="/assets/img/mark-ink.png" alt="" width="131" height="131">Cureocity</p>
          <ul class="vs-cards" aria-label="At Cureocity">{cards}</ul>
        </div>
        <div class="vs-side vs-gym">
          <div class="vs-stage"><img src="/assets/img/vs-gym.webp" srcset="/assets/img/vs-gym-1200.webp 1200w, /assets/img/vs-gym.webp 2000w" sizes="(max-width: 700px) 230vw, 64vw" width="2000" height="1125" alt="At a regular gym: a crowd of men straining through random exercises, all at once" loading="lazy" decoding="async"></div>
          <p class="vs-tag gym">A regular gym</p>
          <ul class="vs-pops" aria-label="At a regular gym">{pops}</ul>
        </div>
        <input class="vs-range" type="range" min="0" max="100" step="1" value="50" aria-label="Compare a regular gym with Cureocity: lower shows more of Cureocity, higher more of the regular gym">
        <div class="vs-bar" aria-hidden="true"><span class="vs-knob">{knob}</span></div>
      </div>
    </div></section>'''

    chs = "".join(f'''<li><button type="button" data-t="{t}" data-end="{(CHAPTERS[i + 1][0] if i + 1 < len(CHAPTERS) else 92)}"><span class="t">{t // 60}:{t % 60:02d}</span>
        <span class="n"><b>{n}</b><small>{d}</small></span><span class="bar" aria-hidden="true"><i></i></span></button></li>''' for i, (t, n, d) in enumerate(CHAPTERS))
    afilm = sec(f'''<div class="afilm"><div class="af-head"><h2 class="d2">Inside a real Fitness Assessment.</h2>
        <p class="lead">Eight stations, from the body-composition scan to the step test. Tap a station to watch that part.</p></div>
      <div class="af-stage" data-afilm><video src="/assets/video/assessment.mp4" poster="/assets/img/assessment-poster.webp" muted playsinline preload="none" aria-label="A member going through the Fitness Assessment, station by station"></video>
        <button type="button" class="af-play" data-af-play><span class="pz">{I("pause")}Pause</span><span class="pl">{I("play")}Watch · 1:32</span></button>
        <span class="af-now" data-af-now></span></div>
      <div class="af-list"><ol class="af-ch" aria-label="Assessment stations">{chs}</ol>
        <p class="mt">{link("How we work, step by step", "/how-it-works/")}</p></div></div>''', id="assessment")

    # pricing on Home (the user, 8 Dec, ninth pass: "the type is still big, the boxes far too wide"): a smaller head, and smaller
    # cards in a narrower row, so more room either side. "Compare memberships" stays.
    tiers = sec(f'''<div class="head c sm xs"><h2 class="d2">Choose how much support you want.</h2><p class="lead">Every plan starts with an assessment. What changes is how many experts work on it with you.</p></div>
      {pricing(full=False)}
      <p class="mt-l" style="text-align:center">{link("Compare memberships", "/membership/")}</p>''', "stone pr-sm")

    # built by doctors (the user, 8 Dec, after a membership-block reference; it replaced "Doctor-led. Coach-delivered.", which had too
    # much text). Second pass the same day: the right-hand side is the Orb site's design for our two medical directors, two 4:5
    # black-and-white portraits side by side, the second set lower, each named in white over a dark fade; they open upwards as they come
    # into view and drift a little apart as you scroll. The footnote and the To-confirm note went at the user's ask.
    DOCS = [("lubna", "Dr. Lubna Ali", "smiling", "40% 30%"), ("vijesh", "Dr. Vijesh Vijayan", "seated, mid-conversation", "45% 30%")]
    bd_docs = "".join(f'''<figure class="bd-dr" style="--k:{k}"><div class="bd-drp"><img src="/assets/img/doctor-{d}.webp" width="880" height="1100" alt="{nm}, {how}" style="object-position:{op}" loading="lazy" decoding="async"></div>
        <figcaption><b>{nm}</b><span>Medical Director</span></figcaption></figure>''' for k, (d, nm, how, op) in enumerate(DOCS))
    bd_pts = "".join(f'<li><span class="bd-ok">{I("check")}</span>{x}</li>' for x in
                     ["Doctor consultation and report review", "Training intensity set to your health", "One team working from one plan"])
    doctor = f'''<section class="sec bd-sec" id="team" aria-labelledby="bd-h"><div class="wrap bd">
  <div class="bd-copy">
    <h2 class="bd-h" id="bd-h"><span>Built by doctors.</span> <span>Delivered by coaches.</span></h2>
    <ul class="bd-pts">{bd_pts}</ul>
    <div class="bd-cta">{btn("Book a consultation", "ink", open="consult")}</div>
  </div>
  <div class="bd-team" data-bd aria-label="Cureocity's medical directors">{bd_docs}</div>
</div></section>'''

    # one health ecosystem (the user, 8 Dec, ninth pass, with their own mock over the team photo): the photo full screen, edge to
    # edge; their head top left and their paragraph top right, in white; the team pills kept on the people; and a few glass cards of
    # the member's own numbers floating round her (heart rate, the treadmill, Orb logging the session). It sits right above "Built by
    # doctors". The photo covers the section (a container unit), so pills and cards stay on the people at any size. The data cards are
    # pictures of the idea (aria-hidden) with SAMPLE figures. On tablets and phones the words sit above the photo and only the
    # heart-rate card stays; on phones the pills keep only their names. (It replaced "One team. One picture of you.", a rounded box, the same day.)
    tp_people = [  # icon, name, desktop x, y (the pill's bottom, photo %), phone x, y
        ("dumbbell", "Trainer", 18.5, 41.5, 16.5, 41.5), ("bowl", "Dietitian", 30.5, 43, 33, 43),
        ("chat", "Health coach", 69, 47, 73, 39), ("steth", "Doctor", 84, 35.5, 91, 26.5)]
    tp_pills = "".join(f'<li class="tp-pill" style="--x:{x}%;--y:{y}%;--px:{px}%;--py:{py}%;--k:{k}">{I(ic)}{nm}</li>'
                       for k, (ic, nm, x, y, px, py) in enumerate(tp_people))
    hr_line = ('<svg class="tp-ln" viewBox="0 0 120 30" preserveAspectRatio="none" aria-hidden="true">'
               '<path d="M0 19H24l4-9 5 15 5-11 3 5H62l4-14 5 21 4-11 3 4H120"/></svg>')
    tp_data = f'''<ul class="tp-data" aria-hidden="true">
        <li class="tp-d tp-hr" style="--x:57.5%;--y:25.5%;--k:0"><p class="tp-dk"><span class="tp-pulse"></span>Heart rate</p><p class="tp-dv"><b data-hr>142</b><small>bpm</small></p>{hr_line}<p class="tp-ds">Zone 3 · steady</p></li>
        <li class="tp-d tp-tm" style="--x:30.2%;--y:28.5%;--k:1"><p class="tp-dk">{I("gauge")}Treadmill</p><dl class="tp-dl"><div><dt>Pace</dt><dd>8.4<small>km/h</small></dd></div><div><dt>Distance</dt><dd>2.1<small>km</small></dd></div><div><dt>Time</dt><dd>18:40</dd></div></dl></li>
        <li class="tp-d tp-orb" style="--x:44%;--y:17.5%;--k:2"><img src="/assets/img/orb-sphere.webp" alt="" width="44" height="44" loading="lazy" decoding="async"><p><b>Orb</b>Logged to today’s plan</p><span class="tp-ok">{I("check")}</span></li>
      </ul>'''
    connected = f'''<section class="tp-sec" id="connected" aria-labelledby="tp-h">
  <div class="tp" data-tp>
    <div class="tp-stage"><img src="/assets/img/team-photo.webp" srcset="/assets/img/team-photo-1200.webp 1200w, /assets/img/team-photo.webp 2000w" sizes="100vw" width="2000" height="1388" alt="A member running on a treadmill while her trainer, dietitian, health coach and doctor watch her" loading="lazy" decoding="async">
      <ul class="tp-pills" aria-label="Your team">{tp_pills}</ul>{tp_data}</div>
    <div class="tp-hd"><h2 class="tp-h" id="tp-h">One health <br>ecosystem, personal to <br>every person</h2>
      <p class="tp-p">Orb connects your assessment, workout plan and meal plan with what you share each day. It logs, adapts and follows up — across the app and WhatsApp.</p></div>
  </div>
</section>'''

    # the hub, floor by floor (the user's brief and reference frame, 7 Dec night: "you are now witnessing · cardio floor · equipped with
    # Technogym"). Full-bleed loops of real hub footage; above 900px on screens at least 600px tall it pins, and scrolling raises each floor
    # over the last like a lift, the name rolling to the next. Otherwise the floors stack, each a full-bleed frame with its caption.
    # The user's fifth floor, "CrossFit", is named the functional floor: CrossFit is a registered brand that only affiliates may use.
    # Third pass (same night): the head ("The hub, floor by floor" and "Take the tour"), the floor index and "Pause films" are gone at
    # the user's ask; the head stays for screen readers only.
    def fl_side(lab, val, n=None):
        st = f' style="--i:{n}"' if n is not None else ""
        if val == "technogym":
            return f'<p class="fl-sd"{st}><span>{lab}</span><img src="/assets/img/technogym.png" alt="Technogym" width="440" height="124" loading="lazy" decoding="async"></p>'
        return f'<p class="fl-sd"{st}><span>{lab}</span><b>{val}</b></p>'
    fl_items = "".join(f'''<li class="fl-f" style="--i:{n}" data-f="{k}">
          <div class="fl-m"><img src="/assets/img/floor-{k}.webp" srcset="/assets/img/floor-{k}-960.webp 960w, /assets/img/floor-{k}.webp 1920w" sizes="100vw" alt="" loading="lazy" decoding="async">
            <video muted loop playsinline preload="none" aria-hidden="true" data-src="/assets/video/floor-{k}"></video></div>
          <div class="fl-cap"><p class="fl-ey">You are now witnessing</p><h3 class="fl-n">{nm}</h3><p class="fl-s">{sp}</p>{fl_side(lab, val)}</div></li>'''
                       for n, (k, nm, sp, lab, val) in enumerate(FLOORS))
    fl_names = "".join(f'<b style="--i:{n}">{x[1]}</b>' for n, x in enumerate(FLOORS))
    fl_lines = "".join(f'<p style="--i:{n}">{x[2]}</p>' for n, x in enumerate(FLOORS))
    fl_sides = "".join(fl_side(x[3], x[4], n) for n, x in enumerate(FLOORS))
    floors = f'''<section class="fl night" id="space" data-floors aria-labelledby="fl-h"><div class="fl-pin">
      <h2 class="sr" id="fl-h">The hub, floor by floor</h2>
      <ol class="fl-list">{fl_items}</ol>
      <div class="fl-hud" aria-hidden="true">
        <p class="fl-ey">You are now witnessing</p>
        <div class="fl-roll"><div class="fl-rin">{fl_names}</div></div>
        <div class="fl-ss">{fl_lines}</div>
        <div class="fl-sds">{fl_sides}</div>
      </div>
    </div></section>'''

    orb = sec(orb_cards(), "ob-sec")

    # "Progress you can measure, not just weigh." left Home at the user's ask (8 Dec, tenth pass); the block is kept, unused.
    prog = sec(f'''<div class="prog"><div><h2 class="d2">Progress you can measure, not just weigh.</h2><p class="lead" style="margin-top:18px">Weight is one number. We track the ones that tell the real story.</p>
      <div class="ptabs" role="tablist" aria-label="Choose a measure">{"".join(f'<button type="button" role="tab" data-set="{k}" aria-selected="{"true" if k == "weight" else "false"}">{t}</button>' for k, t in [("weight", "Weight"), ("fat", "Body fat"), ("muscle", "Muscle"), ("strength", "Strength"), ("mobility", "Mobility")])}</div>
      <div class="others"><p class="small" style="margin-bottom:10px">Also tracked</p>{chips(["Endurance", "Consistency", "Energy", "Nutrition adherence"])}</div></div>
      {chart_block()}</div>''', "stone")

    # working towards something specific (the user, 8 Dec, eleventh pass, with their two-card design and its parts): the head as small
    # as the Orb head and centred; two pink cards, each with its name, one line and a white pill, and the user's cut-out person on the
    # right. The whole card is the link. The mock's pill said "Explore Orb"; these cards open the programmes, so it says "Explore".
    gcards = [("wl", "/weight-loss/", "Weight loss", "Lose fat, keep muscle, with a dietitian and a trainer on one plan.", 1, "goal-weight-loss", 760, 721),
              ("lc", "/lifestyle-conditions/", "Lifestyle conditions", "PCOS / PCOD, thyroid, diabetes, BP, cholesterol and fatty liver.", 2, "goal-lifestyle", 820, 702)]
    gl = "".join(f'''<a class="gl-c gl-{k}" href="{h}"><img class="gl-bg" src="/assets/img/goal-bg-{b}.webp" alt="" loading="lazy" decoding="async">
        <img class="gl-p" src="/assets/img/{p}.webp" alt="" width="{w}" height="{hh}" loading="lazy" decoding="async">
        <div class="gl-b"><h3 class="gl-h">{t}</h3><p class="gl-s">{ln}</p><span class="gl-btn">Explore</span></div></a>'''
                 for k, h, t, ln, b, p, w, hh in gcards)
    goals = sec(f'''{head("Working towards something specific?", mode="c sm xs")}<div class="gl">{gl}</div>''', "stone").replace('class="sec stone"', 'class="sec stone" style="padding-top:0"')

    # join Kochi's top 1% (the user, 8 Dec, eleventh pass, after a wall of rounded photos with big words between them, "give love get
    # love"): four rows of members on stone, each row carrying one word of the line in rose, zigzagging down. The photos are the member
    # and creator stories already on Home (their posters, cropped to faces, each opens its film) and stills of members at the hub. The
    # rows drift sideways a little as the page scrolls, alternate rows in opposite directions, each word held near its place (site.js);
    # hovering a story lifts its name and greys the rest. The heading is the words, said once for screen readers.
    wl_said = {v: (n, r, du) for v, n, r, du in MEMBERS}
    wl_said.update({v: (n, "Creator visit", du) for v, n, q, du in CREATORS})
    def wl_label(v):
        n, r, du = wl_said[v]
        if n.startswith("“") or n == "Instagram reel":
            n = "Member story" if v in dict((m[0], 1) for m in MEMBERS) else "Creator visit"
        return n, r, du
    # (kind, source, width in row heights, framing), the clearest faces first: they take the places next to the words
    pool = [("s", "1243753283", 1.5, "22%"), ("p", "wall-cheer", 1.7, "45% 30%"), ("s", "1243747537", 1.5, "15%"), ("s", "1243756037", 1.3, "14%"),
            ("s", "1243746974", 1.6, "14%"), ("p", "wall-laugh", 1.7, "50% 35%"), ("s", "1243753749", 1.4, "15%"), ("s", "1245465921", 1.3, "26%"),
            ("s", "1245465922", 1.5, "22%"), ("p", "rider", 1.8, "62% 40%"), ("s", "1245465915", 1.3, "15%"), ("s", "1245465917", 1.4, "9%"),
            ("p", "as-treadmill", 1.2, "50% 62%"), ("s", "1243747404", 1.6, "6%"), ("s", "1243746318", 1.3, "18%"), ("p", "wall-group", 1.7, "50% 32%"),
            ("s", "1243746284", 1.8, "29%"), ("s", "1243747176", 1.5, "30%"), ("p", "wall-bench", 1.7, "30% 55%"), ("p", "as-bp", 1.3, "50% 28%"),
            ("p", "wall-class", 1.6, "50% 32%"), ("p", "as-vitals", 1.2, "50% 42%"), ("s", "1245465995", 1.5, "67%"), ("p", "as-flex", 1.4, "50% 70%")]
    # each row: its word, and where the word sits across the screen (wide, phone)
    cw_rows = [("Join", .36, .4), ("Kochi’s", .6, .5), ("Top", .3, .36), ("1%", .64, .6)]
    SIDE = 5  # photos either side of each word, so the row covers the widest screens while it drifts
    # fill the places the eye sees first: each place scores by how far inside a wide screen it sits (the room on its side of the word,
    # in vw, less a photo's width, about 14.6vw, for each place out). The best-placed take the photos in order; a photo comes round
    # again only in the places off the screen's edge, and never twice in one row. EM is each word's width in ems; the words are 11.5vw.
    EM = {"Join": 2.25, "Kochi’s": 3.8, "Top": 2.0, "1%": 1.45}
    def cw_score(r, sd, rk):
        word, xd = cw_rows[r][0], cw_rows[r][1]
        room = (xd if sd == 0 else 1 - xd) * 100 - EM[word] * 11.5 / 2
        return room - rk * 14.6
    slot, inrow, q = {}, [set() for _ in cw_rows], 0
    for r, sd, rk in sorted(((r, sd, rk) for r in range(len(cw_rows)) for sd in (0, 1) for rk in range(SIDE)), key=lambda t: -cw_score(*t)):
        while pool[q % len(pool)][1] in inrow[r]:
            q += 1
        slot[r, sd, rk] = pool[q % len(pool)]
        inrow[r].add(pool[q % len(pool)][1])
        q += 1
    seen, cw_html = set(), ""
    for r, (word, xd, xm) in enumerate(cw_rows):
        cells = []
        for sd, rk in [(0, x) for x in range(SIDE - 1, -1, -1)] + [(None, None)] + [(1, x) for x in range(SIDE)]:
            if sd is None:
                cells.append(f'<span class="cw-w" style="--k:{r}" aria-hidden="true">{word}</span>')
                continue
            kind, src, a, fr = slot[r, sd, rk]
            k = rk + 1 + r
            if kind == "p":
                cells.append(f'<span class="cw-t" style="--a:{a};--pos:{fr};--k:{k}" aria-hidden="true"><img src="/assets/img/{src}.webp" alt="" loading="lazy" decoding="async"></span>')
                continue
            n, role, du = wl_label(src)
            rep_ = ' tabindex="-1" aria-hidden="true"' if src in seen else ""
            seen.add(src)
            full, frole = wl_said[src][0], wl_said[src][1]
            cells.append(f'<button type="button" class="cw-t cw-s" style="--a:{a};--pos:50% {fr};--k:{k}" data-vimeo="{src}" data-title="{e(full)} · {e(frole)}" '
                         f'aria-label="Play: {e(n)}{", " + e(role) if role != n else ""} ({du})"{rep_}><img src="/assets/img/story-{src}.webp" alt="" loading="lazy" decoding="async">'
                         f'<span class="cw-n">{I("play")}<b>{n}</b><small>{du}</small></span></button>')
        cw_html += f'<div class="cw-row" style="--xd:{xd};--xm:{xm}">' + "".join(cells) + "</div>"
    comm = f'''<section class="cw" id="community" data-cw aria-labelledby="cw-h"><h2 class="sr" id="cw-h">Join Kochi’s top 1%.</h2>
      <div class="cw-wall">{cw_html}</div>
      <div class="wrap cw-ft"><p class="lead">Founders, doctors, professionals and athletes who take their health as seriously as their work.</p>
        <div class="row">{btn("Become a member", "ink", open="join")}<button type="button" class="btn btn-line" data-vimeo="1245465995" data-title="A creator’s visit to the hub">{I("play")}Watch a visit · 1:20</button></div></div></section>'''

    # we're near you (the user, 7 Dec 2026, after a white clay isometric reference): a white clay model of the hub's corner of Panampilly
    # Nagar (tools/nearby.py), the hub drawn in the same clay, with pins on the places people know (no render and no trees: 7 Dec night;
    # third pass: the hub a plain block a little larger than its neighbours, with its logo, and no "not to scale" line).
    nbm = nearby_map()
    vx, vy, vw, vh = nbm["vb"]

    def nb_at(x, y):
        return f"left:{(x - vx) / vw * 100:.2f}%;top:{(y - vy) / vh * 100:.2f}%"
    nb_pins = "".join(
        f'<span class="nb-pin {"hub" if p["k"] == "hub" else p.get("side", "c")}" style="{nb_at(p["ax"], p["ay"])};--s:{p["stem"] / vw * 100:.2f};--d:{p["d"]:.2f}s">'
        f'<span class="nb-tag"><b>{p["name"]}</b>{"<small>" + p["sub"] + "</small>" if p["sub"] else ""}</span><i class="nb-stem"></i><i class="nb-dot"></i></span>'
        for p in nbm["pins"])
    nb_said = "; ".join(p["name"] + ", " + p["sub"].lower() for p in nbm["pins"][1:] if p["sub"])
    near = f'''<section class="nb" id="near" data-nb aria-labelledby="nb-h">
  <div class="wrap nb-hd"><h2 class="d2" id="nb-h">We’re near you.</h2>
    <p class="lead">On St A, just off Panampilly Nagar Avenue. If you know Fabindia, you’ve found us: we’re next door.</p></div>
  <div class="nb-scroll"><div class="nb-map" role="img" aria-label="An illustrated map of Panampilly Nagar: Cureocity Fitness Hub on St A, with {nb_said}.">
    <div class="nb-layer"><svg viewBox="{vx} {vy} {vw} {vh}" aria-hidden="true">{nbm["back"]}</svg></div>
    {nb_pins}</div></div>
  <p class="nb-foot nb-swipe">Swipe to look around.</p>
  <div class="wrap"><div class="nb-info"><ul class="nb-facts">
    <li>{I("pin")}<span><b>Door 56, RCC Building</b>G-355, Panampilly Nagar, Kochi</span></li>
    <li>{I("clock")}<span><b>Monday to Saturday</b>6 am – 9 pm · Closed on Sunday</span></li>
    <li>{I("phone")}<span><b><a href="tel:+918921846821">{PHONE}</a></b>Call or WhatsApp</span></li>
    <li class="nb-g">{I("star")}<span><b>{RATING} on Google</b><a href="{GOOGLE}" target="_blank" rel="noopener">{REVIEWS} reviews</a></span></li></ul>
    <div class="nb-acts">{btn("Get directions", "ink", href=DIRS, ext=True, icon="out")}{btn("Open in Maps", "line", href=MAPS, ext=True, icon="out")}</div></div></div>
</section>'''
    # "Come and see it for yourself" left Home at the user's ask (8 Dec, eleventh pass); its facts sit under the map now.
    # questions (the user, 8 Dec, eleventh pass, after a centred FAQ reference: a small label, the head, one line, a narrow column of
    # question cards, then "Got any more questions?" and one button; tighter spacing). The questions are the doubts people bring
    # before they start, answered only with what the site already states. Whether the trial fee counts towards a membership is not
    # known yet, so it is not said (no To-confirm note on Home).
    fq_items = [
        ("I haven’t worked out in years. Is this for me?",
         "Yes. First-timers, returners and experienced lifters all start with an assessment, and your plan is set to where you are today."),
        ("What happens when I join?",
         "It starts in the lounge with a conversation about your goals, your day and your health. The Fitness Assessment then measures your body composition, vitals, flexibility and cardio fitness, and your training and nutrition plans are built from it."),
        ("What does a membership include, and what does it cost?",
         'Membership is ₹35,000 a year, or ₹7,000 for one month. It includes the Fitness Assessment and your Fitness Report, personalised training and nutrition plans, the strength, cardio and functional training areas, and Orb support. Personal Training and Comprehensive add a coach or the full health team. <a href="/membership/">See all plans</a>.'),
        ("Can I try a session before I join?",
         "Yes. A trial session is ₹500. Book it here, or message us on WhatsApp and we’ll find you a time."),
        ("Will I have to give up the food I like?",
         "No. Your nutrition plan starts from the food you already eat at home and adjusts portions, balance and timing."),
        ("I have PCOS / PCOD, thyroid or diabetes. Can I train here?",
         'Yes, with a plan set to your health. On Comprehensive, a doctor reviews your history and reports first, and your training intensity is set from there. See <a href="/lifestyle-conditions/">Training with a lifestyle condition</a>.'),
        ("I travel a lot. How do I keep up?",
         "Orb, your AI coach, keeps today’s plan, your workout log and your meal photos with you on WhatsApp and the app, wherever you are."),
    ]
    fq_list = "".join(f'''<details class="fq-q"><summary>{e(q)}<span class="fq-pm" aria-hidden="true"></span></summary><div class="fq-a"><p>{a}</p></div></details>'''
                      for q, a in fq_items)
    fq = f'''<section class="sec stone fq" aria-labelledby="fq-h"><div class="wrap fq-in">
      <p class="fq-ey">FAQ</p>
      <h2 class="fq-h" id="fq-h">What people ask <br>before they start.</h2>
      <p class="lead fq-l">From your first visit to training with a health condition. If yours isn’t here, we’re a message away.</p>
      <div class="fq-list">{fq_list}</div>
      <p class="fq-more">Got more questions?</p>
      <div class="row fq-acts">{btn("Get in touch", "line", open="contact", icon="chat")}{link("All questions", "/faq/")}</div>
    </div></section>'''
    # the last section (the user, 8 Dec, eleventh pass, with their design and its parts): "Start by knowing where you stand." on the
    # user's white-to-pink ground, their cut-out person training just right of centre, one white pill. The mock's pill said "Explore
    # Orb"; Home's last ask is the site's one action, so it says "Book your first session". Other pages keep final_cta().
    final = f'''<section class="fc" data-fc aria-labelledby="fc-h"><img class="fc-bg" src="/assets/img/final-bg.webp" alt="" loading="lazy" decoding="async">
      <img class="fc-p" src="/assets/img/final-person.webp" srcset="/assets/img/final-person-760.webp 760w, /assets/img/final-person.webp 1400w" sizes="(max-width: 960px) 125vw, 70vw" width="1400" height="1179" alt="" loading="lazy" decoding="async">
      <div class="fc-b"><h2 class="fc-h" id="fc-h">Start by <br>knowing where <br>you stand.</h2>{btn("Book your first session", "white", open="trial", icon=None)}</div></section>'''
    return hx + start + baseline + stories + nums + tiers + connected + doctor + floors + orb + goals + comm + near + fq + final


def orb_block(h="The hub closes at 9. Your plan doesn’t.", tag="h2"):
    uses = [("cal", "Today’s plan", "See the workout for today"), ("log", "Workout log", "Record what you actually did"),
            ("cam", "Meal photo", "Send a photo of your meal"), ("bell", "Follow-ups", "A nudge when the week slips"),
            ("device", "On WhatsApp &amp; the app", "Wherever you are")]
    return f'''<div class="orb"><div><{tag} class="d2">{h}</{tag}>
      <p class="lead" style="margin-top:20px">Orb, Cureocity’s personal AI coach, carries your plan home, to the office and on every trip. Check today’s workout, log what you actually did, send a photo of your lunch, and get a nudge when the week slips. At your next check-in, you and your coach look at the same picture.</p>
      <ul class="uses">{"".join(f'<li>{I(i)}<span>{t}</span><small>{s}</small></li>' for i, t, s in uses)}</ul>
      <div class="row mt">{btn("Meet Orb", "ink", href="/orb/")}{link("Visit the Orb website", ORB_SITE, quiet=True, ext=True, icon="out")}</div></div>
      {orb_stage()}</div>'''


def orb_cards():
    # the hub closes at 9 (the user, 8 Dec, after a three-card "why choose us" reference; the old block, a long paragraph, five uses
    # and two phones, was congested): a small pill, the head and one short line, then three cards. In the centre the user's Orb phone
    # on its blue gradient; either side a light card with an icon, a title, one line and a small white UI panel that shows the idea:
    # today's workout with what is done, and a meal photo logged. The panels are pictures (aria-hidden); the titles carry the meaning.
    # On phones and small tablets the cards become a swipeable row, the Orb phone first.
    # Ninth pass (the user, same day): the centre phone shows the week's workout plan, not the Orb globe. The picture's screen was
    # cleared and the plan is drawn over it in HTML (aria-hidden), sized to the card so it stays inside the glass and fades with the
    # phone; today (Tuesday, lower body) is the session the left card checks off.
    days = [("M", 7, "dn"), ("T", 8, "on"), ("W", 9, ""), ("T", 10, ""), ("F", 11, ""), ("S", 12, ""), ("S", 13, "")]
    wk = "".join("<li" + (f' class="{c}"' if c else "") + f"><i>{d}</i>{n}</li>" for d, n, c in days)
    ups = "".join(f'<li>{I(ic)}<b>{t}</b><small>{m}</small></li>' for ic, t, m in
                  [("trend", "Zone 2 walk", "Wed · 30 min"), ("dumbbell", "Upper body", "Thu · 45 min"), ("spark", "Mobility", "Fri · 20 min")])
    scr = f'''<div class="ob-scr" aria-hidden="true">
            <div class="ob-sh"><span class="ob-bk">{I("arrow")}</span><p>Workout plan<small>Week 6 of 12</small></p><img src="/assets/img/orb-sphere.webp" alt="" width="44" height="44" loading="lazy" decoding="async"></div>
            <ol class="ob-wk">{wk}</ol>
            <div class="ob-td"><div><p class="ob-tk">Today</p><p class="ob-tt">Lower body</p><p class="ob-tm">4 exercises · 40 min</p></div><span class="ob-go">{I("play")}</span></div>
            <p class="ob-nx">Coming up</p><ul class="ob-up">{ups}</ul></div>'''
    ex = [("Goblet squat", "3 × 12", True), ("Romanian deadlift", "3 × 10", True), ("Walking lunge", "2 × 12", False), ("Calf raise", "3 × 15", False)]
    exs = "".join(f'''<li{' class="dn"' if d else ""}><span class="ob-ck">{I("check") if d else ""}</span>{n}<b>{r}</b></li>''' for n, r, d in ex)
    return f'''<div class="ob" data-ob>
      <div class="head c sm ob-head"><p class="ob-ey"><img src="/assets/img/orb-sphere.webp" alt="" width="44" height="44" loading="lazy" decoding="async">Orb, your AI coach</p>
        <h2 class="d2">The hub closes at 9. Your plan doesn’t.</h2>
        <p class="lead">Orb carries it home, to work and on every trip.</p></div>
      <ul class="ob-cards">
        <li class="ob-card ob-l" style="--k:0">{I("dumbbell")}<h3 class="ob-t">Today’s workout</h3><p class="ob-s">Your plan for today, ready on your phone.</p>
          <div class="ob-ui" aria-hidden="true"><p class="ob-uh">Today · Lower body</p><ul class="ob-ex">{exs}</ul><span class="ob-btn">Log workout</span></div></li>
        <li class="ob-card ob-c" style="--k:1"><img class="ob-ph" src="/assets/img/orb-card-phone.webp" srcset="/assets/img/orb-card-phone-640.webp 640w, /assets/img/orb-card-phone.webp 958w" sizes="(max-width: 1000px) 78vw, 26vw" width="958" height="1240" alt="A phone showing the week's workout plan in the Orb app" loading="lazy" decoding="async">
          {I("cal")}<h3 class="ob-t">Your week, planned</h3><p class="ob-s">Your coach’s plan, in the Orb app.</p>{scr}</li>
        <li class="ob-card ob-r" style="--k:2">{I("cam")}<h3 class="ob-t">Snap your meal</h3><p class="ob-s">Send a photo. Orb logs it for you.</p>
          <div class="ob-ui ok" aria-hidden="true"><span class="ob-okc">{I("check")}</span><p class="ob-okt">Lunch logged</p><p class="ob-oks">Orb read your meal photo</p>
            <p class="ob-sl">Summary</p><dl class="ob-sum"><dt>Meal</dt><dd>Veg bowl</dd><dt>Time</dt><dd>1:15 PM</dd><dt>Sent on</dt><dd>WhatsApp</dd></dl><span class="ob-btn">See today’s meals</span></div></li>
      </ul>
      <div class="row ob-cta">{btn("Meet Orb", "ink", href="/orb/")}{link("Visit the Orb website", ORB_SITE, quiet=True, ext=True, icon="out")}</div></div>'''


def orb_stage(eager=False):
    ld = 'fetchpriority="high"' if eager else 'loading="lazy"'
    return f'''<div class="orb-stage" aria-label="Orb on WhatsApp and in the app"><div class="glow"><img src="/assets/img/orb-sphere.webp" alt="" {ld}></div>
      <img class="ph1" src="/assets/img/phone-whatsapp.webp" alt="Orb chatting with a member on WhatsApp" {ld}>
      <img class="ph2" src="/assets/img/screen-meal-scan.webp" alt="Orb reading a meal photo" {ld}></div>'''


def chart_block():
    grid = "".join(f'<line x1="44" x2="586" y1="{y}" y2="{y}"/>' for y in (22, 99.3, 176.7, 252))
    axis = "".join(f'<text x="{44 + 542 * dd / 90:.1f}" y="282" text-anchor="{a}">Day {dd}</text>' for dd, a in ((0, "start"), (30, "middle"), (60, "middle"), (90, "end")))
    return f'''<div class="chart" data-chart>
      <div class="chart-h"><div class="big"><span data-big>−1.4</span><small data-unit>kg</small></div><p class="cap" data-cap>Down 1.4 kg. On the scale alone, 90 days can look like very little happened.</p></div>
      <svg viewBox="0 0 600 300" role="img" aria-label="Illustrative 90-day progress chart">
        <defs><linearGradient id="cfill" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#E0505A" stop-opacity=".18"/><stop offset="1" stop-color="#E0505A" stop-opacity="0"/></linearGradient></defs>
        <g class="grid">{grid}</g><g class="axis">{axis}</g>
        <path class="area" d=""/><path class="ln" d=""/><circle class="start" r="5" cx="-20" cy="-20"/><circle class="end" r="6" cx="-20" cy="-20"/>
        <text class="vlab v0" x="-50" y="-50"></text><text class="vlab v1" text-anchor="end" x="-50" y="-50"></text>
      </svg>
      <div class="chart-foot"><span>Illustrative example, not a real member’s data.</span><span>{tbc("reassessment frequency")}</span></div></div>'''


def visit_block(h="Visit the hub", tag="h2", cls="d2"):
    return f'''<div class="visit"><div class="visit-media"><figure class="bld">{img("hub-front", "The Cureocity building in Panampilly Nagar: a grey block wall with hanging green plants and a glass top floor")}<figcaption>Look for this building</figcaption></figure>
      <div class="map"><iframe src="{MAP_EMBED}" title="Map: RCC Building, Panampilly Nagar, Kochi" loading="lazy" referrerpolicy="no-referrer-when-downgrade"></iframe>
      <div class="pin"><i></i><span><b style="font-weight:500">Cureocity Fitness Hub</b><br><span class="small">Door 56, RCC Building</span></span></div></div></div>
      <div><{tag} class="{cls}">{h}</{tag}>
      <div class="facts"><div>{I("pin")}<span><b>Cureocity Fitness Hub</b>Door 56, RCC Building, G-355<br>Panampilly Nagar, Kochi, Ernakulam, Kerala 682036<br><span class="small">Look for the RCC Building and Door 56. The map pin may show our shorter name, Cureocity.</span></span></div>
      <div>{I("clock")}<span><b>Hours</b>{HOURS}<br>Closed on Sunday</span></div>
      <div>{I("phone")}<span><b>Call or WhatsApp</b><a href="tel:+918921846821">{PHONE}</a></span></div>
      <div>{I("star")}<span><b>{RATING} on Google</b>{REVIEWS} reviews · <a href="{GOOGLE}" target="_blank" rel="noopener">Read them</a></span></div></div>
      <div class="row mt">{btn("Book your first session", "ink", open="trial")}{btn("WhatsApp us", "line", wa_msg="Hi, I'd like to visit the hub. What times are available?")}</div>
      <p class="mt-s">{link("Get directions", MAPS, quiet=True, ext=True, icon="out")}</p>
      <p class="small mt-s">Parking, drop-off and step-free entry: {tbc("details")}</p></div></div>'''


def final_cta(h, ctas, src=None, note=None):
    n = f'<p class="small">{note}</p>' if note else ""
    bg = f'<div class="bg">{img(src, "")}</div>' if src else loop_bg()
    return f'''<section class="final">{bg}<div class="wrap"><h2 class="d1">{h}</h2><div class="row">{ctas}</div>{n}</div></section>'''


def orbstrip():
    return f'''<div class="orbstrip"><div class="orbi"><img src="/assets/img/orb-sphere.webp" alt="" loading="lazy"></div>
      <div><h3 class="d3">Your plan, between sessions</h3><p class="p" style="margin-top:8px">Orb, Cureocity’s personal AI coach, keeps today’s plan, your workout log and your meal photos with you on WhatsApp and the app.</p>
      {chips(["Today’s plan", "Workout log", "Meal photo", "Follow-ups", "On WhatsApp &amp; the app"])}</div>{link("Meet Orb", "/orb/")}</div>'''


def sample_fitness_report():
    return f'''<article class="rpage"><span class="tag rose sample-tag">Sample page</span>
      <div class="rpage-h"><div><h3 class="d3">Fitness Report</h3><small>Week one · Fitness Assessment</small></div>{I("scan")}</div>
      <div class="rgrid"><div><span>Body fat</span><b>22.4<small>%</small></b></div><div><span>Skeletal muscle mass</span><b>31.8<small>kg</small></b></div>
      <div><span>Squat, 5 reps</span><b>70<small>kg</small></b></div><div><span>Hip mobility</span><b>74<small>/100</small></b></div>
      <div><span>Posture</span><b>1.8<small>cm forward head</small></b></div><div><span>Balance, single leg</span><b>24<small>s right</small></b></div></div>
      <div class="rprio"><h4>Training priorities</h4><ol><li>Hip mobility before heavier squats</li><li>Upper-back strength for posture</li><li>Two conditioning sessions a week</li></ol></div>
      <div class="rprio"><h4>Nutrition targets · first milestone</h4><ol><li>Protein at every meal</li><li>Reassess body composition at 90 days</li></ol></div></article>'''


def sample_blueprint():
    return f'''<article class="rpage dark"><span class="tag rose sample-tag" style="background:var(--rose-fill);color:#fff">Sample page</span>
      <div class="rpage-h"><div><h3 class="d3">Health Blueprint</h3><small>Baseline Assessment · reviewed with a doctor</small></div>{I("trend")}</div>
      <div class="rgrid"><div><span>Goal</span><b style="font-size:19px">Lose fat, keep muscle</b></div><div><span>Training</span><b style="font-size:19px">3 strength · 2 conditioning</b></div>
      <div><span>Nutrition strategy</span><b style="font-size:19px">Home food, set portions</b></div><div><span>Sleep</span><b style="font-size:19px">Aim for 7 hours</b></div></div>
      <div class="rprio"><h4>Lifestyle recommendations</h4><ol><li>A 15-minute walk after dinner</li><li>Screens off before bed</li></ol></div>
      <div class="rprio"><h4>Milestones</h4><ol><li>Week 4: training routine settled</li><li>Day 90: reassessment and plan review</li></ol></div>
      <p class="small">Metabolic and hormonal markers appear here where clinically appropriate. {tbc("exact markers")}</p></article>'''


# ================================================================ INNER PAGES
def how_page():
    deep = [
        ("01", "Assess", "Your Fitness Assessment looks at body composition, skeletal muscle mass, body fat, strength, endurance, mobility, posture and movement quality, plus your training history, routine and recovery.", plate("as-bodycomp", "A member on the body-composition scanner during his assessment", pos="50% 30%")),
        ("02", "Plan", "Your Fitness Report becomes your training priorities, nutrition targets and first milestones. Want the full health picture? The Baseline Assessment adds metabolic and hormonal markers where clinically appropriate, and gives you a Health Blueprint.", sample_fitness_report()),
        ("03", "Train", "Structured programming set to your level: exercise choice, volume, intensity and progression. Trainers coach technique, posture, breathing, weight selection and progressive overload. Choose Personal Training for a coach in every session.", plate("rider", "A member training on a Technogym bike", pos="60% 50%")),
        ("04", "Support", "Dietitians, doctors, health coaches and psychological support join when your goal needs them. Orb keeps the plan with you between sessions.", plate("as-vitals", "A coach recording a member’s readings", pos="50% 45%")),
        ("05", "Review", f"Regular reassessments and professional reviews show what’s working, where progress has slowed and what to change. How often? {tbc('reassessment frequency')}", plate("as-step", "A coach timing a member’s step test", pos="50% 55%")),
    ]
    rows = "".join(f'<div class="deep-row">{v}<div class="stack"><h2 class="d2"><span class="n">{n}</span>{t}</h2><p class="p">{d}</p></div></div>' for n, t, d, v in deep)
    team5 = [("Trainers", "Technique, load, progression"), ("Dietitians", "Food, culture, schedule"), ("Doctors", "Conditions and reports"),
             ("Health coaches", "Habits and consistency"), ("Psychological support", "When it is needed")]
    members = "".join(f'<li><h3 class="d3">{t}</h3><p class="p">{d}</p></li>' for t, d in team5)
    body = f'''<section class="phero"><div class="wrap phero-split"><div><h1 class="d1">Know what to do, why you’re doing it, and how it adds up.</h1>
      <p class="lead">At Cureocity, fitness starts with understanding you, not with a membership card. Here’s what happens from your first week.</p>
      <div class="row">{btn("Book your first session", "ink", open="trial")}{btn("See memberships", "line", href="/membership/", icon=None)}</div></div>
      {plate("bikes-row", "Technogym bikes on the cardio floor of the hub", cls="wide", eager=True)}</div></section>
    {sec(f'<div class="deep">{rows}</div>', "stone")}
    {sec(head("The people behind your plan.", None, "split") + f'<ol class="roles five">{members}</ol><p class="small mt">{tbc("names, photos and credentials")}</p>', id="team")}
    {sec(f'<div class="head split"><h2 class="d2">Food that fits your life.</h2><p class="lead">Your nutrition plan starts from what you already eat, your culture and your working day, then sets the targets your goal needs.</p></div>' + chips(["Calories", "Protein", "Macronutrients", "Meal timing", "Hydration", "Micronutrients", "Pre-workout", "Post-workout recovery"]), "night")}
    {sec(f'<div class="head split"><h2 class="d2">We plan around your limits.</h2><p class="lead">Tell us about past injuries, exercise limitations or health concerns. Your plan works around them. If something needs a physiotherapist or a doctor first, we’ll say so honestly.</p></div>')}
    {sec(orbstrip(), "stone tight")}
    {sec('<div class="head split" style="margin:0"><h2 class="d2">We check, then adjust.</h2><p class="lead">Progress is reviewed on more than weight: body composition, strength, endurance, mobility, consistency and energy.</p></div>')}
    {final_cta("Start with your Fitness Assessment.", btn("Join Membership", "white", open="join") + btn("Book your first session", "line-d", open="trial", icon=None))}'''
    page("how-it-works", "How it works · Cureocity Fitness Hub, Kochi", "Assess, plan, train, support, review: how Cureocity Fitness Hub in Panampilly Nagar, Kochi turns your Fitness Assessment into one plan with a team behind it.", body)


def assessments_page():
    body = f'''<section class="phero c"><div class="wrap"><h1 class="d1">Your starting point, measured.</h1>
      <p class="lead">Two assessments, two reports. Every member starts with the first. Go deeper with the second when your goal needs it.</p></div></section>
    {sec(f"""<div class="pair">
      <div class="hl"><h2 class="d3 arrow">Fitness Assessment {I("arrow")} Fitness Report</h2><p class="meta">Included in every membership</p>
        <h3 class="pair-h">What it covers</h3>{chips(["Body composition", "Skeletal muscle mass", "Body fat %", "Strength", "Endurance", "Mobility", "Posture", "Movement quality", "Training history", "Recovery"])}
        <h3 class="pair-h">Your Fitness Report</h3><p class="p">Your starting numbers, training priorities, nutrition targets and first milestones.</p>
        <p class="p"><b style="color:#fff;font-weight:500">Nothing to prepare, no tests.</b> It happens in your first week. {tbc("timing")}</p>
        <div class="row">{btn("See memberships", "white", href="/membership/")}</div></div>
      <div><h2 class="d3 arrow">Baseline Assessment {I("arrow")} Health Blueprint</h2><p class="meta">Part of Comprehensive · also on its own</p>
        <h3 class="pair-h">What it covers</h3><p class="p">Everything in the Fitness Assessment, plus:</p>{chips(["Metabolic health", "Nutritional status", "Sleep", "Stress", "Hormonal health", "Other markers*"])}
        <p class="small">*where clinically appropriate {tbc("exact markers")}</p>
        <h3 class="pair-h">Your Health Blueprint</h3><p class="p">Goals, training priorities, nutrition strategy, lifestyle recommendations and milestones, in one plan.</p>
        <div class="row">{btn("Book a Baseline Assessment", "ink", open="baseline")}</div></div></div>""", "stone")}
    {sec(head("What each report shows you", "Sample pages, for illustration. Your own report uses your numbers.", "split") + f'<div class="reports">{sample_fitness_report()}{sample_blueprint()}</div>', id="reports")}
    {sec(f'<div class="head split"><h2 class="d2">Who should book the Baseline Assessment</h2></div><ul class="who">' + "".join(f'<li>{I("check")}<span>{t}</span></li>' for t in ["Anyone working on weight loss or a lifestyle condition.", "Members who want to know their numbers for the long run.", f"People who train elsewhere and want a professional read. {tbc('can non-members book?')}"]) + "</ul>", "stone")}
    {sec(f"""<div class="head split"><h2 class="d2">Before you come</h2></div><p class="tbl-hint">Swipe sideways to compare</p><div class="tblw"><table class="tbl"><thead><tr><th></th><th>Fitness Assessment</th><th class="hl">Baseline Assessment</th></tr></thead><tbody>
      <tr><td>Duration</td><td>{tbc("time")}</td><td>{tbc("time")}</td></tr><tr><td>What to wear</td><td>Training clothes</td><td>Training clothes</td></tr>
      <tr><td>Fasting</td><td>No</td><td>{tbc("if blood tests")}</td></tr><tr><td>Price</td><td>Included in membership</td><td>{tbc("standalone price")}</td></tr></tbody></table></div>""")}
    {sec(head("Questions", None, "split") + faq([
        ("Do I need the Baseline Assessment to join?", "No. Every membership starts with the Fitness Assessment. The Baseline Assessment is there when your goal needs the deeper picture."),
        ("Can non-members book the Baseline Assessment?", tbc("to be confirmed")),
        ("Do you test blood at the hub?", tbc("or are outside lab reports reviewed?")),
        ("How often do you reassess?", tbc("reassessment frequency"))]), "stone")}
    {final_cta("Start with your starting point.", btn("See memberships", "white", href="/membership/") + btn("Book a Baseline Assessment", "line-d", open="baseline", icon=None))}'''
    page("assessments", "Fitness Assessment & Baseline Assessment · Cureocity Fitness Hub, Kochi", "Every membership at Cureocity Fitness Hub, Kochi starts with a Fitness Assessment and Fitness Report. Go deeper with the Baseline Assessment and your Health Blueprint.", body)


def membership_page():
    Y = f'<span class="y">{I("check")}<span class="sr">Included</span></span>'
    N = '<span class="no">—</span>'
    def q(t): return f'<span class="q">{t}</span>'
    rows = [("Strength, cardio &amp; functional training areas", Y, Y, Y), ("Fitness Assessment &amp; Fitness Report", Y, Y, Y),
            ("Baseline Assessment &amp; Health Blueprint", q("add-on?"), q("add-on?"), Y), ("Personalised training plan", Y, Y, q("to confirm")),
            ("Personalised nutrition plan", Y, q("to confirm"), Y), ("Orb support", Y, q("to confirm"), q("to confirm")),
            ("Technique guidance", q("floor guidance?"), Y, q("to confirm")), ("One-to-one training sessions", N, Y + q(" how many?"), N),
            ("Dedicated health coach", N, Y, Y), ("Doctor consultation", N, N, Y), ("Dietitian follow-ups", N, N, Y + q(" how many?")),
            ("Progress tracking", q("to confirm"), q("to confirm"), Y), ("Terms", "1 / 3 / 6 / 12 months", "12 months", "12 months")]
    tbl = '<p class="tbl-hint">Swipe sideways to compare</p><div class="tblw"><table class="tbl"><thead><tr><th>Included</th><th class="c hl">Membership</th><th class="c">Personal Training</th><th class="c">Comprehensive</th></tr></thead><tbody>' + \
        "".join(f'<tr><td>{r[0]}</td>' + "".join(f'<td class="c">{v}</td>' for v in r[1:]) + "</tr>" for r in rows) + "</tbody></table></div>"
    Q = [("q1", "Do you already train regularly?", ["Yes", "Getting back into it", "New to training"]),
         ("q2", "Do you want a coach with you in every session?", ["Yes", "Sometimes", "No, I prefer to train on my own"]),
         ("q3", "Is food or a health condition part of your goal?", ["Weight loss", "A health condition", "No, mainly training"])]
    pf = '<div class="pf"><form class="pf-q" id="pf">' + "".join(
        f'<fieldset><legend><i>{i + 1}/3</i>{l}</legend><div class="opts">' + "".join(f'<label class="opt"><input type="radio" name="{n}" value="{o}"><span>{o}</span></label>' for o in opts) + "</div></fieldset>"
        for i, (n, l, opts) in enumerate(Q)) + '</form><div class="pf-res" id="pfres" aria-live="polite"></div></div>'
    body = f'''<section class="phero c"><div class="wrap"><h1 class="d1">Choose how much support you want.</h1>
      <p class="lead">Every membership starts with an assessment and a plan. What changes is how many experts work on it with you.</p></div></section>
    {sec(f'<h2 class="sr">Plans and prices</h2>{pricing()}', "stone")}
    {sec(head("Compare plans", "What each plan includes. Items marked in rose are still to be confirmed.", "split") + tbl)}
    {sec(head("Not sure which one?", "Three questions. About 20 seconds.", "split") + pf, "stone")}
    {sec(head("Ways to start", None, "split") + f"""<div class="trio">
      <div class="hl"><h3 class="d3">Join Membership</h3><p class="meta">The easiest way in</p><p class="p">No tests or appointments to arrange first. Your Fitness Assessment and Fitness Report happen in your first week.</p><div class="row">{btn("Join Membership", "white", open="join")}</div></div>
      <div><h3 class="d3">Your first session · ₹500</h3><p class="p">Not sure yet? See the space, train with us once, and meet the team.</p><div class="row">{btn("Book your first session", "ink", open="trial")}</div></div>
      <div><h3 class="d3">Baseline Assessment</h3><p class="p">Your full health picture and Health Blueprint, bookable on its own. {tbc("price")}</p><div class="row">{btn("Book an assessment", "line", open="baseline")}</div></div></div>""")}
    {sec(f"""<div class="dash"><h2 class="d3">Joining privileges</h2><p class="p mt-s">Proposals only, not yet approved. {tbc("decide which, if any")}</p>
      <ul class="who mt">{"".join(f'<li>{I("check")}<span>{t}</span></li>' for t in ["Trial fee adjusted against the membership if you join within 7 days", "A complimentary reassessment at 90 days", "A partner’s trial session", "Couple or family membership"])}</ul></div>""", "stone")}
    {sec(head("Questions", None, "split") + faq([("Is GST included?", tbc("PT and Comprehensive include GST; Membership?")), ("Can I pause or freeze?", tbc("policy")), ("Can I upgrade from Membership to Personal Training later?", tbc("policy")), ("What is the cancellation and refund policy?", tbc("policy")), ("How many PT sessions a week?", tbc("number"))]))}
    {final_cta("Ready when you are.", btn("Join Membership", "white", open="join") + btn("Book your first session", "line-d", open="trial", icon=None) + btn("WhatsApp us", "line-d", wa_msg="Hi, I'd like help choosing the right membership."))}'''
    page("membership", "Membership & prices · Cureocity Fitness Hub, Kochi", "Membership from ₹7,000 a month, Personal Training from ₹82,500 a year and Comprehensive from ₹85,000 a year at Cureocity Fitness Hub, Panampilly Nagar, Kochi.", body,
         bar=dict(open_="join", label="Join Membership"))


def programmes_page():
    card = lambda h, t, d, s, a: f'<a class="goal" href="{h}">{img(s, a)}<div class="goal-b"><span class="go">{I("arrow")}</span><h3 class="d3">{t}</h3><p class="p">{d}</p></div></a>'
    body = f'''<section class="phero c"><div class="wrap"><h1 class="d1">Pick the goal closest to yours.</h1><p class="lead">Every programme starts with an assessment and uses the same team and the same plans.</p></div></section>
    {sec(f"""<h2 class="d3 progs-h">Train</h2><div class="progs goals">{card("/body-transformation/", "Body Transformation", "Build muscle on a plan made from your numbers.", "strength-floor", "Technogym strength machines on the hub floor")}{card("/strength-performance/", "Strength &amp; Performance", "Break a plateau. Strength, conditioning and performance.", "legpress", "The plate-loaded leg press at the hub")}</div>
      <h2 class="d3 progs-h">Specific goals</h2><div class="progs goals">{card("/weight-loss/", "Weight Loss", "Lose fat, keep muscle, with a dietitian and a trainer on one plan.", "bikes-glass", "Technogym bikes by the glass wall")}{card("/lifestyle-conditions/", "Lifestyle Conditions", "Diabetes, BP, cholesterol, PCOS / PCOD, thyroid or fatty liver.", "as-treadmill", "A coach watching a member’s treadmill test")}</div>""").replace('class="sec "', 'class="sec" style="padding-top:0"')}
    {final_cta("Not sure which fits?", btn("Book your first session", "white", open="trial") + btn("WhatsApp us", "line-d", wa_msg="Hi, I'm not sure which programme fits me. Can you help?"))}'''
    page("programmes", "Programmes · Cureocity Fitness Hub, Kochi", "Body Transformation, Strength & Performance, Weight Loss and Lifestyle Conditions programmes at Cureocity Fitness Hub, Panampilly Nagar, Kochi.", body)


def prog(slug, title, desc, c):
    T = TIERS[c["plan"]]
    cta_btn = lambda kind="ink": btn(c["ctaLabel"], kind, open=c["cta"])
    hero = f'''<section class="phero"><div class="wrap phero-split"><div><h1 class="d1">{c["h1"]}</h1><p class="lead">{c["sub"]}</p>
      <div class="row">{cta_btn()}{btn("WhatsApp us", "line", wa_msg=c["wa"])}</div>
      {f'<p class="mt" style="font-weight:500;max-width:52ch">{c["reassure"]}</p>' if c.get("reassure") else ""}{f'<div class="mt">{chips(c["chips"])}</div>' if c.get("chips") else ""}</div>
      {plate(c["img"], c["alt"], pos=c.get("pos"), eager=True)}</div></section>'''
    problem = sec(f'<div class="head split" style="margin:0"><h2 class="d2">{c["probH"]}</h2><p class="lead">{c["probB"]}</p></div>', "night")
    how = sec(head(c["howH"], None, "split") + '<div class="steps-v">' + "".join(f'<div><h3 class="d4">{t}</h3><p class="p">{d}</p></div>' for t, d in c["how"]) + "</div>")
    track = sec(head(c["trackH"], c.get("trackSub"), "split") + '<div class="track">' + "".join(f'<div><span style="display:block;width:24px;height:2px;background:var(--rose)"></span><b>{t}</b></div>' for t in c["track"]) + "</div>" + c.get("trackNote", ""), "stone")
    who = sec(head("Who it’s for", None, "split") + '<ul class="who">' + "".join(f'<li>{I("check")}<span>{w}</span></li>' for w in c["who"]) + "</ul>")
    plan_cta = btn(c["ctaLabel"], "ink", open=c["cta"], icon=None)
    plan = sec(f'''<div class="planbox"><div class="stack"><h2 class="d2">{c["planH"]}</h2>{f'<p class="lead">{c["planSub"]}</p>' if c.get("planSub") else ""}{f'<p class="p">{c["planAlt"]}</p>' if c.get("planAlt") else ""}</div>
      {tier(c["plan"], hl=True, cta=plan_cta)}</div>''', "stone")
    orbs = sec(orbstrip(), "tight")
    fq = sec(head("Questions", None, "split") + faq(c["faq"]), "stone")
    if c.get("form"):
        final = sec(f'''<div class="formsplit"><div class="stack"><h2 class="d2">{c["finalH"]}</h2><p class="lead">{c.get("finalSub", "")}</p><div class="row">{btn("Or WhatsApp us", "line", wa_msg=c["wa"])}</div></div>
          <div class="formcard" data-form-inline="{c["form"]}"><noscript><p class="p">Message us on WhatsApp: {walink(PHONE, c["wa"])}</p></noscript></div></div>''', id="book")
    else:
        final = final_cta(c["finalH"], cta_btn("white") + btn("WhatsApp us", "line-d", wa_msg=c["wa"]), src=c["img"])
    body = hero + problem + how + "".join(c.get("extra", [])) + track + who + plan + orbs + fq + final
    lp = c.get("lp")
    page(slug, title, desc, body, lp=lp, bar=dict(open_=c["cta"], label=c.get("barLabel", c["ctaLabel"]), msg=c["wa"]))


def programme_pages():
    prog("body-transformation", "Body Transformation programme · Cureocity Fitness Hub, Kochi",
         "Build muscle in Kochi on a plan made from your numbers: hypertrophy training, progressive overload and nutrition built on your body composition.", dict(
        h1="Build muscle on a plan made from your numbers.",
        sub="Hypertrophy training, progressive overload and nutrition built around your body composition, with a coach checking your form and your progress.",
        cta="trial", ctaLabel="Book your first session", barLabel="Book your first session", wa="Hi, I'm interested in Body Transformation at Cureocity Fitness Hub.",
        img="strength-floor", alt="Technogym strength machines on the hub floor, with the city outside", chips=["Fitness Report", "Progressive overload", "Nutrition targets"],
        probH="Why gains stall", probB="Random workouts, too little protein and no real progression. Most plateaus come from what nobody planned.",
        howH="How we programme", how=[("Assess", "Fitness Assessment: muscle mass, body fat, strength and movement."), ("Programme", "Hypertrophy and strength blocks with progressive overload."), ("Coach", "Technique, load selection and breathing."), ("Eat", "Energy intake, protein and meal timing."), ("Recover", "Recovery-focused sessions, so you can keep progressing.")],
        trackH="What we track", track=["Skeletal muscle mass", "Body fat %", "Strength numbers", "Consistency"],
        who=["You train regularly but your physique has stopped changing.", "You want to build muscle without guesswork.", "You are starting out and want it done properly."],
        plan="pt", planH="A coach in every session", planSub="Personal Training gets you there fastest.", planAlt="Training on your own? Membership, from ₹7,000 a month, includes your Fitness Report and training and nutrition plans.",
        faq=[("Do I need to be experienced?", "No. Your plan starts from your Fitness Assessment, wherever you are now."), ("How soon will I see changes?", "It depends on your starting point and consistency. We set milestones after your assessment and measure them."), ("Can I train on my own?", "Yes. Choose Membership and follow your plan, with trainers on the floor for guidance.")],
        finalH="Start with your numbers."))

    extra40 = sec(f'<div class="split rev">{plate("as-treadmill", "A coach watching a member’s treadmill test", pos="50% 45%")}<div class="stack"><h2 class="d2">Strength for the long run.</h2><p class="p">For members over 40: strength, mobility, cardiovascular capacity and balance, for healthy ageing and long-term independence.</p></div></div>')
    prog("strength-performance", "Strength & Performance training · Cureocity Fitness Hub, Kochi",
         "For experienced lifters and athletes in Kochi: we assess strength, mobility and movement quality, then programme strength, conditioning and performance.", dict(
        h1="Stuck at the same numbers? Let’s find out why.",
        sub="For experienced lifters and athletes. We assess strength, mobility and movement quality, then programme the next level of strength, conditioning and performance.",
        cta="trial", ctaLabel="Book your first session", barLabel="Book your first session", wa="Hi, I'm interested in Strength & Performance training at Cureocity Fitness Hub.",
        img="legpress", alt="The plate-loaded leg press at the hub", chips=["Movement quality", "Strength", "Conditioning"], pos="45% 50%",
        probH="The plateau problem", probB="When you’ve trained for years, more effort stops working. The answer is usually in what’s limiting you: mobility, movement quality, recovery or programming.",
        howH="How we programme", how=[("Assess", "Strength, endurance, mobility, posture, movement quality and recovery capacity."), ("Build strength", "Strength development with planned progression."), ("Condition", "Athletic conditioning for your sport."), ("Stabilise", "Stability and balance work."), ("Recover", "Recovery-focused sessions and regular reviews.")],
        extra=[extra40], trackH="What we track", track=["Strength numbers", "Endurance", "Mobility", "Movement quality", "Consistency"],
        who=["Experienced lifters at a plateau.", "Athletes who need conditioning, not a bodybuilding split.", "Members over 40 who want to stay strong and mobile."],
        plan="pt", planH="Built for one-⁠to-⁠one coaching", planSub="Personal Training: a coach in every session.",
        faq=[("Do you train athletes for specific sports?", "Yes: athletic conditioning built around your sport."), ("I train elsewhere. Can I just get assessed?", f"You can book a Baseline Assessment on its own. {tbc('can non-members book?')}")],
        finalH="Find out what is holding you back."))

    prog("weight-loss", "Weight-loss programme in Kochi · Cureocity Fitness Hub",
         "A weight-loss programme in Panampilly Nagar, Kochi built on your body composition, your food and your week, with a dietitian, a trainer and Orb on one plan.", dict(
        lp=dict(note="Weight-loss programme · Panampilly Nagar, Kochi", cta="Book a consultation", open="wl", wa="Hi, I'm interested in the weight-loss programme. Can we talk?"),
        h1="Lose the fat. Keep the muscle. Keep the result.",
        sub="A weight-loss programme built on your body composition, your food and your week, with a dietitian, a trainer and Orb working from the same plan.",
        cta="wl", ctaLabel="Book a weight-⁠loss consultation", barLabel="Book a consultation", wa="Hi, I'm interested in the weight-loss programme. Can we talk?",
        img="bikes-glass", alt="Technogym bikes by the glass wall of the hub", chips=["Body-composition tracking", "Dietitian follow-ups", "Doctor consultation"],
        probH="If the weight came back, the plan was the problem.", probB="Crash diets cut calories and muscle together. The scale drops, your energy drops with it, and the weight returns. We plan for fat loss you can live with: sustainable calorie management, enough protein, strength training that protects muscle, and habits that survive a busy week.",
        howH="How the programme works", how=[("Find your real starting point", "A Baseline Assessment, a doctor consultation and relevant markers where clinically appropriate. The results become your Health Blueprint."), ("Food that fits your life", "Your dietitian builds the plan from what you already eat at home, your culture, your schedule and your preferences."), ("Train to keep your muscle", "Strength and conditioning planned for fat loss with muscle preservation."), ("Stay on track every day", "Send a meal photo to Orb on WhatsApp. Your health coach checks in when the week slips."), ("Review what’s working", "Reassessments track fat lost and muscle kept, not just kilos.")],
        trackH="We count more than kilos.", track=["Body fat %", "Muscle mass", "Strength", "Energy", "Consistency", "Nutrition adherence"],
        who=["You’ve tried diets and the results didn’t stay.", "You want to lose fat without losing strength.", "You work long hours, travel, or eat out often.", 'You have PCOS / PCOD, thyroid or another condition alongside. <a href="/lifestyle-conditions/">Lifestyle Conditions →</a>'],
        plan="comp", planH="The plan we recommend for weight loss", planAlt="Prefer to start lighter? Membership, from ₹7,000 a month, includes a Fitness Assessment and Fitness Report, training and nutrition plans, and Orb support.",
        faq=[("How much will I lose, and how fast?", "That depends on your starting point, your health and your consistency. After the assessment we set realistic milestones and track them with you. We don’t promise kilos by a date."), ("Will I have to give up the food I like?", "No. Your plan starts from the food you already eat and adjusts portions, balance and timing."), ("Will I lose muscle?", "Protecting muscle is the point of the strength work and the protein targets, and we measure it at every reassessment."), ("I have PCOS / PCOD or a thyroid condition.", 'Then your plan starts with a doctor consultation. See <a href="/lifestyle-conditions/">Training with a lifestyle condition</a>.'), ("I travel a lot.", "Orb keeps your plan and meal logging with you, and your coach follows up remotely.")],
        finalH="Start from your real starting point.", finalSub="Tell us a little about you. We’ll reply on WhatsApp.", form="wl"))

    conds = sec(f'''<div class="head split"><h2 class="d2">Conditions we work with</h2>{chips(["Diabetes &amp; prediabetes", "High blood pressure", "High cholesterol", "PCOS / PCOD", "Thyroid conditions", "Fatty liver", "Combinations of these"])}</div>
      <div class="honest">{I("info")}<p><b style="font-weight:500">Need physiotherapy, cardiac rehabilitation or care after surgery?</b> Tell us. We’ll be honest about whether we’re the right place, and help you find the right specialist first.</p></div>''', "stone")
    prog("lifestyle-conditions", "Training with diabetes, BP, thyroid or PCOS / PCOD in Kochi · Cureocity",
         "For people in Kochi managing diabetes, BP, cholesterol, PCOS / PCOD, thyroid or fatty liver: a doctor consultation, a dietitian and trainers working from the same picture of your health.", dict(
        lp=dict(note="Health-first training · Panampilly Nagar, Kochi", cta="Book a consultation", open="lc", wa="Hi, I'm managing a health condition and want to start training safely. Can we talk?"),
        h1="Diabetes, BP, thyroid? Train with a team that reads your reports.",
        sub="For people managing diabetes, blood pressure, cholesterol, PCOS / PCOD, thyroid or fatty liver, often more than one at once. A doctor consultation, a dietitian and trainers who work from the same picture of your health.",
        reassure="We work alongside your own doctor. We don’t replace your treatment or change your medication.",
        cta="lc", ctaLabel="Book a health-⁠first consultation", barLabel="Book a consultation", wa="Hi, I'm managing a health condition and want to start training safely. Can we talk?",
        img="as-bp", alt="A coach checking a member’s blood pressure", pos="50% 50%",
        probH="Most gyms train the body. Few look at the reports.", probB="With diabetes, high BP or a thyroid condition, generic workouts and diet charts leave you unsure what is safe, what helps and what to avoid. With two or three conditions at once, advice from different places rarely adds up. Here, your training, food and health are planned together by one team.",
        howH="How it works", how=[("Doctor consultation first", "Your history, current medication and recent reports."), ("A Baseline Assessment", "Body composition, strength, mobility and relevant metabolic markers where clinically appropriate."), ("One plan across conditions", "Your Health Blueprint brings training, nutrition and lifestyle into one set of priorities."), ("Training at the right intensity", "Exercise choice, intensity and progression set to your health. We plan around old injuries."), ("Food planned around your health", "A dietitian plan and regular follow-ups."), ("Support between visits", "A health coach for habits, and Orb to keep workouts, meals and reports in one place."), ("Reviewed regularly", "Reassessments and professional reviews show what’s working.")],
        extra=[conds], trackH="What we track", track=["Strength", "Body composition", "Energy", "Consistency", "Nutrition adherence"],
        trackNote=f'<p class="small mt">Health markers are reviewed with the doctor where relevant. {tbc("tests at the hub, or outside reports?")}</p>',
        who=["You manage one or more lifestyle conditions.", "You want to exercise but are not sure what is safe.", "You want training, food and health advice that adds up."],
        plan="comp", planH="Recommended: Comprehensive", planSub=f"Doctor, dietitian, coach and trainers in one plan. {tbc('required for members on medication?')}",
        faq=[("Is it safe for me to exercise?", "For most people, the right kind of exercise is part of managing these conditions, but “right” depends on you. That’s why we start with a doctor consultation and set intensity from there."), ("Will you change my medication?", "No. Medication decisions stay with your treating doctor. With your permission, we can share your progress with them."), ("I have more than one condition.", "That’s common, and it’s what this programme is built for: one plan, one team."), ("What should I bring?", f"Your recent reports and your current prescription. {tbc('further tests?')}"), ("Can I just train on my own?", "You can join on Membership, but with a health condition we recommend the doctor and dietitian support that comes with Comprehensive.")],
        finalH="Start with a conversation, not a workout.", finalSub="A few details help us prepare. Health details are only used to contact you about your enquiry.", form="lc"))


def hub_page():
    tourvid = ('<div class="tourvid"><video controls playsinline preload="none" poster="/assets/img/hero-poster.webp" src="/assets/video/hero-1080.mp4" aria-label="A short film around the hub floor"></video></div>'
               f'<p class="mt">{link("Watch member stories", "/#stories")}</p>')
    zones = [("strength-floor", "Strength &amp; resistance", "Free weights and resistance training.", None), ("cardio-deck", "Cardio &amp; conditioning", "Warm-ups and longer cardio sessions.", None),
             ("airbike", "Functional training", "Movement-based work in your plan.", "40% 50%"), ("as-flex", "Mobility &amp; flexibility", "Mobility, stretching and recovery sessions.", "50% 60%")]
    body = f'''<section class="phero-photo" data-dark-hero>{film("bg", eager=True)}
      <div class="wrap"><h1 class="d1">Inside the hub</h1><p class="lead">Contemporary spaces, laid out around how you actually train.</p><div class="row">{btn("Book your first session", "white", open="trial")}{btn("Get directions", "line-d", href=MAPS, ext=True, icon="out")}</div></div></section>
    {sec(head("Four zones", None, "split") + '<div class="zones">' + "".join(f'<div class="zone">{plate(s, t.replace("&amp;", "and"), pos=p)}<h3 class="d4">{t}</h3><p class="p">{d}</p></div>' for s, t, d, p in zones) + "</div>")}
    {sec(head("Take the tour", "Fifteen seconds around the floor, then hear it from the people who train here.", "split") + tourvid, "stone")}
    {sec(head("Amenities", None, "split") + chips(["Parking", "Showers", "Lockers", "Changing rooms", "Steam / sauna", "Recovery tools", "Female trainers"], dashed=True) + f'<p class="mt">{tbc("confirm each amenity")}</p>')}
    {sec(f"""<div class="pair"><div><h2 class="d3">Hours</h2><div class="facts" style="margin-top:8px"><div>{I("clock")}<span><b>{HOURS}</b>Closed on Sunday {tbc("final hours")}</span></div></div></div>
      <div><h2 class="d3">Getting here</h2><div class="facts" style="margin-top:8px"><div>{I("pin")}<span><b>Door 56, RCC Building</b>G-355, Panampilly Nagar, Kochi 682036</span></div></div><p>{link("Directions", "/visit/")}</p></div></div>""", "stone")}
    {final_cta("See it at your usual training time.", btn("Book your first session", "white", open="trial") + btn("WhatsApp us", "line-d", wa_msg="Hi, I'd like to visit the hub. What times are available?"))}'''
    page("the-hub", "The Hub · Panampilly Nagar, Kochi · Cureocity Fitness Hub", "Inside Cureocity Fitness Hub in Panampilly Nagar, Kochi: strength, cardio, functional and mobility zones. Open Monday to Saturday, 6 am – 9 pm.", body, mode="dark")


def orb_page():
    uses = [("cal", "Today’s plan", "See the workout for today."), ("log", "Workout log", "Record what you actually did."), ("cam", "Meal photo", "Send a photo of your meal."),
            ("bell", "Follow-ups", "A nudge when the week slips."), ("trend", "Progress", "Look back with your coach.")]
    body = f'''<section class="phero"><div class="wrap phero-split"><div><h1 class="d1">Your coach, between sessions.</h1>
      <p class="lead">Orb, Cureocity’s personal AI coach, keeps your plan with you at home, at work and when you travel.</p>
      <div class="row">{btn("Visit the Orb website", "ink", href=ORB_SITE, ext=True, icon="out")}{btn("See memberships", "line", href="/membership/", icon=None)}</div></div>{orb_stage(eager=True)}</div></section>
    {sec(head("What members use it for", None, "split") + '<div class="track">' + "".join(f'<div>{I(i)}<div class="stack" style="gap:6px"><b>{t}</b><p class="p" style="font-size:15px">{d}</p></div></div>' for i, t, d in uses) + "</div>", "stone")}
    {sec(f"""<div class="pair"><div><h2 class="d3">On WhatsApp</h2><p class="p">Chat, send a voice note or a meal photo.</p><img src="/assets/img/phone-whatsapp.webp" alt="Orb on WhatsApp" loading="lazy" style="width:62%;margin:12px auto 0;filter:drop-shadow(0 30px 40px rgba(14,14,16,.22))"></div>
      <div><h2 class="d3">In the app</h2><p class="p">Your plan, logs and progress. {tbc("Android only?")}</p><img src="/assets/img/phone-app-chat.webp" alt="The Orb app" loading="lazy" style="width:62%;margin:12px auto 0;filter:drop-shadow(0 30px 40px rgba(14,14,16,.22))"></div></div>""")}
    {final_cta("Orb comes with every membership.", btn("See memberships", "white", href="/membership/") + btn("Book your first session", "line-d", open="trial", icon=None), src="hero-man")}'''
    page("orb", "Orb, your AI coach between sessions · Cureocity Fitness Hub", "Orb, Cureocity’s personal AI coach, keeps your plan, workout log and meal photos with you on WhatsApp and the app. Included with every membership.", body)


def visit_page():
    body = f'''<section class="phero" style="padding-bottom:var(--sec)"><div class="wrap">{visit_block(h="Visit the hub", tag="h1", cls="d1")}</div></section>
    {sec(f"""<div class="formsplit"><div class="stack"><h2 class="d2">Book a visit or a trial</h2><p class="lead">Booking for a parent, or messaging from abroad? Give your preferred time in India.</p></div>
      <div class="formcard" data-form-inline="visit"><noscript><p class="p">Message us on WhatsApp: {walink(PHONE)}</p></noscript></div></div>""", "stone")}'''
    page("visit", "Visit · Door 56, RCC Building, Panampilly Nagar, Kochi · Cureocity Fitness Hub", "Cureocity Fitness Hub, Door 56, RCC Building, G-355, Panampilly Nagar, Kochi 682036. Open Monday to Saturday, 6 am – 9 pm. Call or WhatsApp +91 89218 46821.", body,
         bar=dict(open_="visit", label="Book a visit", msg="Hi, I'd like to visit the hub. What times are available?"))


def faq_page():
    groups = [
        ("Membership &amp; prices", [("What does a membership include?", "Access to the training areas, a Fitness Assessment with your Fitness Report, training and nutrition plans, and Orb support."), ("Can I try it first?", "Yes. A trial session is ₹500."), ("Is GST included?", tbc("Membership GST"))]),
        ("Assessments", [("What is the difference between the Fitness Assessment and the Baseline Assessment?", "The Fitness Assessment comes with every membership and gives you a Fitness Report. The Baseline Assessment goes deeper, with metabolic and hormonal markers where clinically appropriate, and gives you a Health Blueprint.")]),
        ("Programmes &amp; health", [("I have a health condition. Can I train here?", 'For lifestyle conditions, yes. See <a href="/lifestyle-conditions/">Lifestyle Conditions</a>.'), ("Do you offer physiotherapy or rehab?", "No. If you need it, we’ll help you find the right specialist first.")]),
        ("Orb &amp; training away from the hub", [("What if I travel or miss a session?", "Orb keeps your plan with you on WhatsApp and the app, so you can train wherever you are and log it."), ("I’m not in Kochi. Can I still work with you?", "Yes, with Orb, your AI health coach on WhatsApp and the app.")]),
        ("Visiting", [("When are you open?", "Monday to Saturday, 6 am – 9 pm. Closed on Sunday."), ("Where do I park?", tbc("parking"))]),
    ]
    body = f'''<section class="phero"><div class="wrap"><h1 class="d1">Questions</h1><p class="lead">Can’t find yours? {walink("Ask us on WhatsApp", "Hi, I have a question about Cureocity Fitness Hub.")}.</p></div></section>
    {sec("".join(f'<div class="faq-group"><h2 class="d3">{g}</h2>{faq(items)}</div>' for g, items in groups)).replace('class="sec "', 'class="sec" style="padding-top:0"')}
    {final_cta("Start by knowing where you stand.", btn("Book your first session", "white", open="trial") + btn("WhatsApp us", "line-d", wa_msg=WA_DEFAULT))}'''
    page("faq", "FAQ · Cureocity Fitness Hub, Kochi", "Answers about membership, prices, assessments, lifestyle conditions, Orb and visiting Cureocity Fitness Hub in Panampilly Nagar, Kochi.", body)


def thanks_page():
    body = f'''<section class="phero c" data-thanks><div class="wrap"><h1 class="d1">Thanks<span data-thanks-name></span>.</h1>
      <p class="lead">We’ll message you on WhatsApp during opening hours to confirm your <span data-thanks-what>trial session</span>. {tbc("reply time")}</p>
      <div class="row"><a class="btn btn-ink btn-wa" data-thanks-wa href="{e(wa())}" target="_blank" rel="noopener">{I("wa")}WhatsApp us now</a>{btn("Get directions", "line", href=MAPS, ext=True, icon="out")}{link("Back to home", "/", quiet=True)}</div></div></section>
    {sec(f"""<h2 class="d3" style="margin-bottom:24px">What happens next</h2><div class="next3">
      <div><h3 class="d4"><span class="n">1</span>We message you</h3><p class="p">Two time slots on WhatsApp, and a reminder the day before.</p></div>
      <div><h3 class="d4"><span class="n">2</span>You visit</h3><p class="p">A tour, a session with a coach, and a quick look at what the Fitness Assessment measures.</p></div>
      <div><h3 class="d4"><span class="n">3</span>You decide</h3><p class="p">We suggest one plan, with the price and what is included.</p></div></div>
      <div class="honest mt-l">{I("info")}<p><b style="font-weight:500">What to bring:</b> <span data-bring>training clothes and a water bottle.</span></p></div>""", "stone")}'''
    page("thanks", "Request received · Cureocity Fitness Hub", "Thanks for your request. We’ll message you on WhatsApp to confirm.", body, noindex=True)


if __name__ == "__main__":
    page("", "Cureocity Fitness Hub · Assessment-first fitness in Panampilly Nagar, Kochi",
         "Kochi’s assessment-first fitness hub in Panampilly Nagar. A Fitness Assessment, a plan from your Fitness Report, trainers, dietitians and doctors, and Orb between visits. Trial session ₹500.",
         home(), mode="dark")
    how_page(); assessments_page(); membership_page(); programmes_page(); programme_pages()
    hub_page(); orb_page(); visit_page(); faq_page(); thanks_page()
