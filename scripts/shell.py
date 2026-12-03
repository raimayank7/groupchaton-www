"""Shared HTML shell functions for www.groupchaton.com sub-pages."""

BRAND         = "https://assets.groupchaton.com/assets/brand"
CANONICAL_BASE = "https://www.groupchaton.com"
FONTS_URL     = ("https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans"
                 ":wght@400;500;600;700&display=swap")

# Plain string — contains CSS braces, must NOT be embedded inside an f-string
PAGE_CSS = """\
:root{--gco:#5FB34C;--gco-dk:#469036;--bg:#fafafa;--sf:#fff;--tx:#111;--tx2:#555;\
--bd:rgba(0,0,0,.09);--bd2:rgba(0,0,0,.16);--sf2:rgba(0,0,0,.04);\
--r:10px;--sans:'Plus Jakarta Sans',system-ui,sans-serif}
@media(prefers-color-scheme:dark){:root:not([data-theme="light"]){\
--bg:#111;--sf:#181818;--tx:#f0f0f0;--tx2:#8a8a8a;\
--bd:rgba(255,255,255,.08);--bd2:rgba(255,255,255,.18);--sf2:rgba(255,255,255,.06)}}
:root[data-theme="dark"]{--bg:#111;--sf:#181818;--tx:#f0f0f0;--tx2:#8a8a8a;\
--bd:rgba(255,255,255,.08);--bd2:rgba(255,255,255,.18);--sf2:rgba(255,255,255,.06)}
*,*::before,*::after{box-sizing:border-box;margin:0;padding:0}
body{font-family:var(--sans);background:var(--bg);color:var(--tx);line-height:1.75;padding:0}
a{color:var(--gco);text-decoration:none}a:hover{text-decoration:underline}
header{position:sticky;top:0;z-index:200;background:var(--sf);border-bottom:1px solid var(--bd)}
.hdr-in{max-width:1120px;margin:0 auto;padding:0 24px;display:flex;align-items:center;\
justify-content:space-between;height:62px;gap:12px}
.logo{display:flex;align-items:center}
.logo img{height:44px;width:auto}
@media(max-width:480px){.logo img{height:36px}}
.logo .dk{display:none}
[data-theme="dark"] .logo .dk{display:block}[data-theme="dark"] .logo .lt{display:none}
@media(prefers-color-scheme:dark){\
:root:not([data-theme="light"]) .logo .dk{display:block}\
:root:not([data-theme="light"]) .logo .lt{display:none}}
.hdr-nav{display:flex;align-items:center;gap:5px}
.hdr-nav a{font-size:.78rem;font-weight:700;padding:5px 11px;border-radius:20px;\
background:rgba(var(--c),.1);color:rgb(var(--c));border:1px solid rgba(var(--c),.22);\
transition:background .18s,border-color .18s,transform .18s;white-space:nowrap}
.hdr-nav a:hover{background:rgba(var(--c),.2);border-color:rgba(var(--c),.4);\
transform:translateY(-1px);text-decoration:none}
#tbtn{width:36px;height:36px;display:flex;align-items:center;justify-content:center;\
border-radius:8px;border:1px solid var(--bd2);background:transparent;cursor:pointer;\
color:var(--tx2);transition:color .18s,background .18s,border-color .18s;flex-shrink:0}
#tbtn:hover{color:var(--tx);background:var(--sf2)}
@media(max-width:680px){.hdr-nav{display:none}}\
footer .copy{margin:14px 0 4px}footer .cred{margin:0}\
:root[data-theme="light"] .wrap a{color:#2c7a34}\
@media(prefers-color-scheme:light){:root:not([data-theme="dark"]) .wrap a{color:#2c7a34}}\
:root[data-theme="light"] .hdr-nav a{color:color-mix(in srgb,rgb(var(--c)) 50%,#000)}\
:root:not([data-theme="light"]) .hdr-nav a{color:color-mix(in srgb,rgb(var(--c)) 55%,#fff)}\
@media(prefers-color-scheme:light){:root:not([data-theme="dark"]) .hdr-nav a{color:color-mix(in srgb,rgb(var(--c)) 50%,#000)}}
.wrap{max-width:760px;margin:0 auto;padding:48px 24px 80px}
h1{font-size:1.9rem;font-weight:800;margin-bottom:8px}
.updated{font-size:.85rem;color:var(--tx2);margin-bottom:40px}
h2{font-size:1.1rem;font-weight:700;margin:36px 0 10px}
p,li{font-size:.95rem;color:var(--tx2);margin-bottom:12px}
ul{padding-left:20px}li{margin-bottom:6px}
footer{text-align:center;padding:24px;font-size:.8rem;color:var(--tx2);\
border-top:1px solid var(--bd)}
footer a{color:var(--tx2)}footer a:hover{color:var(--gco)}.soc{display:flex;flex-wrap:wrap;justify-content:center;align-items:center;gap:10px;margin-top:12px}.soc b{margin-right:4px;color:var(--tx2)}.soc a.si{display:inline-flex;align-items:center;justify-content:center;width:44px;height:44px;border-radius:50%;border:1px solid rgba(128,128,128,.45);color:var(--tx2);text-decoration:none;transition:background .15s,color .15s,transform .15s}.soc a.si svg{width:20px;height:20px;fill:currentColor}.soc a.si:hover,.soc a.si:focus-visible{color:#fff;border-color:transparent;transform:translateY(-2px)}.soc a.si.fb:hover,.soc a.si.fb:focus-visible{background:#1877f2}.soc a.si.x:hover,.soc a.si.x:focus-visible{background:#111}.soc a.si.yt:hover,.soc a.si.yt:focus-visible{background:#f00}"""

