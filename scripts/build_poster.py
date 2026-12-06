"""Editorial single-page world news poster generator for Sunday, 6 December 2026."""

from __future__ import annotations

import math
import os
from pathlib import Path
from PIL import Image
from playwright.sync_api import sync_playwright

CHROME_CANDIDATES = [
    r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
    r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
]


def world_map_svg() -> str:
    """Clean editorial world map silhouette with numbered markers for 6 Dec 2026 stories."""
    return """
<svg viewBox="0 0 304 90" width="304" height="90" xmlns="http://www.w3.org/2000/svg">
  <rect x="0.75" y="0.75" width="302.5" height="88.5" fill="#E6DFCE" stroke="#181C22" stroke-width="1.4"/>
  <!-- Latitude / Longitude Graticule -->
  <g stroke="#CFC6B0" stroke-width="0.65">
    <line x1="0" y1="22.5" x2="304" y2="22.5"/>
    <line x1="0" y1="45" x2="304" y2="45" stroke-dasharray="2.5,2.5"/>
    <line x1="0" y1="67.5" x2="304" y2="67.5"/>
    <line x1="61" y1="0" x2="61" y2="90"/>
    <line x1="122" y1="0" x2="122" y2="90"/>
    <line x1="183" y1="0" x2="183" y2="90"/>
    <line x1="244" y1="0" x2="244" y2="90"/>
  </g>
  <!-- Stylized World Continents -->
  <g fill="#8D9589" stroke="#687066" stroke-width="0.55" stroke-linejoin="round">
    <!-- North America -->
    <path d="M14,15 L44,10 L69,14 L81,23 L75,35 L62,41 L52,46 L45,43 L39,36 L26,31 L17,22 Z"/>
    <!-- Greenland -->
    <path d="M84,7 L102,6 L108,15 L96,20 L86,15 Z"/>
    <!-- South America -->
    <path d="M58,48 L73,50 L84,60 L78,74 L67,84 L61,79 L60,64 L54,55 Z"/>
    <!-- Europe -->
    <path d="M126,17 L144,12 L166,15 L172,24 L161,32 L146,32 L134,30 L127,24 Z"/>
    <!-- UK & Ireland -->
    <path d="M122,19 L126,18 L126,24 L122,24 Z"/>
    <!-- Africa -->
    <path d="M128,36 L151,34 L166,42 L171,52 L162,69 L152,79 L142,74 L139,59 L127,51 L123,43 Z"/>
    <!-- Middle East & Asia -->
    <path d="M167,25 L190,15 L226,14 L259,17 L272,26 L261,38 L244,44 L232,50 L219,45 L210,51 L200,43 L188,45 L176,46 L168,38 Z"/>
    <!-- Japan -->
    <path d="M266,29 L271,27 L274,35 L268,37 Z"/>
    <!-- SE Asia -->
    <path d="M233,53 L250,55 L256,58 L238,58 Z"/>
    <!-- Australia & New Zealand -->
    <path d="M245,63 L267,61 L278,68 L274,78 L259,80 L246,73 Z"/>
    <path d="M286,77 L291,74 L292,79 L288,82 Z"/>
  </g>
  <!-- NY <-> Hong Kong 23H Trading Arc -->
  <path d="M70,29 Q156,2 246,41" fill="none" stroke="#183857" stroke-width="1.6" stroke-dasharray="3.5,2.2"/>
  <circle cx="71" cy="28" r="3" fill="#E7B44A" stroke="#183857" stroke-width="1.2"/>

  <!-- Gold brief markers: Abu Dhabi & Sydney -->
  <circle cx="185" cy="42" r="3.4" fill="#E7B44A" stroke="#14181F" stroke-width="1"/>
  <circle cx="273" cy="75" r="3.4" fill="#E7B44A" stroke="#14181F" stroke-width="1"/>

  <!-- 6 Numbered Story Pins (carefully spaced for clarity at 300px) -->
  <!-- 4: Washington DC -->
  <g transform="translate(61,33)">
    <circle r="7" fill="#183857" stroke="#F4EFE4" stroke-width="1.4"/>
    <text y="2.8" text-anchor="middle" font-family="Bahnschrift, Arial Narrow, sans-serif" font-size="8.5" font-weight="700" fill="#FFFFFF">4</text>
  </g>
  <!-- 3: Hong Kong (linked to NY) -->
  <g transform="translate(247,41)">
    <circle r="7" fill="#183857" stroke="#F4EFE4" stroke-width="1.4"/>
    <text y="2.8" text-anchor="middle" font-family="Bahnschrift, Arial Narrow, sans-serif" font-size="8.5" font-weight="700" fill="#FFFFFF">3</text>
  </g>
  <!-- 5: Rome -->
  <g transform="translate(143,26)">
    <circle r="7" fill="#1E5643" stroke="#F4EFE4" stroke-width="1.4"/>
    <text y="2.8" text-anchor="middle" font-family="Bahnschrift, Arial Narrow, sans-serif" font-size="8.5" font-weight="700" fill="#FFFFFF">5</text>
  </g>
  <!-- 6: Nyala, Sudan -->
  <g transform="translate(152,51)">
    <circle r="7" fill="#9E3B24" stroke="#F4EFE4" stroke-width="1.4"/>
    <text y="2.8" text-anchor="middle" font-family="Bahnschrift, Arial Narrow, sans-serif" font-size="8.5" font-weight="700" fill="#FFFFFF">6</text>
  </g>
  <!-- 2: Reko Diq, Pakistan -->
  <g transform="translate(203,38)">
    <circle r="7.2" fill="#B85A2B" stroke="#F4EFE4" stroke-width="1.4"/>
    <text y="2.8" text-anchor="middle" font-family="Bahnschrift, Arial Narrow, sans-serif" font-size="8.5" font-weight="700" fill="#FFFFFF">2</text>
  </g>
  <!-- 1: Gaza (Lead) -->
  <g transform="translate(169,36)">
    <circle r="7.8" fill="#C02922" stroke="#F4EFE4" stroke-width="1.5"/>
    <text y="3" text-anchor="middle" font-family="Bahnschrift, Arial Narrow, sans-serif" font-size="9" font-weight="700" fill="#FFFFFF">1</text>
  </g>
</svg>
"""


