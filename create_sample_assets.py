"""
Generate sample vector graphics for FindIt@Bennett items and branding.
"""

import os

IMG_DIR = os.path.join(os.path.dirname(__file__), 'static', 'images')
os.makedirs(IMG_DIR, exist_ok=True)

# 1. Official Logo
logo_svg = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 500 120" width="100%" height="100%">
  <defs>
    <linearGradient id="bennettNavy" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#0b1e42" />
      <stop offset="100%" stop-color="#1e3a8a" />
    </linearGradient>
    <linearGradient id="bennettCyan" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#38bdf8" />
      <stop offset="100%" stop-color="#0284c7" />
    </linearGradient>
    <filter id="glow" x="-20%" y="-20%" width="140%" height="140%">
      <feDropShadow dx="0" dy="4" stdDeviation="6" flood-color="#0284c7" flood-opacity="0.3" />
    </filter>
  </defs>
  <!-- Shield & Search Icon -->
  <g transform="translate(15, 10)">
    <!-- Campus Shield -->
    <path d="M50 5 L90 20 L90 60 C90 85 50 100 50 100 C50 100 10 85 10 60 L10 20 Z" fill="url(#bennettNavy)" stroke="#38bdf8" stroke-width="2.5" filter="url(#glow)" />
    <!-- Inner Compass / Location Pin -->
    <path d="M50 25 C40 25 32 33 32 43 C32 58 50 75 50 75 C50 75 68 58 68 43 C68 33 60 25 50 25 Z" fill="url(#bennettCyan)" />
    <circle cx="50" cy="43" r="6" fill="#ffffff" />
    <!-- Magnifier Ring -->
    <circle cx="68" cy="65" r="14" fill="none" stroke="#f59e0b" stroke-width="3" />
    <line x1="78" y1="75" x2="90" y2="87" stroke="#f59e0b" stroke-width="3.5" stroke-linecap="round" />
  </g>
  <!-- Brand Text -->
  <text x="125" y="58" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, 'Inter', sans-serif" font-weight="900" font-size="44" fill="#0b1e42" letter-spacing="-0.5">
    FindIt<tspan fill="#0284c7">@</tspan><tspan fill="#1e3a8a">Bennett</tspan>
  </text>
  <text x="128" y="86" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif" font-weight="600" font-size="13" fill="#64748b" letter-spacing="2.5">
    SMART CAMPUS LOST &amp; FOUND
  </text>
  <rect x="128" y="94" width="80" height="3" rx="1.5" fill="#f59e0b" />
</svg>"""

with open(os.path.join(IMG_DIR, 'logo.svg'), 'w') as f:
    f.write(logo_svg)

# Sample Images
def make_svg_card(name, bg_grad, icon_svg, title_text, badge_text, badge_color):
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 450" width="100%" height="100%">
  <defs>
    <linearGradient id="{name}Grad" x1="0%" y1="0%" x2="100%" y2="100%">
      {bg_grad}
    </linearGradient>
    <filter id="shadow" x="-10%" y="-10%" width="120%" height="120%">
      <feDropShadow dx="0" dy="8" stdDeviation="12" flood-color="#000000" flood-opacity="0.15" />
    </filter>
  </defs>
  <!-- Background Canvas -->
  <rect width="600" height="450" fill="url(#{name}Grad)" />
  <rect x="30" y="30" width="540" height="390" rx="24" fill="#ffffff" fill-opacity="0.9" filter="url(#shadow)" />
  
  <!-- Grid Accent Pattern -->
  <circle cx="80" cy="80" r="120" fill="#0284c7" fill-opacity="0.04" />
  <circle cx="520" cy="380" r="160" fill="#0284c7" fill-opacity="0.04" />
  
  <!-- Campus Watermark -->
  <text x="530" y="70" font-family="system-ui, sans-serif" font-weight="700" font-size="12" fill="#94a3b8" text-anchor="end" letter-spacing="1.5">BENNETT UNIVERSITY</text>
  
  <!-- Category Badge -->
  <rect x="70" y="60" width="130" height="32" rx="16" fill="{badge_color}" fill-opacity="0.15" />
  <text x="135" y="81" font-family="system-ui, sans-serif" font-weight="700" font-size="13" fill="{badge_color}" text-anchor="middle">{badge_text}</text>

  <!-- Illustration Centerpiece -->
  <g transform="translate(180, 110)">
    {icon_svg}
  </g>
  
  <!-- Title / Product Caption -->
  <text x="300" y="380" font-family="system-ui, sans-serif" font-weight="800" font-size="20" fill="#0f172a" text-anchor="middle">{title_text}</text>
  <text x="300" y="405" font-family="system-ui, sans-serif" font-weight="500" font-size="13" fill="#64748b" text-anchor="middle">Official Bennett Smart Campus Registry Asset</text>
</svg>"""