THEME_SCRIPT = (
    "<script>(function(){"
    "var h=document.documentElement;"
    "function applyT(t){"
    "if(t)h.setAttribute('data-theme',t);else h.removeAttribute('data-theme');"
    "var dk=t==='dark'||(!t&&window.matchMedia&&window.matchMedia('(prefers-color-scheme:dark)').matches);"
    "var sun=document.getElementById('i-sun'),moon=document.getElementById('i-moon');"
    "if(sun)sun.style.display=dk?'none':'';"
    "if(moon)moon.style.display=dk?'':'none';"
    "}"
    "applyT(localStorage.getItem('gco-theme'));"
    "document.addEventListener('DOMContentLoaded',function(){"
    "applyT(localStorage.getItem('gco-theme'));"
    "var btn=document.getElementById('tbtn');"
    "if(btn)btn.addEventListener('click',function(){"
    "var cur=h.getAttribute('data-theme');"
    "var dk=cur==='dark'||(!cur&&window.matchMedia&&window.matchMedia('(prefers-color-scheme:dark)').matches);"
    "var n=dk?'light':'dark';"
    "applyT(n);localStorage.setItem('gco-theme',n);"
    "});"
    "});"
    "})();</script>"
)

_SUN_SVG = ('<svg id="i-sun" viewBox="0 0 24 24" width="17" height="17" stroke="currentColor"'
            ' fill="none" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">'
            '<circle cx="12" cy="12" r="5"/>'
            '<line x1="12" y1="1" x2="12" y2="3"/><line x1="12" y1="21" x2="12" y2="23"/>'
            '<line x1="4.22" y1="4.22" x2="5.64" y2="5.64"/>'
            '<line x1="18.36" y1="18.36" x2="19.78" y2="19.78"/>'
            '<line x1="1" y1="12" x2="3" y2="12"/><line x1="21" y1="12" x2="23" y2="12"/>'
            '<line x1="4.22" y1="19.78" x2="5.64" y2="18.36"/>'
            '<line x1="18.36" y1="5.64" x2="19.78" y2="4.22"/></svg>')
_MOON_SVG = ('<svg id="i-moon" viewBox="0 0 24 24" width="17" height="17" stroke="currentColor"'
             ' fill="none" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">'
             '<path d="M21 12.79A9 9 0 1 1 11.21 3 7 7 0 0 0 21 12.79z"/></svg>')

PAGE_HEADER_HTML = (
    "<header>\n"
    '  <div class="hdr-in">\n'
    '    <a href="/" class="logo" aria-label="GroupChatOn home">\n'
    f'      <img src="{BRAND}/gsc-light.png" alt="GroupChatOn" height="44" class="lt">\n'
    f'      <img src="{BRAND}/gsc-dark.png" alt="" height="44" class="dk">\n'
    "    </a>\n"
    '    <nav class="hdr-nav" aria-label="Services">\n'
    '      <a href="https://infinity.groupchaton.com/" style="--c:160,76,179">∞ Infinity</a>\n'
    '      <a href="https://novel.groupchaton.com/" style="--c:95,179,76">\U0001f4d6 Novels</a>\n'
    '      <a href="https://share.groupchaton.com/" style="--c:37,211,102">\U0001f517 Share</a>\n'
    '      <a href="https://help.groupchaton.com/" style="--c:13,148,136">❓ Help</a>\n'
    '      <a href="https://toolkit.groupchaton.com/" style="--c:37,99,235">\U0001f5c2 Toolkit</a>\n'
    '      <a href="https://send.groupchaton.com/" style="--c:234,88,12">\U0001f4e4 Send</a>\n'
    "    </nav>\n"
    '    <button id="tbtn" aria-label="Toggle light/dark theme">\n'
    f'      {_SUN_SVG}\n'
    f'      {_MOON_SVG}\n'
    "    </button>\n"
    "  </div>\n"
    "</header>"
)