def gaza_svg() -> str:
    """Story 1: Gaza City overnight airstrike — editorial silkscreen/woodcut illustration."""
    return """
<svg viewBox="0 0 536 180" width="536" height="180" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <linearGradient id="gazaSky" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#111B28"/>
      <stop offset="46%" stop-color="#273447"/>
      <stop offset="78%" stop-color="#8A3528"/>
      <stop offset="100%" stop-color="#D46939"/>
    </linearGradient>
    <radialGradient id="strikeGlow" cx="58%" cy="74%" r="34%">
      <stop offset="0%" stop-color="#FFE69B" stop-opacity="0.96"/>
      <stop offset="28%" stop-color="#E45A2B" stop-opacity="0.76"/>
      <stop offset="68%" stop-color="#9A241E" stop-opacity="0.24"/>
      <stop offset="100%" stop-color="#111B28" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="smokeGrad" x1="0" y1="1" x2="0" y2="0">
      <stop offset="0%" stop-color="#1C2028"/>
      <stop offset="60%" stop-color="#272D37"/>
      <stop offset="100%" stop-color="#161A22"/>
    </linearGradient>
  </defs>
  <rect width="536" height="180" fill="url(#gazaSky)"/>
  <rect width="536" height="180" fill="url(#strikeGlow)"/>

  <!-- Fine horizontal print engraving lines in upper sky -->
  <g stroke="#FFFFFF" stroke-opacity="0.06" stroke-width="1">
    <line x1="0" y1="14" x2="536" y2="14"/>
    <line x1="0" y1="24" x2="536" y2="24"/>
    <line x1="0" y1="34" x2="536" y2="34"/>
    <line x1="0" y1="44" x2="536" y2="44"/>
    <line x1="0" y1="54" x2="536" y2="54"/>
    <line x1="0" y1="64" x2="536" y2="64"/>
    <line x1="0" y1="74" x2="536" y2="74"/>
  </g>

  <!-- Crisp crescent moon upper-right (balances Gaza City badge on upper-left) -->
  <path d="M478,24 A11,11 0 1,0 489,39 A8.4,8.4 0 1,1 478,24 Z" fill="#F5E1BE" opacity="0.88"/>
  <circle cx="456" cy="36" r="1.2" fill="#F5E1BE" opacity="0.7"/>
  <circle cx="502" cy="46" r="1" fill="#F5E1BE" opacity="0.6"/>

  <!-- Mediterranean Sea coast on left -->
  <path d="M0,144 L134,144 L104,180 L0,180 Z" fill="#16293D"/>
  <g stroke="#648AA8" stroke-width="1.1" opacity="0.55">
    <line x1="12" y1="152" x2="80" y2="152"/>
    <line x1="28" y1="159" x2="100" y2="159"/>
    <line x1="10" y1="167" x2="72" y2="167"/>
  </g>

  <!-- Subtle geometric radar/impact arcs -->
  <circle cx="312" cy="128" r="34" fill="none" stroke="#F8C873" stroke-width="1.2" stroke-dasharray="4,3" opacity="0.68"/>
  <circle cx="312" cy="128" r="58" fill="none" stroke="#E57249" stroke-width="0.95" stroke-dasharray="3,4" opacity="0.45"/>

  <!-- Layered Rising Editorial Smoke Column -->
  <path d="M298,136 C284,114 276,94 288,74 C272,62 280,38 302,32 C314,12 346,10 364,24 C386,20 404,38 394,58 C406,68 398,88 378,94 C362,104 344,116 326,136 Z" fill="url(#smokeGrad)" opacity="0.9"/>
  <path d="M304,134 C294,116 292,98 304,82 C294,68 304,50 322,48 C332,36 354,36 364,50 C376,54 374,76 358,82 C344,96 330,112 320,134 Z" fill="#323844" opacity="0.82"/>
  <!-- Inner firelight glow illuminating smoke belly -->
  <path d="M302,136 C296,120 302,104 316,96 C328,104 330,118 320,136 Z" fill="#D44C2A" opacity="0.88"/>
  <path d="M306,136 C303,124 307,114 314,108 C321,114 322,124 317,136 Z" fill="#F8BC5B" opacity="0.92"/>

  <!-- Midground City Silhouette -->
  <path d="M110,150 L110,120 L132,120 L132,128 L150,128 L150,108 L178,108 L178,122 L200,122 L200,98 L234,98 L234,118 L258,118 L258,104 L284,104 L284,128 L338,128 L338,104 L374,104 L374,118 L402,118 L402,94 L438,94 L438,112 L470,112 L470,100 L506,100 L506,116 L536,116 L536,180 L110,180 Z" fill="#252C38"/>

  <!-- Foreground Gaza Architecture: Apartment Blocks, Water Tanks, Minaret & Dome -->
  <g fill="#12161D">
    <rect x="114" y="130" width="38" height="50"/>
    <rect x="158" y="116" width="46" height="64"/>
    <!-- Mosque Minaret & Dome -->
    <rect x="216" y="80" width="10" height="100"/>
    <path d="M214,80 L221,65 L228,80 Z"/>
    <rect x="212" y="92" width="18" height="3.5"/>
    <path d="M232,124 Q248,109 264,124 L264,180 L232,180 Z"/>
    <!-- Fractured central apartment building at strike point -->
    <path d="M276,116 L296,116 L304,128 L314,122 L324,132 L336,118 L346,118 L346,180 L276,180 Z"/>
    <!-- Right foreground apartments -->
    <rect x="354" y="118" width="44" height="62"/>
    <rect x="406" y="106" width="54" height="74"/>
    <rect x="468" y="122" width="68" height="58"/>
    <!-- Rooftop water tanks & antennas -->
    <rect x="166" y="109" width="9" height="7" rx="1"/>
    <rect x="418" y="99" width="10" height="7" rx="1"/>
    <rect x="436" y="101" width="8" height="5" rx="1"/>
    <line x1="372" y1="106" x2="372" y2="118" stroke="#12161D" stroke-width="1.5"/>
  </g>

  <!-- Subtle Firelight Rim on Adjacent Rooftops & Warm Windows -->
  <g stroke="#E9864B" stroke-width="1.3" opacity="0.72">
    <line x1="276" y1="116" x2="296" y2="116"/>
    <line x1="336" y1="118" x2="346" y2="118"/>
    <line x1="354" y1="118" x2="366" y2="118"/>
  </g>
  <g fill="#E9B86B" opacity="0.82">
    <rect x="122" y="138" width="6" height="7"/>
    <rect x="134" y="138" width="6" height="7"/>
    <rect x="168" y="126" width="6" height="7"/>
    <rect x="180" y="126" width="6" height="7"/>
    <rect x="168" y="142" width="6" height="7"/>
    <rect x="364" y="130" width="7" height="8"/>
    <rect x="378" y="130" width="7" height="8"/>
    <rect x="418" y="118" width="8" height="8"/>
    <rect x="434" y="118" width="8" height="8"/>
    <rect x="418" y="136" width="8" height="8"/>
    <rect x="482" y="134" width="8" height="8"/>
    <rect x="500" y="134" width="8" height="8"/>
  </g>
  <!-- Editorial light-burst & rising embers (clean geometric, non-cartoon) -->
  <g stroke="#FFE599" stroke-width="1.6" stroke-linecap="round" opacity="0.92">
    <line x1="312" y1="114" x2="312" y2="132"/>
    <line x1="302" y1="120" x2="322" y2="128"/>
    <line x1="322" y1="120" x2="302" y2="128"/>
  </g>
  <circle cx="312" cy="124" r="7" fill="#FFE69B"/>
  <g fill="#F8C873" opacity="0.9">
    <circle cx="298" cy="106" r="1.6"/>
    <circle cx="326" cy="100" r="1.4"/>
    <circle cx="318" cy="90" r="1.2"/>
    <circle cx="305" cy="94" r="1.3"/>
  </g>

  <!-- Editorial Location Tag -->
  <rect x="12" y="11" width="110" height="22" fill="#12161D" fill-opacity="0.92" stroke="#E9B86B" stroke-width="0.9"/>
  <circle cx="24" cy="22" r="3.6" fill="#C02922"/>
  <text x="34" y="26" font-family="Bahnschrift, Arial Narrow, sans-serif" font-size="11.5" font-weight="700" letter-spacing="1.2" fill="#F4EFE4">GAZA CITY</text>

  <!-- Coastal Label -->
  <text x="12" y="170" font-family="Bahnschrift, Arial Narrow, sans-serif" font-size="9" font-weight="700" letter-spacing="1" fill="#A9C3D8">MEDITERRANEAN</text>
</svg>
"""


