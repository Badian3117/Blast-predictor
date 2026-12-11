"""Génère carte.html (recto + verso, 85 x 55 mm + 3 mm de fond perdu)."""
import json, qrcode, urllib.parse, pathlib

HERE = pathlib.Path(__file__).parent
L = json.loads((HERE / "logo-betterdigs.json").read_text())

TEL = "+223 77 19 38 58"
TEL_RAW = "+22377193858"
EMAIL = "betterdigs19@yahoo.com"

def qr_path(data, level=qrcode.constants.ERROR_CORRECT_M):
    q = qrcode.QRCode(error_correction=level, border=0)
    q.add_data(data); q.make(fit=True)
    m = q.get_matrix(); n = len(m)
    d = "".join(f"M{x},{y}h1v1h-1z" for y, row in enumerate(m) for x, v in enumerate(row) if v)
    return n, d

VCARD = "\r\n".join([
    "BEGIN:VCARD", "VERSION:3.0",
    "N:;Betterdigs SARL;;;", "FN:Betterdigs SARL", "ORG:Betterdigs SARL",
    f"TEL;TYPE=CELL:{TEL_RAW}", f"EMAIL:{EMAIL}",
    "ADR;TYPE=WORK:;;Magnambougou;Bamako;;;Mali",
    "END:VCARD"])
WA = "https://wa.me/22377193858?text=" + urllib.parse.quote("Bonjour Betterdigs, je souhaite commander des papayes.")

def qr_svg(data, color="#0B5C4A"):
    n, d = qr_path(data)
    return f'<svg viewBox="0 0 {n} {n}" shape-rendering="crispEdges"><path fill="{color}" d="{d}"/></svg>'

def logo_svg(word="#FFFFFF", pick="#FFFFFF", b="#FDB913", sarl="#F5B800"):
    W, H = L["W"], L["H"]
    return (f'<svg viewBox="0 0 {W*1.085:.0f} {H}" class="logo">'
            f'<path fill="{b}" d="{L["b"]}"/><path fill="{pick}" d="{L["pick"]}"/><path fill="{word}" d="{L["word"]}"/>'
            f'<text x="{W*0.948:.0f}" y="{H*0.985:.0f}" fill="{sarl}" font-family="Montserrat" font-weight="800" font-size="{H*0.135:.0f}" letter-spacing="4">SARL</text>'
            '</svg>')

ICON = {
 "tel": '<path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1 1 .4 1.9.7 2.8a2 2 0 0 1-.5 2.1L8 9.9a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.8.7a2 2 0 0 1 1.7 2z"/>',
 "mail": '<rect x="2" y="4" width="20" height="16" rx="2"/><path d="m22 7-10 6L2 7"/>',
 "pin": '<path d="M20 10c0 6-8 12-8 12s-8-6-8-12a8 8 0 0 1 16 0z"/><circle cx="12" cy="10" r="3"/>',
}
def icon(k): return f'<svg viewBox="0 0 24 24" class="ic">{ICON[k]}</svg>'