# 2. Charger
charger_icon = """
<rect x="60" y="40" width="120" height="110" rx="18" fill="#1e293b" />
<rect x="75" y="55" width="90" height="80" rx="10" fill="#0f172a" stroke="#334155" stroke-width="2" />
<text x="120" y="98" font-family="sans-serif" font-weight="bold" font-size="18" fill="#94a3b8" text-anchor="middle">DELL</text>
<text x="120" y="118" font-family="sans-serif" font-weight="600" font-size="11" fill="#64748b" text-anchor="middle">65W Type-C</text>
<!-- Yellow Smiley Sticker -->
<circle cx="150" cy="65" r="14" fill="#fbbf24" stroke="#d97706" stroke-width="1.5" />
<circle cx="145" cy="62" r="1.5" fill="#78350f" />
<circle cx="155" cy="62" r="1.5" fill="#78350f" />
<path d="M 145 68 Q 150 74 155 68" fill="none" stroke="#78350f" stroke-width="1.5" stroke-linecap="round" />
<!-- Cable -->
<path d="M 120 150 C 120 180 80 180 80 200 C 80 220 150 210 170 230" fill="none" stroke="#475569" stroke-width="8" stroke-linecap="round" />
<rect x="165" y="225" width="22" height="12" rx="4" fill="#64748b" />
<rect x="187" y="228" width="10" height="6" rx="2" fill="#cbd5e1" />
"""
with open(os.path.join(IMG_DIR, 'sample-charger.svg'), 'w') as f:
    f.write(make_svg_card('charger', '<stop offset="0%" stop-color="#e2e8f0" /><stop offset="100%" stop-color="#cbd5e1" />', charger_icon, "Dell 65W USB-C Charger", "ELECTRONICS", "#0284c7"))

# 3. Water Bottle
bottle_icon = """
<rect x="85" y="15" width="70" height="25" rx="6" fill="#0284c7" />
<rect x="95" y="5" width="50" height="12" rx="4" fill="#0369a1" />
<!-- Body -->
<path d="M 75 40 L 165 40 C 175 40 180 50 180 65 L 180 210 C 180 225 170 235 155 235 L 85 235 C 70 235 60 225 60 210 L 60 65 C 60 50 65 40 75 40 Z" fill="#0284c7" opacity="0.9" />
<!-- Highlight reflection -->
<path d="M 75 55 L 75 220" stroke="#bae6fd" stroke-width="6" stroke-linecap="round" opacity="0.6" />
<!-- Sticker -->
<rect x="75" y="110" width="90" height="45" rx="8" fill="#ffffff" stroke="#e0f2fe" stroke-width="2" />
<text x="120" y="130" font-family="sans-serif" font-weight="900" font-size="11" fill="#0369a1" text-anchor="middle">BU MARATHON</text>
<text x="120" y="145" font-family="sans-serif" font-weight="bold" font-size="10" fill="#f59e0b" text-anchor="middle">2024 FINISHER</text>
"""
with open(os.path.join(IMG_DIR, 'sample-bottle.svg'), 'w') as f:
    f.write(make_svg_card('bottle', '<stop offset="0%" stop-color="#e0f2fe" /><stop offset="100%" stop-color="#bae6fd" />', bottle_icon, "Tupperware Aquasafe Bottle", "OTHERS", "#0d9488"))

