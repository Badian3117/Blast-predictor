// Logo DIYA et modèles de bouteilles, dessinés en SVG (vectoriel, imprimable).
// Utilisé par guide-jus-papaye.html et par les fichiers d'export PNG.

const DIYA = {
  green: "#0B5C4A", gold: "#F5B800", orange: "#F26B1D", cream: "#FFF6E0",
};

// Demi-papaye en coupe : peau verte, chair orange, cavité aux graines noires.
function papayaIcon(size = 80) {
  return `<svg viewBox="0 0 100 140" width="${size * 100 / 140}" height="${size}" aria-hidden="true">
    <defs>
      <radialGradient id="flesh" cx="50%" cy="45%" r="60%">
        <stop offset="0" stop-color="#FFB347"/><stop offset=".65" stop-color="#F7812B"/><stop offset="1" stop-color="#E8601A"/>
      </radialGradient>
    </defs>
    <path d="M50 4 C78 4 96 40 96 82 C96 116 76 136 50 136 C24 136 4 116 4 82 C4 40 22 4 50 4Z" fill="#2F8F3A"/>
    <path d="M50 11 C73 11 89 43 89 82 C89 111 72 129 50 129 C28 129 11 111 11 82 C11 43 27 11 50 11Z" fill="#F4D35E"/>
    <path d="M50 15 C71 15 85 45 85 82 C85 108 70 125 50 125 C30 125 15 108 15 82 C15 45 29 15 50 15Z" fill="url(#flesh)"/>
    <path d="M50 46 C61 46 67 64 67 84 C67 100 60 110 50 110 C40 110 33 100 33 84 C33 64 39 46 50 46Z" fill="#7A2E0E" opacity=".35"/>
    ${[[50,56],[44,64],[56,64],[41,74],[50,72],[59,74],[43,84],[52,82],[58,88],[46,94],[54,96],[50,104]]
      .map(([x, y]) => `<circle cx="${x}" cy="${y}" r="3.6" fill="#1B1410"/><circle cx="${x - 1}" cy="${y - 1.2}" r="1" fill="#6b5a50"/>`).join("")}
  </svg>`;
}

function logoDiya({ size = 1, dark = false } = {}) {
  const ink = dark ? "#fff" : DIYA.green;
  return `<div style="display:inline-flex;align-items:center;gap:${14 * size}px;font-family:Montserrat,sans-serif">
    ${papayaIcon(92 * size)}
    <div style="line-height:1">
      <div style="font-weight:900;font-size:${72 * size}px;letter-spacing:${-1 * size}px;color:${ink}">DIYA<span style="color:${DIYA.orange}">.</span></div>
      <div style="font-weight:800;font-size:${15.5 * size}px;letter-spacing:${3.2 * size}px;color:${DIYA.orange};margin-top:${6 * size}px">A KA DI !</div>
      <div style="font-weight:600;font-size:${11 * size}px;letter-spacing:${1.4 * size}px;color:${dark ? "#cfe3dc" : "#4E6B62"};margin-top:${5 * size}px">JUS DE PAPAYE DE TOURELA</div>
    </div>
  </div>`;
}

const FLAVORS = {
  gingembre: { name: "Papaye", sub: "Gingembre", juice: ["#FFC45A", "#F59A1E"], band: "#F5B800", text: "#5A3A00" },
  bissap:    { name: "Papaye", sub: "Bissap",    juice: ["#E0475E", "#8E1236"], band: "#B0174A", text: "#fff" },
  citron:    { name: "Papaye", sub: "Citron vert", juice: ["#FFB066", "#F26B1D"], band: "#4CAF50", text: "#fff" },
};