def reko_diq_svg() -> str:
    """Story 2: Barrick halts Pakistan's Reko Diq copper-gold mine in Balochistan."""
    return """
<svg viewBox="0 0 396 180" width="396" height="180" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <linearGradient id="desertSky" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#D49454"/>
      <stop offset="56%" stop-color="#E6C08A"/>
      <stop offset="100%" stop-color="#F2DDB9"/>
    </linearGradient>
    <linearGradient id="oreGold" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#F7D57A"/>
      <stop offset="52%" stop-color="#D38832"/>
      <stop offset="100%" stop-color="#8B3D1E"/>
    </linearGradient>
  </defs>
  <rect width="396" height="180" fill="url(#desertSky)"/>

  <!-- High desert sun -->
  <circle cx="332" cy="39" r="23" fill="#FBF0D6" opacity="0.88"/>

  <!-- Subtle distant dark smoke rising from attacked camp behind ridge -->
  <path d="M98,86 C92,70 98,56 114,48 C126,38 148,38 156,48 C142,54 128,64 114,86 Z" fill="#2A2624" opacity="0.48"/>

  <!-- Balochistan Chagai mountain ranges -->
  <path d="M0,98 L48,68 L94,82 L152,58 L212,80 L268,62 L326,78 L396,60 L396,114 L0,114 Z" fill="#A7643C"/>
  <path d="M0,106 L64,80 L124,92 L186,74 L254,90 L332,72 L396,86 L396,126 L0,126 Z" fill="#824528"/>

  <!-- Terraced Open-Pit Mine Amphitheater -->
  <rect x="0" y="102" width="396" height="78" fill="#B56C3E"/>
  <ellipse cx="198" cy="164" rx="220" ry="60" fill="#9A532B" stroke="#663117" stroke-width="1.4"/>
  <ellipse cx="198" cy="166" rx="176" ry="46" fill="#B86B3B" stroke="#663117" stroke-width="1.3"/>
  <ellipse cx="198" cy="168" rx="134" ry="34" fill="#874523" stroke="#532510" stroke-width="1.3"/>
  <ellipse cx="198" cy="170" rx="92" ry="22" fill="#6A3319" stroke="#3F1B0A" stroke-width="1.2"/>
  <ellipse cx="198" cy="172" rx="52" ry="11" fill="#3D1C0E"/>

  <!-- Parked haul truck silhouette on upper bench -->
  <g transform="translate(42,108)" fill="#181C22">
    <rect x="0" y="4" width="24" height="10" rx="1"/>
    <polygon points="2,4 22,4 26,-1 0,-1"/>
    <rect x="24" y="6" width="9" height="8"/>
    <circle cx="7" cy="15" r="3.5" fill="#181C22" stroke="#E7C28D" stroke-width="1"/>
    <circle cx="25" cy="15" r="3.5" fill="#181C22" stroke="#E7C28D" stroke-width="1"/>
  </g>

  <!-- Central Copper-Gold Ore Emblem + Clean Non-Overlapping SUSPENDED Stamp -->
  <g transform="translate(206,86)">
    <polygon points="0,-42 36,-21 36,21 0,42 -36,21 -36,-21" fill="url(#oreGold)" stroke="#181C22" stroke-width="2.2"/>
    <polygon points="0,-42 36,-21 0,0 -36,-21" fill="#F9E096" opacity="0.62"/>
    <polygon points="0,0 36,-21 36,21 0,42" fill="#A94E22" opacity="0.52"/>
    <text y="-9" text-anchor="middle" font-family="Bahnschrift, Arial Narrow, sans-serif" font-size="14" font-weight="700" fill="#14181F">Cu · Au</text>
    <!-- Bold crimson SUSPENDED stamp cleanly positioned over lower half -->
    <g transform="translate(0,18) rotate(-8)">
      <rect x="-56" y="-12" width="112" height="24" rx="2" fill="#C02922" stroke="#F4EFE4" stroke-width="1.8"/>
      <text y="4.5" text-anchor="middle" font-family="Bahnschrift, Arial Narrow, sans-serif" font-size="13.5" font-weight="700" letter-spacing="2" fill="#FFFFFF">SUSPENDED</text>
    </g>
  </g>

  <!-- Location label (generous width, zero clipping) -->
  <rect x="12" y="11" width="176" height="22" fill="#181C22" fill-opacity="0.92"/>
  <text x="100" y="26" text-anchor="middle" font-family="Bahnschrift, Arial Narrow, sans-serif" font-size="11" font-weight="700" letter-spacing="1.1" fill="#F4EFE4">BALOCHISTAN · PAKISTAN</text>
</svg>
"""