# 4. Backpack
backpack_icon = """
<!-- Handle -->
<path d="M 90 40 C 90 20 150 20 150 40" fill="none" stroke="#334155" stroke-width="10" stroke-linecap="round" />
<!-- Main body -->
<path d="M 60 70 C 60 45 90 40 120 40 C 150 40 180 45 180 70 L 195 210 C 195 230 180 240 160 240 L 80 240 C 60 240 45 230 45 210 Z" fill="#1e293b" />
<!-- Front Pocket with Orange Zipper -->
<rect x="65" y="125" width="110" height="95" rx="14" fill="#0f172a" stroke="#f97316" stroke-width="3" />
<line x1="75" y1="135" x2="165" y2="135" stroke="#f97316" stroke-width="3" stroke-linecap="round" />
<!-- Wildcraft Logo text -->
<text x="120" y="175" font-family="sans-serif" font-weight="900" font-size="13" fill="#ffffff" text-anchor="middle" letter-spacing="1">WILDCRAFT</text>
<!-- Carabiner Clip -->
<circle cx="170" cy="95" r="9" fill="none" stroke="#94a3b8" stroke-width="3.5" />
"""
with open(os.path.join(IMG_DIR, 'sample-backpack.svg'), 'w') as f:
    f.write(make_svg_card('backpack', '<stop offset="0%" stop-color="#fed7aa" /><stop offset="100%" stop-color="#fdba74" />', backpack_icon, "Wildcraft Laptop Backpack", "BAGS", "#ea580c"))

# 5. Earbuds
earbuds_icon = """
<!-- Charging case -->
<rect x="50" y="50" width="140" height="120" rx="35" fill="#18181b" stroke="#3f3f46" stroke-width="3" />
<!-- Seam line -->
<line x1="50" y1="95" x2="190" y2="95" stroke="#27272a" stroke-width="3" />
<!-- LED indicator -->
<circle cx="120" cy="115" r="4" fill="#22c55e" />
<!-- boAt logo text -->
<text x="120" y="145" font-family="sans-serif" font-weight="900" font-size="16" fill="#71717a" text-anchor="middle">boAt</text>
<!-- Earbud left -->
<ellipse cx="65" cy="205" rx="14" ry="18" fill="#27272a" />
<rect x="60" y="215" width="10" height="22" rx="4" fill="#3f3f46" />
<!-- Earbud right -->
<ellipse cx="175" cy="205" rx="14" ry="18" fill="#27272a" />
<rect x="170" y="215" width="10" height="22" rx="4" fill="#3f3f46" />
"""
with open(os.path.join(IMG_DIR, 'sample-earbuds.svg'), 'w') as f:
    f.write(make_svg_card('earbuds', '<stop offset="0%" stop-color="#f4f4f5" /><stop offset="100%" stop-color="#e4e4e7" />', earbuds_icon, "boAt Airdopes 141 Case", "ELECTRONICS", "#0284c7"))

# 6. Bennett ID Card
idcard_icon = """
<!-- Lanyard Strap -->
<path d="M 60 5 L 110 40 L 120 40 L 170 5" fill="none" stroke="#1e3a8a" stroke-width="12" stroke-linecap="round" />
<rect x="105" y="35" width="20" height="15" rx="4" fill="#94a3b8" />
<!-- ID Card Body -->
<rect x="35" y="50" width="170" height="180" rx="12" fill="#ffffff" stroke="#cbd5e1" stroke-width="2.5" />
<!-- Card Header -->
<rect x="35" y="50" width="170" height="38" rx="10" fill="#1e3a8a" />
<text x="120" y="73" font-family="sans-serif" font-weight="900" font-size="12" fill="#ffffff" text-anchor="middle">BENNETT UNIVERSITY</text>
<!-- Photo box -->
<rect x="50" y="100" width="50" height="60" rx="6" fill="#e2e8f0" stroke="#94a3b8" stroke-width="1.5" />
<circle cx="75" cy="120" r="14" fill="#94a3b8" />
<path d="M 60 152 C 60 138 90 138 90 152 Z" fill="#94a3b8" />
<!-- Text details -->
<text x="110" y="114" font-family="sans-serif" font-weight="bold" font-size="11" fill="#0f172a">Rahul Sharma</text>
<text x="110" y="128" font-family="sans-serif" font-weight="600" font-size="9" fill="#64748b">B.Tech CSE</text>
<text x="110" y="142" font-family="sans-serif" font-weight="600" font-size="9" fill="#64748b">E23CSEU0123</text>
<!-- Barcode / RFID -->
<rect x="50" y="180" width="140" height="16" fill="#0f172a" />
<text x="120" y="215" font-family="sans-serif" font-weight="bold" font-size="9" fill="#1e3a8a" text-anchor="middle">VALID TILL 2027</text>
"""
with open(os.path.join(IMG_DIR, 'sample-idcard.svg'), 'w') as f:
    f.write(make_svg_card('idcard', '<stop offset="0%" stop-color="#dbeafe" /><stop offset="100%" stop-color="#bfdbfe" />', idcard_icon, "Bennett Student RFID Card", "ID CARDS", "#2563eb"))

