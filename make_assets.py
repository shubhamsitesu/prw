from pathlib import Path
p=Path(__file__).parent/'assets'
p.mkdir(exist_ok=True)

def watch(name, dial='#1c201e', strap='#292c29', metal='#c3a77b', hands='#e7dfcf', texture='steel', size='regular'):
    # 420x560 product portrait, original generic watch illustration
    strap_svg=''
    if texture=='mesh':
        strap_svg='''<g opacity=".45" stroke="#b9b3a7" stroke-width="1.3">'''+''.join(f'<path d="M{x} 12 L{x+40} 195 M{x} 548 L{x+40} 365"/>' for x in range(120,301,10))+'''</g>'''
    elif texture=='leather':
        strap_svg='<path d="M150 2 Q210 -4 270 2 L294 194 Q210 207 126 194Z M126 366 Q210 353 294 366 L270 558 Q210 564 150 558Z" fill="none" stroke="#ffffff" stroke-opacity=".12" stroke-width="2"/><path d="M145 20 Q210 26 275 20 M138 540 Q210 534 282 540" fill="none" stroke="#ffffff" stroke-opacity=".18" stroke-width="2"/>'
    else:
        strap_svg='''<g stroke="#ffffff" stroke-opacity=".16" stroke-width="1.2">'''+''.join(f'<path d="M{x} 8 V194 M{x} 366 V552"/>' for x in range(145,281,14))+'''</g>'''
    holes=''.join(f'<ellipse cx="210" cy="{420+i*23}" rx="5" ry="8" fill="#111" opacity=".55"/>' for i in range(4))
    ticks=''
    for i in range(60):
        import math
        a=math.radians(i*6-90); r1=112 if i%5==0 else 118; r2=126
        x1=210+math.cos(a)*r1; y1=280+math.sin(a)*r1
        x2=210+math.cos(a)*r2; y2=280+math.sin(a)*r2
        sw=3 if i%5==0 else 1.2
        op=0.95 if i%5==0 else 0.42
        ticks+=f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{hands}" stroke-width="{sw}" opacity="{op}" stroke-linecap="round"/>'
    # small hour numerals / marker glyphs; no third-party branding
    nums=''
    for n,ang in [(12,-90),(3,0),(6,90),(9,180)]:
        a=math.radians(ang); x=210+math.cos(a)*91; y=280+math.sin(a)*91+5
        nums+=f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="middle" fill="{hands}" font-family="Georgia,serif" font-size="16" opacity=".9">{n:02d}</text>'
    # face detailing
    s=f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 420 560" fill="none">
    <defs>
      <linearGradient id="strap" x1="0" y1="0" x2="1" y2="0"><stop stop-color="#080908"/><stop offset=".22" stop-color="{strap}"/><stop offset=".52" stop-color="{metal}" stop-opacity=".25"/><stop offset=".78" stop-color="{strap}"/><stop offset="1" stop-color="#080908"/></linearGradient>
      <linearGradient id="case" x1="0" y1="0" x2="1" y2="1"><stop stop-color="#f5e5c4"/><stop offset=".22" stop-color="{metal}"/><stop offset=".49" stop-color="#74634c"/><stop offset=".68" stop-color="#ead6b3"/><stop offset="1" stop-color="#5b4e3e"/></linearGradient>
      <radialGradient id="dial" cx="35%" cy="24%" r="85%"><stop stop-color="{dial}"/><stop offset=".75" stop-color="{dial}"/><stop offset="1" stop-color="#090b0a"/></radialGradient>
      <filter id="shadow" x="-60%" y="-40%" width="220%" height="190%"><feGaussianBlur stdDeviation="13"/></filter>
      <linearGradient id="glass" x1="0" y1="0" x2="1" y2="1"><stop stop-color="#fff" stop-opacity=".28"/><stop offset=".36" stop-color="#fff" stop-opacity=".01"/><stop offset=".7" stop-color="#fff" stop-opacity=".02"/><stop offset="1" stop-color="#fff" stop-opacity=".16"/></linearGradient>
    </defs>
    <ellipse cx="210" cy="303" rx="133" ry="190" fill="#000" opacity=".24" filter="url(#shadow)"/>
    <path d="M151 8 Q210 -1 269 8 L289 192 Q210 206 131 192Z" fill="url(#strap)" stroke="#bdad91" stroke-opacity=".22" stroke-width="2"/>
    {strap_svg}
    <path d="M131 368 Q210 354 289 368 L269 552 Q210 562 151 552Z" fill="url(#strap)" stroke="#bdad91" stroke-opacity=".22" stroke-width="2"/>
    {holes}
    <rect x="172" y="157" width="76" height="33" rx="8" fill="url(#case)" opacity=".95"/>
    <rect x="172" y="370" width="76" height="33" rx="8" fill="url(#case)" opacity=".95"/>
    <path d="M210 162V186 M210 374V396" stroke="#655641" stroke-opacity=".6" stroke-width="2"/>
    <circle cx="210" cy="280" r="151" fill="#000" opacity=".22"/>
    <circle cx="210" cy="280" r="145" fill="url(#case)" stroke="#f7e7c9" stroke-opacity=".55" stroke-width="2"/>
    <circle cx="210" cy="280" r="133" fill="#171a18" stroke="#4b4338" stroke-width="2"/>
    <circle cx="210" cy="280" r="127" fill="url(#dial)" stroke="#d5c4a1" stroke-opacity=".38" stroke-width="1.4"/>
    {ticks}
    {nums}
    <text x="210" y="224" fill="{metal}" text-anchor="middle" font-family="Arial,sans-serif" font-size="10" letter-spacing="4">P R</text>
    <text x="210" y="240" fill="{hands}" text-anchor="middle" font-family="Arial,sans-serif" font-size="6.5" letter-spacing="2.2" opacity=".7">INDEPENDENT</text>
    <path d="M210 280 L185 241" stroke="{hands}" stroke-width="5" stroke-linecap="round"/>
    <path d="M210 280 L265 300" stroke="{metal}" stroke-width="3.2" stroke-linecap="round"/>
    <path d="M210 280 L214 194" stroke="#b77e55" stroke-width="1.6" stroke-linecap="round"/>
    <circle cx="210" cy="280" r="7" fill="url(#case)" stroke="#f4e5c7" stroke-width="1"/>
    <circle cx="210" cy="280" r="2" fill="#30291f"/>
    <path d="M342 258 Q365 258 365 272 V288 Q365 302 342 302Z" fill="url(#case)" stroke="#ddc49d" stroke-width="1.2"/>
    <path d="M353 264V296" stroke="#514432" stroke-width="2" opacity=".65"/>
    <circle cx="210" cy="280" r="145" fill="url(#glass)" opacity=".42"/>
    <path d="M115 204 Q146 146 214 137" stroke="#fff" stroke-opacity=".2" stroke-width="3" stroke-linecap="round"/>
    </svg>'''
    (p/f'{name}.svg').write_text(s)

watch('atlas',dial='#171c1b',strap='#222522',metal='#c7a978',hands='#eee5d2',texture='steel')
watch('meridian',dial='#15263b',strap='#3e3026',metal='#b99a6a',hands='#f1e5ce',texture='leather')
watch('nocturne',dial='#303d31',strap='#242b25',metal='#a8a080',hands='#f1e8d7',texture='mesh')
watch('solstice',dial='#d4c9b7',strap='#6b4e36',metal='#b58b55',hands='#2c2b28',texture='leather')
# Hero image: reuse high-res atlas with an editorial backdrop built into SVG
hero='''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 650 760"><defs><radialGradient id="bg"><stop stop-color="#9c8b70" stop-opacity=".22"/><stop offset="1" stop-color="#171715" stop-opacity="0"/></radialGradient></defs><circle cx="335" cy="370" r="340" fill="url(#bg)"/><g transform="translate(120 47) rotate(-11 210 280) scale(1.0)"><image href="atlas.svg" width="420" height="560"/></g><path d="M50 670H590" stroke="#bdab89" stroke-opacity=".24"/><circle cx="550" cy="126" r="3" fill="#c9ac7d"/><circle cx="76" cy="205" r="2" fill="#c9ac7d"/></svg>'''
(p/'hero-watch.svg').write_text(hero)
# Detail crop composition
(p/'detail-watch.svg').write_text('''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 760"><defs><radialGradient id="b"><stop stop-color="#7f725d"/><stop offset="1" stop-color="#292b27"/></radialGradient></defs><rect width="800" height="760" fill="url(#b)"/><g transform="translate(185 -90) rotate(24 210 280) scale(1.18)"><image href="atlas.svg" width="420" height="560"/></g><path d="M30 690H770" stroke="#d4c29d" stroke-opacity=".3"/><text x="45" y="725" fill="#e8dcc4" font-family="Arial" font-size="11" letter-spacing="4">DETAILS IN THEIR OWN TIME</text></svg>''')