def nyse_svg() -> str:
    """Story 3: NYSE Arca launches 23-hour weekday trading from Hong Kong."""
    ticks = []
    cx, cy = 96, 88
    for i in range(24):
        ang = math.radians(i * 15 - 90)
        x1 = cx + 42 * math.cos(ang)
        y1 = cy + 42 * math.sin(ang)
        x2 = cx + 49 * math.cos(ang)
        y2 = cy + 49 * math.sin(ang)
        col = "#4A6987" if i == 20 else "#E7B44A"
        sw = "2.5" if i % 6 == 0 else "1.7"
        ticks.append(
            f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" '
            f'stroke="{col}" stroke-width="{sw}" stroke-linecap="round"/>'
        )
    tick_str = "\n    ".join(ticks)

    return f"""
<svg viewBox="0 0 192 204" width="192" height="204" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <linearGradient id="nyseBg" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#0D1D31"/>
      <stop offset="68%" stop-color="#193A5E"/>
      <stop offset="100%" stop-color="#10253E"/>
    </linearGradient>
  </defs>
  <rect width="192" height="204" fill="url(#nyseBg)"/>

  <!-- Fine financial chart grid -->
  <g stroke="#FFFFFF" stroke-opacity="0.07" stroke-width="0.8">
    <line x1="0" y1="36" x2="192" y2="36"/>
    <line x1="0" y1="72" x2="192" y2="72"/>
    <line x1="0" y1="108" x2="192" y2="108"/>
    <line x1="0" y1="144" x2="192" y2="144"/>
    <line x1="48" y1="0" x2="48" y2="204"/>
    <line x1="96" y1="0" x2="96" y2="204"/>
    <line x1="144" y1="0" x2="144" y2="204"/>
  </g>

  <!-- Top Gold Banner (zero overlap with dial below) -->
  <rect x="0" y="0" width="192" height="24" fill="#C78E26"/>
  <text x="96" y="16" text-anchor="middle" font-family="Bahnschrift, Arial Narrow, sans-serif" font-size="11.5" font-weight="700" letter-spacing="1.6" fill="#0E1E33">NYSE ARCA · OVERNIGHT</text>

  <!-- 23-Hour Illuminated Dial (clean breathing room) -->
  <circle cx="96" cy="88" r="46" fill="#0A1728" stroke="#2D527A" stroke-width="1.5"/>
  <path d="M96,42 A46,46 0 1,1 56.2,65" fill="none" stroke="#E7B44A" stroke-width="3.8" stroke-linecap="round"/>
  <g>
    {tick_str}
  </g>
  <text x="96" y="92" text-anchor="middle" font-family="Bahnschrift, Arial Narrow, sans-serif" font-size="31" font-weight="700" fill="#F8E7BF">23H</text>
  <text x="96" y="108" text-anchor="middle" font-family="Bahnschrift, Arial Narrow, sans-serif" font-size="9.5" font-weight="700" letter-spacing="1.3" fill="#E7B44A">5 DAYS / WK</text>

  <!-- Dual Skyline: Left New York (Wall St + Empire State), Right Hong Kong (Bank of China) -->
  <g fill="#0A1422">
    <rect x="6" y="158" width="16" height="46"/>
    <polygon points="30,130 33,130 33,138 36,138 36,145 40,145 40,204 24,204 24,145 28,145 28,138 30,138"/>
    <polygon points="44,164 64,154 84,164"/>
    <rect x="46" y="164" width="36" height="40"/>
    <!-- Hong Kong Bank of China & IFC -->
    <polygon points="116,145 134,136 134,204 116,204"/>
    <polygon points="142,130 164,142 164,204 142,204"/>
    <line x1="153" y1="118" x2="153" y2="136" stroke="#0A1422" stroke-width="2"/>
    <rect x="169" y="150" width="18" height="54"/>
  </g>
  <g stroke="#85B1D6" stroke-width="1" opacity="0.65">
    <line x1="142" y1="144" x2="164" y2="166"/>
    <line x1="164" y1="144" x2="142" y2="166"/>
    <line x1="142" y1="166" x2="164" y2="188"/>
    <line x1="164" y1="166" x2="142" y2="188"/>
  </g>
  <g stroke="#E7B44A" stroke-width="1.3" opacity="0.72">
    <line x1="51" y1="167" x2="51" y2="186"/>
    <line x1="58" y1="167" x2="58" y2="186"/>
    <line x1="65" y1="167" x2="65" y2="186"/>
    <line x1="72" y1="167" x2="72" y2="186"/>
    <line x1="79" y1="167" x2="79" y2="186"/>
  </g>

  <!-- Glowing live ticker pulse bridging NYC and Hong Kong -->
  <polyline points="6,174 34,166 56,170 78,158 96,163 118,150 142,154 164,139 186,132" fill="none" stroke="#E7B44A" stroke-width="2.4" stroke-linejoin="round"/>
  <circle cx="185" cy="132" r="3.5" fill="#F8E7BF"/>

  <!-- City tags -->
  <rect x="8" y="183" width="38" height="15" fill="#183857" fill-opacity="0.94"/>
  <text x="27" y="194" text-anchor="middle" font-family="Bahnschrift, Arial Narrow, sans-serif" font-size="9.5" font-weight="700" fill="#F4EFE4">NYC</text>
  <rect x="146" y="183" width="38" height="15" fill="#183857" fill-opacity="0.94"/>
  <text x="165" y="194" text-anchor="middle" font-family="Bahnschrift, Arial Narrow, sans-serif" font-size="9.5" font-weight="700" fill="#F4EFE4">HKG</text>
</svg>
"""


