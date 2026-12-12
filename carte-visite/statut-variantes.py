"""Génère 3 variantes de statut WhatsApp (1080 x 1920) : statut-1-creme, statut-2-soleil, statut-3-nuit."""
import pathlib
HERE = pathlib.Path(__file__).parent
FONTS = "".join(f"@font-face {{ font-family: Montserrat; font-weight: {w}; src: url(fonts/montserrat-latin-{w}-normal.woff2); }}\n" for w in (500, 600, 700, 800, 900))
WA = '<svg viewBox="0 0 24 24"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm5.3 14.1c-.2.6-1.3 1.2-1.8 1.2-.5.1-1 .2-3.3-.7-2.8-1.1-4.5-3.9-4.7-4.1-.1-.2-1.1-1.5-1.1-2.8s.7-2 1-2.3c.2-.3.5-.3.7-.3h.5c.2 0 .4 0 .6.5l.8 2c.1.2.1.3 0 .5l-.4.6-.3.4c-.1.1-.3.3-.1.6.2.3.8 1.3 1.7 2.1 1.2 1 2.1 1.3 2.4 1.5.3.1.5.1.6-.1l.9-1.1c.2-.3.4-.2.6-.1l1.9.9c.3.1.5.2.5.3.1.1.1.6-.1 1.2z"/></svg>'
BASE = """* { margin: 0; padding: 0; box-sizing: border-box; }
body { width: 1080px; height: 1920px; font-family: Montserrat, sans-serif; overflow: hidden; position: relative;
  display: flex; flex-direction: column; align-items: center; justify-content: center; }
img.card { width: 920px; border-radius: 26px; display: block; }
.kicker { font-weight: 800; letter-spacing: .28em; font-size: 26px; }
h1 { font-weight: 900; font-size: 64px; line-height: 1.05; text-align: center; }
.cta { display: flex; align-items: center; gap: 18px; font-weight: 800; font-size: 50px; border-radius: 80px; padding: 22px 46px; }
.cta svg { width: 54px; height: 54px; }
.small { font-weight: 600; font-size: 28px; text-align: center; }
"""

V = {
 # 1. Crème : sobre et chaleureux, titre en haut
 "statut-1-creme": f"""
body {{ background: #FFF6E0; gap: 0; }}
body::before {{ content: ""; position: absolute; left: -200px; top: -260px; width: 760px; height: 760px; border-radius: 50%; background: #F5B800; opacity: .22; }}
body::after {{ content: ""; position: absolute; right: -260px; bottom: -300px; width: 820px; height: 820px; border-radius: 50%; background: #0B5C4A; opacity: .10; }}
.kicker {{ color: #0B5C4A; margin-bottom: 18px; z-index: 1; }}
h1 {{ color: #0B5C4A; margin-bottom: 54px; z-index: 1; }} h1 span {{ color: #D99A00; }}
img.card {{ box-shadow: 0 22px 50px rgba(11,92,74,.28); z-index: 1; }}
img.card + img.card {{ margin-top: 40px; }}
.cta {{ margin-top: 60px; background: #0B5C4A; color: #fff; z-index: 1; }} .cta svg {{ fill: #25D366; }}
.small {{ color: #4E6B62; margin-top: 22px; z-index: 1; }}
""",
 # 2. Soleil : jaune énergique, cartes légèrement inclinées
 "statut-2-soleil": f"""
body {{ background: linear-gradient(160deg, #FFD23F 0%, #F5B800 55%, #E89B00 100%); }}
body::before {{ content: ""; position: absolute; inset: 0; background: repeating-linear-gradient(135deg, rgba(255,255,255,.07) 0 40px, transparent 40px 80px); }}
.kicker {{ color: #0B5C4A; z-index: 1; margin-bottom: 14px; }}
h1 {{ color: #0B3D32; z-index: 1; margin-bottom: 50px; }}
img.card {{ box-shadow: 0 26px 60px rgba(80,45,0,.35); z-index: 1; border: 6px solid #fff; }}
img.card:nth-of-type(1) {{ transform: rotate(-3deg); }}
img.card:nth-of-type(2) {{ transform: rotate(2.5deg); margin-top: 46px; }}
.cta {{ margin-top: 64px; background: #0B5C4A; color: #fff; z-index: 1; box-shadow: 0 14px 30px rgba(0,0,0,.25); }} .cta svg {{ fill: #25D366; }}
.small {{ color: #0B3D32; margin-top: 22px; z-index: 1; }}
""",
 # 3. Nuit : noir premium et or
 "statut-3-nuit": f"""
body {{ background: radial-gradient(90% 60% at 50% 40%, #1E2622 0%, #0C0F0E 70%, #050606 100%); }}
.kicker {{ color: #F5B800; margin-bottom: 18px; font-size: 21px; letter-spacing: .16em; text-align: center; white-space: nowrap; }}
h1 {{ color: #fff; margin-bottom: 26px; font-size: 58px; }}
.line {{ width: 120px; height: 5px; background: #F5B800; border-radius: 3px; margin-bottom: 52px; }}
img.card {{ box-shadow: 0 0 0 3px rgba(245,184,0,.55), 0 30px 70px rgba(0,0,0,.7); }}
img.card + img.card {{ margin-top: 44px; }}
.cta {{ margin-top: 62px; background: transparent; color: #F5B800; border: 4px solid #F5B800; }} .cta svg {{ fill: #25D366; }}
.small {{ color: #A9B5B0; margin-top: 22px; }}
""",
}
TEXT = {
 "statut-1-creme": ('BETTERDIGS SARL', 'Vos travaux <span>&amp;</span><br>vos papayes fraîches', False),
 "statut-2-soleil": ('BETTERDIGS • FERME DE TOURELA', 'Un seul numéro<br>pour tout !', False),
 "statut-3-nuit": ("L’ALLIANCE ENTRE LE SPÉCIALISTE ET L’INNOVATEUR", 'Travaux techniques<br>&amp; papayes de la ferme', True),
}
for name, css in V.items():
    kick, title, line = TEXT[name]
    html = f"""<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8"><style>{FONTS}{BASE}{css}</style></head><body>
<div class="kicker">{kick}</div><h1>{title}</h1>{'<div class="line"></div>' if line else ''}
<img class="card" src="recto.png"><img class="card" src="verso.png">
<div class="cta">{WA}+223 77 19 38 58</div>
<div class="small">Appelez ou écrivez-nous sur WhatsApp</div>
</body></html>"""
    (HERE / f"{name}.html").write_text(html, encoding="utf-8")
print("ok")