// Étiquette commune : logo, parfum, mentions courtes.
function label(x, y, w, h, f, vol, sc = 1) {
  const cx = x + w / 2;
  return `
    <rect x="${x}" y="${y}" width="${w}" height="${h}" rx="${5 * sc}" fill="${DIYA.cream}"/>
    <rect x="${x}" y="${y + h - 26 * sc}" width="${w}" height="${26 * sc}" fill="${f.band}"/>
    <g transform="translate(${cx - 11 * sc},${y + 8 * sc}) scale(${0.16 * sc})">
      <path d="M50 4 C78 4 96 40 96 82 C96 116 76 136 50 136 C24 136 4 116 4 82 C4 40 22 4 50 4Z" fill="#2F8F3A"/>
      <path d="M50 15 C71 15 85 45 85 82 C85 108 70 125 50 125 C30 125 15 108 15 82 C15 45 29 15 50 15Z" fill="#F7812B"/>
      <path d="M50 46 C61 46 67 64 67 84 C67 100 60 110 50 110 C40 110 33 100 33 84 C33 64 39 46 50 46Z" fill="#1B1410" opacity=".8"/>
    </g>
    <text x="${cx}" y="${y + 52 * sc}" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="${25 * sc}" fill="${DIYA.green}" letter-spacing="-.5">DIYA<tspan fill="${DIYA.orange}">.</tspan></text>
    <text x="${cx}" y="${y + 63 * sc}" text-anchor="middle" font-family="Montserrat" font-weight="800" font-size="${6 * sc}" fill="${DIYA.orange}" letter-spacing="1.3">A KA DI !</text>
    <line x1="${cx - 20 * sc}" x2="${cx + 20 * sc}" y1="${y + 70 * sc}" y2="${y + 70 * sc}" stroke="${DIYA.gold}" stroke-width="${1.4 * sc}"/>
    <text x="${cx}" y="${y + 84 * sc}" text-anchor="middle" font-family="Montserrat" font-weight="800" font-size="${10.5 * sc}" fill="${DIYA.green}">${f.name}</text>
    <text x="${cx}" y="${y + 96 * sc}" text-anchor="middle" font-family="Montserrat" font-weight="800" font-size="${10.5 * sc}" fill="${f.band === "#F5B800" ? "#C77800" : f.band}">${f.sub}</text>
    <text x="${cx}" y="${y + h - 9 * sc}" text-anchor="middle" font-family="Montserrat" font-weight="800" font-size="${7.4 * sc}" fill="${f.text}" letter-spacing=".4">${vol} · SANS COLORANT</text>`;
}

// A. Bouteille en verre 33 cl, capsule twist-off métal (remplissage à chaud, consigne)
function glass33(flavorKey, id) {
  const f = FLAVORS[flavorKey];
  const body = "M48 34 h24 v46 c0 30 38 40 38 92 v186 q0 16 -16 16 h-68 q-16 0 -16 -16 v-186 c0 -52 38 -62 38 -92 z";
  return `<svg viewBox="0 0 120 390" width="132" height="429" class="bottle">
    <defs>
      <linearGradient id="j${id}" x1="0" x2="1"><stop offset="0" stop-color="${f.juice[1]}"/><stop offset=".45" stop-color="${f.juice[0]}"/><stop offset="1" stop-color="${f.juice[1]}"/></linearGradient>
      <clipPath id="c${id}"><path d="${body}"/></clipPath>
    </defs>
    <ellipse cx="60" cy="382" rx="52" ry="6" fill="rgba(0,0,0,.18)"/>
    <path d="${body}" fill="rgba(255,255,255,.35)" stroke="rgba(0,0,0,.25)" stroke-width="1.2"/>
    <rect x="0" y="96" width="120" height="300" fill="url(#j${id})" clip-path="url(#c${id})"/>
    <rect x="44" y="14" width="32" height="24" rx="3" fill="${DIYA.gold}"/>
    <rect x="44" y="14" width="32" height="5" rx="2" fill="#FFD86B"/>
    ${[0,1,2,3,4,5,6].map(i => `<line x1="${47 + i * 4.3}" x2="${47 + i * 4.3}" y1="22" y2="36" stroke="#C99400" stroke-width="1"/>`).join("")}
    ${label(16, 196, 88, 142, f, "33 cl")}
    <rect x="20" y="150" width="7" height="220" rx="3.5" fill="#fff" opacity=".28" clip-path="url(#c${id})"/>
  </svg>`;
}