def schumer_svg() -> str:
    """Story 4: Chuck Schumer announces 2028 U.S. Senate retirement."""
    return """
<svg viewBox="0 0 192 204" width="192" height="204" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <linearGradient id="capSky" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#172B44"/>
      <stop offset="56%" stop-color="#2D4E72"/>
      <stop offset="100%" stop-color="#DCA95E"/>
    </linearGradient>
  </defs>
  <rect width="192" height="204" fill="url(#capSky)"/>

  <!-- Top dark editorial header band -->
  <rect x="0" y="0" width="192" height="24" fill="#14181F"/>
  <text x="96" y="16" text-anchor="middle" font-family="Bahnschrift, Arial Narrow, sans-serif" font-size="11" font-weight="700" letter-spacing="1.5" fill="#F4EFE4">WASHINGTON · U.S. SENATE</text>

  <!-- Radiating dawn rays behind Capitol -->
  <g stroke="#F7E2B6" stroke-opacity="0.24" stroke-width="2">
    <line x1="96" y1="140" x2="10" y2="54"/>
    <line x1="96" y1="140" x2="48" y2="26"/>
    <line x1="96" y1="140" x2="96" y2="26"/>
    <line x1="96" y1="140" x2="144" y2="26"/>
    <line x1="96" y1="140" x2="182" y2="54"/>
  </g>
  <circle cx="96" cy="140" r="46" fill="#F4D599" opacity="0.38"/>

  <!-- U.S. Capitol Dome Architectural Engraving -->
  <g fill="#F4EFE4" stroke="#14181F" stroke-width="1.35" stroke-linejoin="round">
    <rect x="94.5" y="30" width="3" height="9" fill="#14181F" stroke="none"/>
    <rect x="90" y="39" width="12" height="13"/>
    <path d="M88,39 L96,33 L104,39 Z"/>
    <path d="M64,92 C64,61 78,50 96,50 C114,50 128,61 128,92 Z"/>
    <rect x="58" y="92" width="76" height="24"/>
    <rect x="20" y="116" width="152" height="34"/>
    <polygon points="56,116 96,101 136,116"/>
  </g>
  <g stroke="#29435E" stroke-width="1.2">
    <path d="M77,92 C77,65 85,53 96,51" fill="none"/>
    <path d="M115,92 C115,65 107,53 96,51" fill="none"/>
    <line x1="96" y1="51" x2="96" y2="92"/>
    <line x1="66" y1="94" x2="66" y2="114"/>
    <line x1="74" y1="94" x2="74" y2="114"/>
    <line x1="82" y1="94" x2="82" y2="114"/>
    <line x1="90" y1="94" x2="90" y2="114"/>
    <line x1="102" y1="94" x2="102" y2="114"/>
    <line x1="110" y1="94" x2="110" y2="114"/>
    <line x1="118" y1="94" x2="118" y2="114"/>
    <line x1="126" y1="94" x2="126" y2="114"/>
    <!-- Lower facade portico columns -->
    <line x1="68" y1="118" x2="68" y2="142"/>
    <line x1="82" y1="118" x2="82" y2="142"/>
    <line x1="96" y1="118" x2="96" y2="142"/>
    <line x1="110" y1="118" x2="110" y2="142"/>
    <line x1="124" y1="118" x2="124" y2="142"/>
  </g>

  <!-- Deep Foreground Plinth + Signature Low-Slung Reading Glasses Motif -->
  <rect x="0" y="143" width="192" height="61" fill="#14181F"/>
  <g transform="translate(96,162)" fill="none" stroke="#E7B44A" stroke-width="2.4">
    <path d="M-46,-4 L-12,-4 C-12,7 -19,12 -29,12 C-39,12 -46,7 -46,-4 Z" fill="#1E3A5A" fill-opacity="0.72"/>
    <path d="M12,-4 L46,-4 C46,7 39,12 29,12 C19,12 12,7 12,-4 Z" fill="#1E3A5A" fill-opacity="0.72"/>
    <path d="M-12,-3 Q0,-9 12,-3"/>
    <line x1="-58" y1="-6" x2="-46" y2="-4"/>
    <line x1="46" y1="-4" x2="58" y2="-6"/>
  </g>
  <text x="96" y="193" text-anchor="middle" font-family="Bahnschrift, Arial Narrow, sans-serif" font-size="13.5" font-weight="700" letter-spacing="2.2" fill="#F4EFE4">1981 — 2028</text>
</svg>
"""


def rome_svg() -> str:
    """Story 5: Meloni & Le Pen meet in Rome (Colosseum + Italy/France ribbons)."""
    return """
<svg viewBox="0 0 192 204" width="192" height="204" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <linearGradient id="romeSky" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#D5BC94"/>
      <stop offset="58%" stop-color="#EAD8B8"/>
      <stop offset="100%" stop-color="#F5EBD6"/>
    </linearGradient>
  </defs>
  <rect width="192" height="204" fill="url(#romeSky)"/>

  <!-- Top pine editorial band -->
  <rect x="0" y="0" width="192" height="24" fill="#1E5643"/>
  <text x="96" y="16" text-anchor="middle" font-family="Bahnschrift, Arial Narrow, sans-serif" font-size="11" font-weight="700" letter-spacing="1.5" fill="#F4EFE4">ROME · ATREJU SUMMIT</text>

  <!-- Warm Roman sun disc -->
  <circle cx="96" cy="64" r="32" fill="#F9F0DC"/>

  <!-- Cypress silhouettes flanking Colosseum -->
  <g fill="#1D4B3B">
    <path d="M15,137 C10,114 12,88 18,72 C24,88 26,114 21,137 Z"/>
    <path d="M171,137 C166,114 168,90 174,76 C180,90 182,114 177,137 Z"/>
  </g>

  <!-- Colosseum architectural silhouette -->
  <g transform="translate(24,60)">
    <path d="M8,78 L8,18 L82,18 L92,34 L136,34 L136,78 Z" fill="#C99C68" stroke="#181C22" stroke-width="1.6" stroke-linejoin="round"/>
    <line x1="8" y1="36" x2="92" y2="36" stroke="#181C22" stroke-width="1.4"/>
    <line x1="8" y1="56" x2="136" y2="56" stroke="#181C22" stroke-width="1.4"/>
    <g fill="#2A241E">
      <path d="M16,36 L16,26 A5,5 0 0,1 26,26 L26,36 Z"/>
      <path d="M32,36 L32,26 A5,5 0 0,1 42,26 L42,36 Z"/>
      <path d="M48,36 L48,26 A5,5 0 0,1 58,26 L58,36 Z"/>
      <path d="M64,36 L64,26 A5,5 0 0,1 74,26 L74,36 Z"/>
      <path d="M16,56 L16,44 A5,5 0 0,1 26,44 L26,56 Z"/>
      <path d="M32,56 L32,44 A5,5 0 0,1 42,44 L42,56 Z"/>
      <path d="M48,56 L48,44 A5,5 0 0,1 58,44 L58,56 Z"/>
      <path d="M64,56 L64,44 A5,5 0 0,1 74,44 L74,56 Z"/>
      <path d="M80,56 L80,44 A5,5 0 0,1 90,44 L90,56 Z"/>
      <path d="M96,56 L96,44 A5,5 0 0,1 106,44 L106,56 Z"/>
      <path d="M112,56 L112,44 A5,5 0 0,1 122,44 L122,56 Z"/>
      <path d="M16,78 L16,64 A5,5 0 0,1 26,64 L26,78 Z"/>
      <path d="M32,78 L32,64 A5,5 0 0,1 42,64 L42,78 Z"/>
      <path d="M48,78 L48,64 A5,5 0 0,1 58,64 L58,78 Z"/>
      <path d="M64,78 L64,64 A5,5 0 0,1 74,64 L74,78 Z"/>
      <path d="M80,78 L80,64 A5,5 0 0,1 90,64 L90,78 Z"/>
      <path d="M96,78 L96,64 A5,5 0 0,1 106,64 L106,78 Z"/>
      <path d="M112,78 L112,64 A5,5 0 0,1 122,64 L122,78 Z"/>
    </g>
  </g>

  <!-- Ground Plinth with Converging Italy & France Silkscreen Ribbons -->
  <rect x="0" y="137" width="192" height="67" fill="#1C222B"/>
  <g>
    <polygon points="0,147 86,160 86,168 0,155" fill="#1E6B47"/>
    <polygon points="0,155 86,168 86,176 0,163" fill="#F4EFE4"/>
    <polygon points="0,163 86,176 86,184 0,171" fill="#C22D28"/>
  </g>
  <g>
    <polygon points="192,147 106,160 106,168 192,155" fill="#1D447B"/>
    <polygon points="192,155 106,168 106,176 192,163" fill="#F4EFE4"/>
    <polygon points="192,163 106,176 106,184 192,171" fill="#C22D28"/>
  </g>

  <!-- Central Medallion -->
  <circle cx="96" cy="172" r="19" fill="#F4EFE4" stroke="#181C22" stroke-width="2"/>
  <text x="96" y="169" text-anchor="middle" font-family="Bahnschrift, Arial Narrow, sans-serif" font-size="10" font-weight="700" fill="#181C22">IT · FR</text>
  <text x="96" y="180" text-anchor="middle" font-family="Bahnschrift, Arial Narrow, sans-serif" font-size="8.5" font-weight="700" fill="#B92922">ROME</text>
</svg>
"""