html = f"""<!DOCTYPE html>
<html lang="fr"><head><meta charset="utf-8"><title>Carte de visite Betterdigs</title>
<style>
@font-face {{ font-family: Montserrat; font-weight: 400; src: url(fonts/montserrat-latin-400-normal.woff2); }}
@font-face {{ font-family: Montserrat; font-weight: 500; src: url(fonts/montserrat-latin-500-normal.woff2); }}
@font-face {{ font-family: Montserrat; font-weight: 600; src: url(fonts/montserrat-latin-600-normal.woff2); }}
@font-face {{ font-family: Montserrat; font-weight: 700; src: url(fonts/montserrat-latin-700-normal.woff2); }}
@font-face {{ font-family: Montserrat; font-weight: 800; src: url(fonts/montserrat-latin-800-normal.woff2); }}
@font-face {{ font-family: Montserrat; font-weight: 900; src: url(fonts/montserrat-latin-900-normal.woff2); }}
@page {{ size: 91mm 61mm; margin: 0; }}
:root {{ --green: #0B5C4A; --green-dk: #08463A; --gold: #F5B800; --cream: #FFF8E6; }}
* {{ margin: 0; padding: 0; box-sizing: border-box; }}
html, body {{ background: #777; }}
body {{ font-family: Montserrat, sans-serif; -webkit-print-color-adjust: exact; print-color-adjust: exact; }}
/* 91 x 61 mm = 85 x 55 mm + 3 mm de fond perdu ; tout le texte reste à >= 3 mm du bord fini */
.card {{ width: 91mm; height: 61mm; position: relative; overflow: hidden; background: var(--green); color: #fff; page-break-after: always; }}
.card:last-child {{ page-break-after: auto; }}
.safe {{ position: absolute; inset: 7mm 7mm 6mm 7.5mm; }}

/* ---------- RECTO ---------- */
.recto .logo {{ position: absolute; left: 7.4mm; top: 6.3mm; width: 46mm; }}
.recto .sub {{ position: absolute; left: 7.6mm; top: 18.4mm; font-size: 4.9pt; font-weight: 600; letter-spacing: .32em; color: #CFE3DC; }}
.recto .rule {{ position: absolute; left: 7.6mm; top: 21.6mm; width: 7mm; height: .6mm; background: var(--gold); border-radius: .3mm; }}
.recto .contacts {{ position: absolute; left: 7.6mm; top: 24.4mm; display: grid; gap: 1.55mm; }}
.recto .line {{ display: flex; align-items: center; gap: 2mm; font-size: 6.6pt; font-weight: 500; line-height: 1.2; }}
.recto .line.tel {{ font-size: 10.2pt; font-weight: 800; letter-spacing: .01em; }}
.ic {{ width: 3.3mm; height: 3.3mm; flex: none; fill: none; stroke: var(--gold); stroke-width: 2; stroke-linecap: round; stroke-linejoin: round; }}
.recto .qrbox {{ position: absolute; right: 7mm; top: 7mm; width: 23mm; text-align: center; }}
.qr {{ background: #fff; border-radius: 2mm; padding: 1.9mm; }}
.qr svg {{ display: block; width: 100%; }}
.recto .qrcap {{ font-size: 4.7pt; font-weight: 600; margin-top: 1.3mm; line-height: 1.3; color: #E7F1ED; }}
.band {{ position: absolute; left: 0; right: 0; bottom: 0; height: 13.2mm; background: var(--green-dk); }}
.band .svc {{ position: absolute; left: 7.6mm; right: 7mm; top: 2.7mm; font-size: 5.25pt; font-weight: 700; white-space: nowrap; }}
.band .svc i {{ color: var(--gold); font-style: normal; padding: 0 .75mm; }}
.band .legal {{ position: absolute; left: 7.6mm; top: 6.6mm; font-size: 4.3pt; font-weight: 500; color: #9DBDB2; letter-spacing: .02em; }}
.band .legal b {{ color: var(--gold); font-weight: 700; }}

/* ---------- VERSO ---------- */
.verso .photo {{ position: absolute; left: 0; top: 0; bottom: 0; width: 46mm; background: url(papayes.jpg) center 20% / cover; }}
.verso .photo::after {{ content: ""; position: absolute; inset: 0;
  background: linear-gradient(90deg, rgba(11,92,74,0) 62%, rgba(11,92,74,.8) 90%, var(--green) 100%),
              linear-gradient(0deg, rgba(8,70,58,.55) 0%, rgba(8,70,58,0) 30%); }}
.verso .tag {{ position: absolute; left: 6.6mm; bottom: 6.4mm; font-size: 5pt; font-weight: 700; color: #fff; line-height: 1.35; text-shadow: 0 .2mm .6mm rgba(0,0,0,.6); }}
.verso .tag b {{ color: var(--gold); }}
.verso .right {{ position: absolute; left: 44mm; right: 6.5mm; top: 6.4mm; bottom: 6mm; display: flex; flex-direction: column; align-items: flex-start; }}
.pill {{ background: var(--gold); color: #1B1B1B; font-size: 4.9pt; font-weight: 800; letter-spacing: .14em; border-radius: 10mm; padding: .75mm 2.2mm; }}
.verso h1 {{ font-size: 17pt; font-weight: 900; line-height: .95; margin-top: 2.1mm; letter-spacing: -.01em; }}
.verso h1 span {{ display: block; color: var(--gold); }}
.verso .promise {{ font-size: 5.6pt; font-weight: 500; color: #DCEAE4; margin-top: 1.6mm; line-height: 1.35; }}
.verso .order {{ margin-top: auto; display: flex; align-items: center; gap: 1.9mm; width: 100%; }}
.verso .order .qr {{ width: 16.5mm; padding: 1.3mm; border-radius: 1.6mm; flex: none; }}
.verso .order .txt {{ font-size: 5.1pt; font-weight: 600; line-height: 1.3; color: #E7F1ED; }}
.verso .order .txt b {{ display: block; font-size: 6.2pt; font-weight: 800; color: #fff; }}
.verso .order .txt .num {{ display: block; font-size: 6.7pt; font-weight: 800; color: var(--gold); margin-top: .5mm; white-space: nowrap; }}
.wa {{ width: 2.6mm; height: 2.6mm; vertical-align: -.5mm; fill: #25D366; }}
.screen .card {{ margin: 10px; box-shadow: 0 4px 14px rgba(0,0,0,.35); }}
</style></head>
<body>
<section class="card recto">
  {logo_svg()}
  <div class="sub">TRAVAUX ET SERVICES TECHNIQUES</div>
  <div class="rule"></div>
  <div class="contacts">
    <div class="line tel">{icon("tel")}{TEL}</div>
    <div class="line">{icon("mail")}{EMAIL}</div>
    <div class="line">{icon("pin")}<span>Magnambougou, près de la<br>Clinique Solidarité – Bamako</span></div>
  </div>
  <div class="qrbox"><div class="qr">{qr_svg(VCARD)}</div><div class="qrcap">Scannez pour enregistrer<br>notre contact</div></div>
  <div class="band">
    <div class="svc">Solaire<i>•</i>Plomberie<i>•</i>Génie civil<i>•</i>Terrassement<i>•</i>Aménagement de champs</div>
    <div class="legal"><b>L’alliance entre le spécialiste et l’innovateur</b> &nbsp;·&nbsp; NIF : 086151073M · RCCM : Ma-BKO-2021-B-1816</div>
  </div>
</section>

<section class="card verso">
  <div class="photo"></div>
  <div class="tag">Mûries au soleil malien,<br>cultivées à <b>Tourela</b></div>
  <div class="right">
    <div class="pill">FERME BETTERDIGS</div>
    <h1>Papayes<span>fraîches</span></h1>
    <div class="promise">Directement de notre ferme à votre table. Livraison partout à Bamako.</div>
    <div class="order">
      <div class="qr">{qr_svg(WA)}</div>
      <div class="txt"><b>Commandez sur WhatsApp</b>Scannez ou écrivez-nous<span class="num"><svg class="wa" viewBox="0 0 24 24"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm5.3 14.1c-.2.6-1.3 1.2-1.8 1.2-.5.1-1 .2-3.3-.7-2.8-1.1-4.5-3.9-4.7-4.1-.1-.2-1.1-1.5-1.1-2.8s.7-2 1-2.3c.2-.3.5-.3.7-.3h.5c.2 0 .4 0 .6.5l.8 2c.1.2.1.3 0 .5l-.4.6-.3.4c-.1.1-.3.3-.1.6.2.3.8 1.3 1.7 2.1 1.2 1 2.1 1.3 2.4 1.5.3.1.5.1.6-.1l.9-1.1c.2-.3.4-.2.6-.1l1.9.9c.3.1.5.2.5.3.1.1.1.6-.1 1.2z"/></svg> {TEL}</span></div>
    </div>
  </div>
</section>
</body></html>"""
(HERE / "carte.html").write_text(html, encoding="utf-8")
print("ok")