// B. Bouteille PET 50 cl, bouchon couleur (jus frais réfrigéré)
function pet50(flavorKey, id) {
  const f = FLAVORS[flavorKey];
  const body = "M45 30 h30 v24 c0 18 36 26 36 58 v34 q-7 9 0 18 v174 q0 20 -20 20 h-62 q-20 0 -20 -20 v-174 q7 -9 0 -18 v-34 c0 -32 36 -40 36 -58 z";
  return `<svg viewBox="0 0 122 400" width="140" height="459" class="bottle">
    <defs>
      <linearGradient id="j${id}" x1="0" x2="1"><stop offset="0" stop-color="${f.juice[1]}"/><stop offset=".45" stop-color="${f.juice[0]}"/><stop offset="1" stop-color="${f.juice[1]}"/></linearGradient>
      <clipPath id="c${id}"><path d="${body}"/></clipPath>
    </defs>
    <ellipse cx="61" cy="394" rx="54" ry="6" fill="rgba(0,0,0,.18)"/>
    <path d="${body}" fill="rgba(255,255,255,.4)" stroke="rgba(0,0,0,.22)" stroke-width="1.2"/>
    <rect x="0" y="84" width="122" height="320" fill="url(#j${id})" clip-path="url(#c${id})"/>
    <rect x="41" y="6" width="38" height="28" rx="4" fill="${DIYA.green}"/>
    <rect x="38" y="30" width="44" height="5" rx="2" fill="${DIYA.green}"/>
    ${[0,1,2,3,4,5,6,7].map(i => `<line x1="${44 + i * 4.5}" x2="${44 + i * 4.5}" y1="10" y2="30" stroke="#08463A" stroke-width="1.2"/>`).join("")}
    ${label(15, 196, 92, 150, f, "50 cl")}
    <rect x="17" y="160" width="7" height="216" rx="3.5" fill="#fff" opacity=".3" clip-path="url(#c${id})"/>
  </svg>`;
}

// C. Bouteille familiale 1 L (PET, pour la maison et les événements)
function pet1l(flavorKey, id) {
  const f = FLAVORS[flavorKey];
  const body = "M50 30 h32 v22 c0 22 46 28 46 70 v40 q-8 10 0 20 v190 q0 24 -24 24 h-76 q-24 0 -24 -24 v-190 q8 -10 0 -20 v-40 c0 -42 46 -48 46 -70 z";
  return `<svg viewBox="0 0 132 410" width="168" height="522" class="bottle">
    <defs>
      <linearGradient id="j${id}" x1="0" x2="1"><stop offset="0" stop-color="${f.juice[1]}"/><stop offset=".45" stop-color="${f.juice[0]}"/><stop offset="1" stop-color="${f.juice[1]}"/></linearGradient>
      <clipPath id="c${id}"><path d="${body}"/></clipPath>
    </defs>
    <ellipse cx="66" cy="404" rx="60" ry="6" fill="rgba(0,0,0,.18)"/>
    <path d="${body}" fill="rgba(255,255,255,.4)" stroke="rgba(0,0,0,.22)" stroke-width="1.2"/>
    <rect x="0" y="88" width="132" height="330" fill="url(#j${id})" clip-path="url(#c${id})"/>
    <rect x="46" y="6" width="40" height="28" rx="4" fill="${DIYA.orange}"/>
    <rect x="43" y="30" width="46" height="5" rx="2" fill="${DIYA.orange}"/>
    ${label(10, 200, 112, 160, f, "1 litre", 1.18)}
    <rect x="12" y="170" width="8" height="216" rx="4" fill="#fff" opacity=".3" clip-path="url(#c${id})"/>
  </svg>`;
}

function lineup() {
  const item = (svg, title, sub) => `<figure style="margin:0;display:flex;flex-direction:column;align-items:center;justify-content:flex-end;gap:10px">${svg}
    <figcaption style="text-align:center;font-family:Montserrat;line-height:1.3"><b style="display:block;color:${DIYA.green};font-size:15px">${title}</b><span style="color:#5E6B63;font-size:12px">${sub}</span></figcaption></figure>`;
  return `<div style="display:flex;align-items:flex-end;justify-content:center;gap:34px;flex-wrap:wrap">
    ${item(glass33("gingembre", "a1"), "A · Verre 33 cl", "Papaye–Gingembre<br>capsule métal")}
    ${item(glass33("bissap", "a2"), "A · Verre 33 cl", "Papaye–Bissap<br>capsule métal")}
    ${item(pet50("citron", "b1"), "B · PET 50 cl", "Papaye–Citron vert<br>jus frais, au frais")}
    ${item(pet1l("gingembre", "c1"), "C · Familiale 1 L", "Maison, fêtes,<br>bureaux")}
  </div>`;
}