def sudan_svg() -> str:
    """Story 6: Sudan army pre-dawn drone strike destroys RSF Il-76 at Nyala Airport."""
    return """
<svg viewBox="0 0 192 204" width="192" height="204" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <linearGradient id="darfurSky" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#111A26"/>
      <stop offset="56%" stop-color="#283445"/>
      <stop offset="100%" stop-color="#A86239"/>
    </linearGradient>
    <radialGradient id="jetBlast" cx="50%" cy="68%" r="34%">
      <stop offset="0%" stop-color="#FFE69B" stop-opacity="0.96"/>
      <stop offset="36%" stop-color="#D94B27" stop-opacity="0.74"/>
      <stop offset="100%" stop-color="#111A26" stop-opacity="0"/>
    </radialGradient>
  </defs>
  <rect width="192" height="204" fill="url(#darfurSky)"/>
  <rect width="192" height="204" fill="url(#jetBlast)"/>

  <!-- Top crimson-ochre editorial header band -->
  <rect x="0" y="0" width="192" height="24" fill="#9E3B24"/>
  <text x="96" y="16" text-anchor="middle" font-family="Bahnschrift, Arial Narrow, sans-serif" font-size="11" font-weight="700" letter-spacing="1.4" fill="#F4EFE4">NYALA · SOUTH DARFUR</text>

  <!-- High-altitude drone silhouette cleanly separated in upper-right sky -->
  <g transform="translate(154,48) rotate(-18)" fill="#EFE0C6" opacity="0.92">
    <rect x="-17" y="-1.5" width="34" height="3" rx="1"/>
    <rect x="-2" y="-6.5" width="4" height="14" rx="1"/>
    <polygon points="-6.5,7 6.5,7 0,12"/>
  </g>
  <line x1="144" y1="56" x2="100" y2="132" stroke="#F6C973" stroke-width="1.1" stroke-dasharray="3,3" opacity="0.72"/>

  <!-- Layered Rising Smoke Plume -->
  <path d="M90,136 C74,114 66,94 78,76 C66,62 76,42 96,44 C108,34 126,42 124,60 C134,70 124,90 110,96 C104,112 100,124 96,136 Z" fill="#171B22" opacity="0.88"/>
  <path d="M92,136 C84,120 82,104 94,90 C104,88 110,104 102,136 Z" fill="#CF4929" opacity="0.86"/>
  <path d="M94,136 C90,126 92,116 98,110 C104,116 104,126 100,136 Z" fill="#F9C162" opacity="0.92"/>

  <!-- Sahel Horizon & Nyala Airport Tarmac -->
  <rect x="0" y="144" width="192" height="60" fill="#8C5A37"/>
  <polygon points="0,165 192,152 192,204 0,204" fill="#373739"/>
  <g stroke="#E5D5B8" stroke-width="2" stroke-dasharray="10,8" opacity="0.75">
    <line x1="10" y1="186" x2="184" y2="174"/>
  </g>

  <!-- Four-engine T-tail Ilyushin Il-76 Heavy Cargo Plane Silhouette -->
  <g transform="translate(20,128)" fill="#12161D">
    <path d="M10,22 C16,14 34,13 54,13 L126,13 L142,20 L134,26 L20,26 Z"/>
    <polygon points="16,16 4,-12 16,-12 30,15"/>
    <rect x="-2" y="-14" width="24" height="4" rx="1"/>
    <polygon points="56,15 104,6 114,10 74,19"/>
    <rect x="64" y="19" width="12" height="5" rx="1.5"/>
    <rect x="82" y="18" width="12" height="5" rx="1.5"/>
    <polygon points="124,15 135,17 132,20 124,19" fill="#E7B44A" opacity="0.88"/>
  </g>

  <!-- Crisp geometric detonation flare + sparks -->
  <g stroke="#FFE599" stroke-width="1.5" stroke-linecap="round">
    <line x1="97" y1="126" x2="97" y2="144"/>
    <line x1="88" y1="131" x2="106" y2="139"/>
    <line x1="106" y1="131" x2="88" y2="139"/>
  </g>
  <circle cx="97" cy="135" r="6" fill="#FFE69B"/>
  <circle cx="84" cy="116" r="1.4" fill="#F8C873"/>
  <circle cx="110" cy="112" r="1.3" fill="#F8C873"/>

  <!-- Bottom tarmac label -->
  <text x="12" y="196" font-family="Bahnschrift, Arial Narrow, sans-serif" font-size="9.5" font-weight="700" letter-spacing="1.1" fill="#EFE0C6">IL-76 CARGO AIRCRAFT</text>
</svg>
"""