_FOOTER_ENTRIES = [
    ("home",        "/",                          "GroupChatOn"),
    ("privacy",     "/p/privacy-policy.html",     "Privacy Policy"),
    ("terms",       "/p/terms-of-use.html",       "Terms of Use"),
    ("disclaimer",  "/p/disclaimer.html",         "Disclaimer"),
    ("contact",     "/p/contact-us.html",         "Contact"),
    ("about",       "/p/about-us.html",           "About us"),
]


_SOCIAL = [
    ("Facebook", "fb", "Facebook", "https://www.facebook.com/groupchaton",
     "M14 8h3V4h-3a4 4 0 0 0-4 4v2H7v4h3v8h4v-8h3l1-4h-4V8z"),
    ("X", "x", "X (Twitter)", "https://www.x.com/groupchaton",
     "M18.244 2.25h3.308l-7.227 8.26 8.502 11.24H16.17l-5.214-6.817L4.99 21.75H1.68l7.73-8.835L1.254 2.25H8.08l4.713 6.231zm-1.161 17.52h1.833L7.084 4.126H5.117z"),
    ("YouTube", "yt", "YouTube channel BingeNovels", "https://www.youtube.com/@BingeNovels",
     "M23.5 6.2a3 3 0 0 0-2.1-2.1C19.5 3.6 12 3.6 12 3.6s-7.5 0-9.4.5A3 3 0 0 0 .5 6.2C0 8.1 0 12 0 12s0 3.9.5 5.8a3 3 0 0 0 2.1 2.1c1.9.5 9.4.5 9.4.5s7.5 0 9.4-.5a3 3 0 0 0 2.1-2.1c.5-1.9.5-5.8.5-5.8s0-3.9-.5-5.8zM9.6 15.6V8.4l6.2 3.6z"),
]


def page_footer(omit=""):
    """Return <footer> HTML, omitting the link whose key == omit."""
    links = [
        f'<a href="{href}">{label}</a>'
        for key, href, label in _FOOTER_ENTRIES
        if key != omit
    ]
    sep = " &nbsp;·&nbsp;\n  "
    soc = " ".join(
        f'<a class="si {k}" href="{h}" rel="noopener" target="_blank" aria-label="{lab}" title="{lab}">'
        f'<svg aria-hidden="true" viewBox="0 0 24 24"><path d="{d}"/></svg></a>'
        for n, k, lab, h, d in _SOCIAL
    )
    return (f"<footer>\n  {sep.join(links)}\n  <div class=\"soc\"><b>Follow us</b> {soc}</div>\n"
            "  <p class=\"copy\">&copy; <span data-year></span> GroupChatOn. All rights reserved.</p>\n"
            "  <p class=\"cred\"><span data-ns-credit></span></p>\n</footer>\n"
            "<script>document.querySelectorAll('[data-year]').forEach(function(n){n.textContent=new Date().getFullYear()})</script>\n"
            "<script defer src=\"https://assets.niveshsahayak.in/assets/credit.js\"></script>")


def page_shell(title, desc, canonical, extra_css="", body="",
               omit_footer="", extra_script=""):
    """Render a complete sub-page HTML document."""
    css    = PAGE_CSS + ("\n" + extra_css if extra_css else "")
    footer = page_footer(omit_footer)
    # Build as string concatenation so CSS braces never enter an f-string
    return (
        "<!DOCTYPE html>\n"
        '<html lang="en">\n'
        "<head>\n"
        '<meta charset="UTF-8">\n'
        '<meta name="viewport" content="width=device-width,initial-scale=1">\n'
        f"<title>{title}</title>\n"
        f'<meta name="description" content="{desc}">\n'
        f'<link rel="canonical" href="{CANONICAL_BASE}{canonical}">\n'
        f'<meta property="og:title" content="{title}"><meta property="og:description" content="{desc}">\n'
        f'<meta property="og:url" content="{CANONICAL_BASE}{canonical}"><meta property="og:type" content="website">\n'
        '<meta property="og:image" content="https://assets.groupchaton.com/assets/brand/share-card.png">\n'
        '<link rel="apple-touch-icon" href="https://assets.groupchaton.com/assets/brand/apple-touch-icon.png">\n'
        f'<link rel="icon" type="image/png" href="{BRAND}/favicon.png">\n'
        '<link rel="preconnect" href="https://fonts.googleapis.com">\n'
        f'<link rel="stylesheet" href="{FONTS_URL}">\n'
        "<style>\n" + css + "\n</style>\n"
        "</head>\n"
        "<body>\n"
        + THEME_SCRIPT + "\n"
        + PAGE_HEADER_HTML + "\n"
        + body + "\n"
        + footer + "\n"
        + (extra_script + "\n" if extra_script else "")
        + "</body>\n"
        "</html>"
    )