# 7. Calculator
calc_icon = """
<rect x="55" y="25" width="130" height="210" rx="16" fill="#1e293b" stroke="#334155" stroke-width="3" />
<!-- LCD Screen -->
<rect x="70" y="45" width="100" height="40" rx="6" fill="#99f6e4" stroke="#5eead4" stroke-width="2" />
<text x="160" y="70" font-family="monospace" font-weight="900" font-size="16" fill="#134e4a" text-anchor="end">3.14159265</text>
<!-- Solar strip -->
<rect x="72" y="32" width="50" height="8" rx="2" fill="#78350f" />
<!-- Buttons Grid -->
<g fill="#475569">
  <rect x="70" y="95" width="18" height="14" rx="3" fill="#0284c7" />
  <rect x="95" y="95" width="18" height="14" rx="3" fill="#0284c7" />
  <rect x="120" y="95" width="18" height="14" rx="3" fill="#0284c7" />
  <rect x="145" y="95" width="25" height="14" rx="3" fill="#dc2626" />
  <!-- Number keys -->
  <rect x="70" y="120" width="22" height="16" rx="4" />
  <rect x="100" y="120" width="22" height="16" rx="4" />
  <rect x="130" y="120" width="22" height="16" rx="4" />
  <rect x="70" y="145" width="22" height="16" rx="4" />
  <rect x="100" y="145" width="22" height="16" rx="4" />
  <rect x="130" y="145" width="22" height="16" rx="4" />
  <rect x="70" y="170" width="22" height="16" rx="4" />
  <rect x="100" y="170" width="22" height="16" rx="4" />
  <rect x="130" y="170" width="22" height="16" rx="4" />
  <rect x="70" y="195" width="50" height="18" rx="4" fill="#0f172a" />
  <rect x="130" y="195" width="35" height="18" rx="4" fill="#f59e0b" />
</g>
"""
with open(os.path.join(IMG_DIR, 'sample-calculator.svg'), 'w') as f:
    f.write(make_svg_card('calc', '<stop offset="0%" stop-color="#ccfbf1" /><stop offset="100%" stop-color="#99f6e4" />', calc_icon, "Casio fx-991EX ClassWiz", "STATIONERY", "#059669"))

# 8. Phone
phone_icon = """
<rect x="65" y="20" width="110" height="215" rx="26" fill="#f8fafc" stroke="#cbd5e1" stroke-width="4" />
<!-- Display -->
<rect x="72" y="28" width="96" height="198" rx="20" fill="#0f172a" />
<!-- Camera Notch -->
<rect x="100" y="32" width="40" height="12" rx="6" fill="#000000" />
<!-- Lock Screen Clock -->
<text x="120" y="80" font-family="sans-serif" font-weight="300" font-size="28" fill="#ffffff" text-anchor="middle">09:41</text>
<text x="120" y="98" font-family="sans-serif" font-weight="500" font-size="10" fill="#94a3b8" text-anchor="middle">Wednesday, Nov 18</text>
<!-- Wallpaper gradient circle -->
<circle cx="120" cy="150" r="30" fill="#f59e0b" opacity="0.6" />
<path d="M 80 170 Q 120 130 160 170 Z" fill="#0284c7" opacity="0.8" />
"""
with open(os.path.join(IMG_DIR, 'sample-phone.svg'), 'w') as f:
    f.write(make_svg_card('phone', '<stop offset="0%" stop-color="#f1f5f9" /><stop offset="100%" stop-color="#e2e8f0" />', phone_icon, "Apple iPhone 13 Starlight", "ELECTRONICS", "#0284c7"))