def build_html() -> str:
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8" />
<title>World News — Sunday, 6 December 2026</title>
<style>
  * {{
    box-sizing: border-box;
    margin: 0;
    padding: 0;
  }}
  html, body {{
    width: 1024px;
    height: 1024px;
    overflow: hidden;
    background: #F4EFE4;
    color: #14181F;
    font-family: 'Georgia', 'Constantia', serif;
    -webkit-font-smoothing: antialiased;
    text-rendering: geometricPrecision;
  }}
  .page {{
    position: relative;
    width: 1024px;
    height: 1024px;
    padding: 15px;
    background: #F3EDE0;
  }}
  .frame {{
    position: relative;
    width: 994px;
    height: 994px;
    border: 2px solid #14181F;
    display: flex;
    flex-direction: column;
    background: #F5F0E5;
  }}

  /* MASTHEAD */
  .masthead {{
    height: 112px;
    padding: 9px 15px 9px 18px;
    border-bottom: 3.5px solid #14181F;
    display: flex;
    align-items: center;
    justify-content: space-between;
    position: relative;
    background: #F7F2E8;
  }}
  .masthead::after {{
    content: "";
    position: absolute;
    left: 0;
    right: 0;
    bottom: -6.5px;
    height: 1.2px;
    background: #14181F;
  }}
  .mast-left {{
    display: flex;
    flex-direction: column;
    justify-content: center;
    gap: 2px;
  }}
  .mast-kicker {{
    font-family: 'Bahnschrift', 'Arial Narrow', sans-serif;
    font-size: 14px;
    font-weight: 700;
    letter-spacing: 2.5px;
    color: #B92922;
    text-transform: uppercase;
  }}
  .mast-date {{
    font-family: 'Georgia', serif;
    font-size: 49px;
    font-weight: 700;
    line-height: 0.96;
    letter-spacing: -0.9px;
    color: #14181F;
  }}
  .mast-sub {{
    font-family: 'Segoe UI', 'Bahnschrift', sans-serif;
    font-size: 13.5px;
    font-weight: 600;
    color: #3A414C;
    letter-spacing: 0.25px;
    margin-top: 3px;
  }}
  .mast-map {{
    width: 304px;
    height: 90px;
    flex-shrink: 0;
  }}

  /* HERO ROW (Stories 1 & 2) */
  .hero-row {{
    height: 354px;
    margin-top: 4px;
    display: grid;
    grid-template-columns: 564px 1fr;
    border-bottom: 1.6px solid #14181F;
  }}
  .hero-card {{
    padding: 12px 14px 12px 14px;
    display: flex;
    flex-direction: column;
    gap: 7px;
  }}
  .hero-card.left {{
    border-right: 1.6px solid #14181F;
  }}
  .art-box {{
    width: 100%;
    height: 180px;
    border: 1.3px solid #14181F;
    overflow: hidden;
    line-height: 0;
    background: #14181F;
    flex-shrink: 0;
  }}
  .art-box svg {{
    width: 100%;
    height: 100%;
    display: block;
  }}
  .kicker-row {{
    display: flex;
    align-items: center;
    gap: 7px;
    margin-top: 1px;
  }}
  .num-badge {{
    display: inline-flex;
    align-items: center;
    justify-content: center;
    width: 21px;
    height: 21px;
    font-family: 'Bahnschrift', 'Arial Narrow', sans-serif;
    font-size: 13px;
    font-weight: 700;
    color: #FFFFFF;
    flex-shrink: 0;
  }}
  .tag-text {{
    font-family: 'Bahnschrift', 'Arial Narrow', sans-serif;
    font-size: 13.5px;
    font-weight: 700;
    letter-spacing: 1.4px;
    text-transform: uppercase;
  }}
  .lead-headline {{
    font-family: 'Georgia', serif;
    font-size: 30px;
    font-weight: 700;
    line-height: 1.07;
    letter-spacing: -0.4px;
    color: #14181F;
  }}
  .colead-headline {{
    font-family: 'Georgia', serif;
    font-size: 25.5px;
    font-weight: 700;
    line-height: 1.09;
    letter-spacing: -0.3px;
    color: #14181F;
  }}
  .deck {{
    font-family: 'Segoe UI', sans-serif;
    font-size: 15px;
    font-weight: 500;
    line-height: 1.28;
    color: #2A303A;
  }}

  /* DISPATCH ROWS (Stories 3-6) */
  .dispatch-row {{
    height: 233px;
    display: grid;
    grid-template-columns: 1fr 1fr;
    border-bottom: 1.6px solid #14181F;
  }}
  .dispatch-card {{
    padding: 13px 14px;
    display: flex;
    gap: 13px;
    align-items: stretch;
  }}
  .dispatch-card.left {{
    border-right: 1.6px solid #14181F;
  }}
  .side-art {{
    width: 192px;
    height: 204px;
    flex-shrink: 0;
    border: 1.3px solid #14181F;
    overflow: hidden;
    line-height: 0;
    background: #14181F;
  }}
  .side-copy {{
    display: flex;
    flex-direction: column;
    justify-content: center;
    gap: 9px;
    flex: 1;
  }}
  .mid-headline {{
    font-family: 'Georgia', serif;
    font-size: 24px;
    font-weight: 700;
    line-height: 1.12;
    letter-spacing: -0.25px;
    color: #14181F;
  }}
  .mid-deck {{
    font-family: 'Segoe UI', sans-serif;
    font-size: 15px;
    font-weight: 500;
    line-height: 1.32;
    color: #2A303A;
  }}

  /* BOTTOM DARK DISPATCH BAR */
  .footer-bar {{
    flex: 1;
    background: #14181F;
    color: #F4EFE4;
    display: grid;
    grid-template-columns: 1fr 1fr;
    align-items: center;
  }}
  .brief-cell {{
    padding: 0 15px;
    height: 100%;
    display: flex;
    align-items: center;
    gap: 10px;
  }}
  .brief-cell.left {{
    border-right: 1.4px solid #3C4452;
  }}
  .brief-pill {{
    background: #D59A2E;
    color: #14181F;
    font-family: 'Bahnschrift', 'Arial Narrow', sans-serif;
    font-size: 12px;
    font-weight: 700;
    letter-spacing: 1px;
    padding: 4px 8px;
    text-transform: uppercase;
    flex-shrink: 0;
  }}
  .brief-text {{
    font-family: 'Segoe UI', sans-serif;
    font-size: 15.5px;
    font-weight: 600;
    line-height: 1.2;
    color: #F4EFE4;
  }}