# 9. Hoodie
hoodie_icon = """
<!-- Hoodie Shape -->
<path d="M 80 40 Q 120 20 160 40 L 205 90 L 175 110 L 160 90 L 160 210 L 80 210 L 80 90 L 65 110 L 35 90 Z" fill="#1e3a8a" stroke="#172554" stroke-width="3" />
<!-- Hood Drawstring -->
<path d="M 110 50 Q 110 90 105 100" fill="none" stroke="#ffffff" stroke-width="3" stroke-linecap="round" />
<path d="M 130 50 Q 130 90 135 100" fill="none" stroke="#ffffff" stroke-width="3" stroke-linecap="round" />
<!-- BU Logo on chest -->
<rect x="100" y="95" width="40" height="35" rx="6" fill="#ffffff" />
<text x="120" y="118" font-family="sans-serif" font-weight="900" font-size="16" fill="#1e3a8a" text-anchor="middle">BU</text>
<!-- Kangaroo Pocket -->
<path d="M 90 150 L 150 150 L 140 190 L 100 190 Z" fill="#1e40af" />
"""
with open(os.path.join(IMG_DIR, 'sample-hoodie.svg'), 'w') as f:
    f.write(make_svg_card('hoodie', '<stop offset="0%" stop-color="#dbeafe" /><stop offset="100%" stop-color="#93c5fd" />', hoodie_icon, "Bennett Varsity Hoodie", "CLOTHING", "#4f46e5"))

# 10. Notebook
notebook_icon = """
<!-- Notebook Cover -->
<rect x="75" y="30" width="130" height="195" rx="8" fill="#10b981" stroke="#047857" stroke-width="2.5" />
<!-- White Title Label -->
<rect x="95" y="65" width="90" height="70" rx="6" fill="#ffffff" />
<text x="140" y="90" font-family="sans-serif" font-weight="900" font-size="11" fill="#047857" text-anchor="middle">CALCULUS</text>
<text x="140" y="105" font-family="sans-serif" font-weight="bold" font-size="9" fill="#0f172a" text-anchor="middle">MATH-101</text>
<text x="140" y="122" font-family="sans-serif" font-weight="600" font-size="8" fill="#64748b" text-anchor="middle">Prof. Mukherjee</text>
<!-- Spiral wire -->
<g fill="#94a3b8" stroke="#475569" stroke-width="1">
  <circle cx="75" cy="45" r="4" />
  <circle cx="75" cy="65" r="4" />
  <circle cx="75" cy="85" r="4" />
  <circle cx="75" cy="105" r="4" />
  <circle cx="75" cy="125" r="4" />
  <circle cx="75" cy="145" r="4" />
  <circle cx="75" cy="165" r="4" />
  <circle cx="75" cy="185" r="4" />
  <circle cx="75" cy="205" r="4" />
</g>
"""
with open(os.path.join(IMG_DIR, 'sample-notebook.svg'), 'w') as f:
    f.write(make_svg_card('notebook', '<stop offset="0%" stop-color="#d1fae5" /><stop offset="100%" stop-color="#a7f3d0" />', notebook_icon, "Spiral Math Lecture Notes", "BOOKS", "#059669"))

# Default Placeholder
placeholder_icon = """
<rect x="55" y="35" width="130" height="180" rx="14" fill="#f1f5f9" stroke="#94a3b8" stroke-width="2" stroke-dasharray="6,6" />
<circle cx="120" cy="105" r="28" fill="#cbd5e1" />
<path d="M 105 100 L 135 100 M 120 85 L 120 115" stroke="#ffffff" stroke-width="4" stroke-linecap="round" />
<text x="120" y="155" font-family="sans-serif" font-weight="bold" font-size="12" fill="#64748b" text-anchor="middle">Product Photo</text>
"""
with open(os.path.join(IMG_DIR, 'placeholder.svg'), 'w') as f:
    f.write(make_svg_card('placeholder', '<stop offset="0%" stop-color="#f8fafc" /><stop offset="100%" stop-color="#e2e8f0" />', placeholder_icon, "FindIt@Bennett Item", "CAMPUS ITEM", "#64748b"))

print("Sample assets generated successfully in", IMG_DIR)