</style>
</head>
<body>
<div class="page">
  <div class="frame">
    <!-- BAND 1: MASTHEAD -->
    <header class="masthead">
      <div class="mast-left">
        <div class="mast-kicker">World News · Sunday Edition</div>
        <div class="mast-date">6 DECEMBER 2026</div>
        <div class="mast-sub">Five continents · Conflict, mining, global markets, politics, diplomacy &amp; sport</div>
      </div>
      <div class="mast-map">
        {world_map_svg()}
      </div>
    </header>

    <!-- BAND 2: HERO LEAD ROW -->
    <section class="hero-row">
      <article class="hero-card left">
        <div class="art-box">{gaza_svg()}</div>
        <div class="kicker-row">
          <span class="num-badge" style="background:#C02922;">1</span>
          <span class="tag-text" style="color:#C02922;">Middle East · Conflict</span>
        </div>
        <h1 class="lead-headline">Israel Says Gaza Strike Killed Hamas Military Chief</h1>
        <p class="deck">Overnight Gaza City strike kills armed-wing leader Nafez Sbeih; Palestinian medics report six dead, including children.</p>
      </article>

      <article class="hero-card right">
        <div class="art-box">{reko_diq_svg()}</div>
        <div class="kicker-row">
          <span class="num-badge" style="background:#B85A2B;">2</span>
          <span class="tag-text" style="color:#A64B1F;">South Asia · Mining</span>
        </div>
        <h2 class="colead-headline">Barrick Halts Pakistan's Reko Diq Mine After Attack</h2>
        <p class="deck">Balochistan camp assault kills eight workers; Pakistani forces evacuate over 1,000 staff.</p>
      </article>
    </section>

    <!-- BAND 3: GLOBAL DISPATCHES ROW 1 -->
    <section class="dispatch-row">
      <article class="dispatch-card left">
        <div class="side-art">{nyse_svg()}</div>
        <div class="side-copy">
          <div class="kicker-row">
            <span class="num-badge" style="background:#183857;">3</span>
            <span class="tag-text" style="color:#183857;">Global Markets</span>
          </div>
          <h3 class="mid-headline">NYSE Arca Launches 23-Hour Trading</h3>
          <p class="mid-deck">New York Stock Exchange opens overnight U.S. equities session from Hong Kong for Asia-Pacific demand.</p>
        </div>
      </article>

      <article class="dispatch-card right">
        <div class="side-art">{schumer_svg()}</div>
        <div class="side-copy">
          <div class="kicker-row">
            <span class="num-badge" style="background:#183857;">4</span>
            <span class="tag-text" style="color:#183857;">United States · Politics</span>
          </div>
          <h3 class="mid-headline">Chuck Schumer to Retire in 2028</h3>
          <p class="mid-deck">Senate Democratic leader, 76, declines a sixth term after nearly five decades in Congress.</p>
        </div>
      </article>
    </section>

    <!-- BAND 4: GLOBAL DISPATCHES ROW 2 -->
    <section class="dispatch-row">
      <article class="dispatch-card left">
        <div class="side-art">{rome_svg()}</div>
        <div class="side-copy">
          <div class="kicker-row">
            <span class="num-badge" style="background:#1E5643;">5</span>
            <span class="tag-text" style="color:#1E5643;">Europe · Diplomacy</span>
          </div>
          <h3 class="mid-headline">Meloni &amp; Le Pen Meet in Rome</h3>
          <p class="mid-deck">Italian prime minister and French far-right leader mend ties at Brothers of Italy's Atreju summit.</p>
        </div>
      </article>

      <article class="dispatch-card right">
        <div class="side-art">{sudan_svg()}</div>
        <div class="side-copy">
          <div class="kicker-row">
            <span class="num-badge" style="background:#9E3B24;">6</span>
            <span class="tag-text" style="color:#9E3B24;">Africa · Sudan</span>
          </div>
          <h3 class="mid-headline">Sudan Destroys RSF Cargo Jet at Nyala</h3>
          <p class="mid-deck">Pre-dawn army drone strike hits Il-76 transport aircraft unloading weapons in South Darfur.</p>
        </div>
      </article>
    </section>

    <!-- BAND 5: BOTTOM BRIEFS -->
    <footer class="footer-bar">
      <div class="brief-cell left">
        <span class="brief-pill">F1 · Sport</span>
        <span class="brief-text">F1 extends Abu Dhabi GP to 2040 on finale day</span>
      </div>
      <div class="brief-cell right">
        <span class="brief-pill">Oceania</span>
        <span class="brief-text">15,000 gather at Bondi Beach for memorial vigil</span>
      </div>
    </footer>
  </div>
</div>
</body>
</html>
"""


def find_browser() -> str | None:
    for candidate in CHROME_CANDIDATES:
        if os.path.exists(candidate):
            return candidate
    return None


def render_poster(repo_dir: Path, preview_dir: Path | None = None) -> Path:
    html_text = build_html()
    out_png = repo_dir / "entry.png"
    html_path = (preview_dir or repo_dir) / "poster_preview.html"
    html_path.parent.mkdir(parents=True, exist_ok=True)
    html_path.write_text(html_text, encoding="utf-8")

    browser_exe = find_browser()
    with sync_playwright() as p:
        launch_kwargs = {"headless": True}
        if browser_exe:
            launch_kwargs["executable_path"] = browser_exe
        browser = p.chromium.launch(**launch_kwargs)
        page = browser.new_page(viewport={"width": 1024, "height": 1024}, device_scale_factor=1)
        page.goto(html_path.as_uri(), wait_until="networkidle")
        page.screenshot(path=str(out_png), type="png", full_page=False)
        browser.close()

    img = Image.open(out_png).convert("RGB")
    assert img.size == (1024, 1024), f"Unexpected size: {img.size}"
    img.save(out_png, format="PNG", optimize=True, compress_level=9)
    size_bytes = out_png.stat().st_size
    print(f"Rendered {out_png} ({img.size[0]}x{img.size[1]}, {size_bytes:,} bytes)")

    if preview_dir is not None:
        thumb = img.resize((300, 300), Image.Resampling.LANCZOS)
        thumb_path = preview_dir / "preview_300px.png"
        thumb.save(thumb_path, format="PNG", optimize=True)
        print(f"Saved 300px legibility check: {thumb_path}")

    return out_png


if __name__ == "__main__":
    root = Path(__file__).resolve().parent.parent
    scratch = Path(os.environ.get("POSTER_PREVIEW_DIR", str(root.parent / "_preview")))
    render_poster(root, scratch)
