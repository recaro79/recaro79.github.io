# 사용법: python3 _ops/shorts/mascot3.py [출력폴더]  → ch/ 폴더에 캐릭터 SVG 전체 생성 (표정-소품[-sweat].svg)
# 세무법인 인성 오리지널 캐릭터 v3 (2026-12-02 기원님 요청: 밝고 일 잘하게 생긴 얼굴 — 옆가르마 헤어·사각 안경·자신감 있는 미소)
# expr: smile / worry / wow / wink    prop: none / piggy / calc / doc / wave / thumb / magnify

def mascot(expr="smile", prop="none", sweat=False, glasses=True, uid="m"):
    u = uid
    defs = f'''
<defs>
 <radialGradient id="{u}skin" cx="38%" cy="30%" r="75%">
  <stop offset="0" stop-color="#fff3ea"/><stop offset=".6" stop-color="#ffdcc4"/><stop offset="1" stop-color="#f0b58f"/>
 </radialGradient>
 <radialGradient id="{u}skin2" cx="35%" cy="30%" r="80%">
  <stop offset="0" stop-color="#fff0e4"/><stop offset="1" stop-color="#efb38c"/>
 </radialGradient>
 <linearGradient id="{u}hair" x1="0" y1="0" x2="0" y2="1">
  <stop offset="0" stop-color="#46394d"/><stop offset="1" stop-color="#1f1a26"/>
 </linearGradient>
 <linearGradient id="{u}suit" x1="0" y1="0" x2="0" y2="1">
  <stop offset="0" stop-color="#2c4a86"/><stop offset="1" stop-color="#14254d"/>
 </linearGradient>
 <linearGradient id="{u}tie" x1="0" y1="0" x2="0" y2="1">
  <stop offset="0" stop-color="#ffd25a"/><stop offset="1" stop-color="#e0a21a"/>
 </linearGradient>
 <radialGradient id="{u}drop" cx="35%" cy="60%" r="70%">
  <stop offset="0" stop-color="#d6f1ff"/><stop offset=".6" stop-color="#6cc4f5"/><stop offset="1" stop-color="#2b8fd6"/>
 </radialGradient>
 <radialGradient id="{u}pig" cx="35%" cy="30%" r="80%">
  <stop offset="0" stop-color="#ffd3df"/><stop offset="1" stop-color="#f28aa6"/>
 </radialGradient>
 <radialGradient id="{u}shadow" cx="50%" cy="50%" r="50%">
  <stop offset="0" stop-color="#000" stop-opacity=".35"/><stop offset="1" stop-color="#000" stop-opacity="0"/>
 </radialGradient>
</defs>'''
    s = [f'<svg viewBox="0 0 400 470" xmlns="http://www.w3.org/2000/svg">', defs]
    s.append(f'<ellipse cx="200" cy="452" rx="135" ry="16" fill="url(#{u}shadow)"/>')
    # 몸통(정장)
    s.append(f'<path d="M95 455 C 88 360, 120 300, 200 298 C 280 300, 312 360, 305 455 Z" fill="url(#{u}suit)"/>')
    s.append('<path d="M168 300 L200 372 L232 300 Z" fill="#fbf7ef"/>')
    s.append(f'<path d="M193 312 L207 312 L214 330 L200 398 L186 330 Z" fill="url(#{u}tie)"/>')
    s.append('<path d="M150 304 L200 380 L176 400 Z" fill="#1d3466" opacity=".9"/><path d="M250 304 L200 380 L224 400 Z" fill="#1d3466" opacity=".9"/>')
    s.append('<path d="M138 338 l26 -6 l-6 22 Z" fill="#fff"/><path d="M138 338 l26 -6 l-3 9 Z" fill="#ffd25a"/>')
    s.append('<circle cx="258" cy="336" r="9" fill="#ffd25a" stroke="#c98d12" stroke-width="2.5"/>')
    # 팔·소품
    left_arm = f'<ellipse cx="102" cy="388" rx="34" ry="46" fill="url(#{u}suit)" transform="rotate(18 102 388)"/><circle cx="96" cy="425" r="26" fill="url(#{u}skin2)"/>'
    right_arm = f'<ellipse cx="298" cy="388" rx="34" ry="46" fill="url(#{u}suit)" transform="rotate(-18 298 388)"/><circle cx="304" cy="425" r="26" fill="url(#{u}skin2)"/>'
    front = ''
    if prop == "wave":
        right_arm = f'<ellipse cx="318" cy="300" rx="30" ry="50" fill="url(#{u}suit)" transform="rotate(35 318 300)"/><circle cx="345" cy="250" r="27" fill="url(#{u}skin2)"/>' \
                    '<path d="M370 215 q14 -10 22 4 M378 240 q16 -4 18 10" stroke="#fff" stroke-width="5" fill="none" stroke-linecap="round" opacity=".9"/>'
    if prop == "thumb":
        right_arm = f'<ellipse cx="318" cy="330" rx="30" ry="48" fill="url(#{u}suit)" transform="rotate(30 318 330)"/>' \
                    f'<g transform="translate(342 288)"><rect x="-26" y="-22" width="52" height="46" rx="18" fill="url(#{u}skin2)"/>' \
                    f'<rect x="-30" y="-58" width="20" height="46" rx="10" fill="url(#{u}skin2)" transform="rotate(-12 -20 -35)"/>' \
                    '<path d="M-6 -8 h24 M-6 4 h24 M-6 15 h22" stroke="#d58f72" stroke-width="3" stroke-linecap="round"/></g>'
    if prop == "piggy":
        front = f'''<g transform="translate(200 405)">
 <ellipse cx="0" cy="0" rx="78" ry="58" fill="url(#{u}pig)"/>
 <ellipse cx="70" cy="-2" rx="20" ry="17" fill="#f7a3b9"/><circle cx="64" cy="-3" r="4" fill="#b8576f"/><circle cx="76" cy="-3" r="4" fill="#b8576f"/>
 <path d="M-36 -50 l-10 -26 l26 10 Z" fill="#f28aa6"/><path d="M10 -56 l4 -26 l18 18 Z" fill="#f28aa6"/>
 <rect x="-22" y="-58" width="34" height="8" rx="4" fill="#9c3c58"/>
 <circle cx="38" cy="-18" r="6" fill="#3a2a2a"/><circle cx="40" cy="-20" r="2" fill="#fff"/>
 <ellipse cx="-30" cy="-22" rx="22" ry="12" fill="#fff" opacity=".35"/>
</g>
<g transform="translate(176 312)"><circle r="22" fill="#ffcf3f"/><circle r="16" fill="none" stroke="#d99a12" stroke-width="3"/><text x="0" y="8" text-anchor="middle" font-size="22" font-weight="900" fill="#b97f08" font-family="Noto Sans CJK KR,sans-serif">₩</text></g>'''
        left_arm = f'<ellipse cx="125" cy="395" rx="30" ry="40" fill="url(#{u}suit)" transform="rotate(40 125 395)"/>'
        right_arm = f'<ellipse cx="275" cy="395" rx="30" ry="40" fill="url(#{u}suit)" transform="rotate(-40 275 395)"/>'
        front += f'<circle cx="132" cy="420" r="24" fill="url(#{u}skin2)"/><circle cx="268" cy="420" r="24" fill="url(#{u}skin2)"/>'
    if prop in ("calc","doc"):
        left_arm = f'<ellipse cx="125" cy="395" rx="30" ry="40" fill="url(#{u}suit)" transform="rotate(40 125 395)"/>'
        right_arm = f'<ellipse cx="275" cy="395" rx="30" ry="40" fill="url(#{u}suit)" transform="rotate(-40 275 395)"/>'
    if prop == "calc":
        front = f'''<g transform="translate(200 400) rotate(-6)">
 <rect x="-62" y="-70" width="124" height="150" rx="18" fill="#3b3f4a"/><rect x="-50" y="-58" width="100" height="36" rx="8" fill="#c9f2c7"/>
 <text x="42" y="-31" text-anchor="end" font-size="24" font-weight="900" fill="#28502a" font-family="Noto Sans CJK KR,sans-serif">0원</text>
 {''.join(f'<rect x="{-50+c*35}" y="{-12+r*28}" width="28" height="22" rx="6" fill="{"#ffb43a" if c==2 else "#e9e9ef"}"/>' for r in range(3) for c in range(3))}
</g><circle cx="135" cy="430" r="25" fill="url(#{u}skin2)"/><circle cx="265" cy="430" r="25" fill="url(#{u}skin2)"/>'''
    if prop == "doc":
        front = f'''<g transform="translate(205 395) rotate(8)">
 <rect x="-60" y="-80" width="120" height="150" rx="10" fill="#fff"/>
 <rect x="-44" y="-58" width="88" height="10" rx="5" fill="#2c4a86"/>
 {''.join(f'<rect x="-44" y="{-36+i*20}" width="{88 if i%2 else 64}" height="8" rx="4" fill="#d5d9e4"/>' for i in range(4))}
 <circle cx="30" cy="48" r="16" fill="none" stroke="#e0463c" stroke-width="5"/>
</g><circle cx="140" cy="430" r="25" fill="url(#{u}skin2)"/><circle cx="270" cy="428" r="25" fill="url(#{u}skin2)"/>'''
    if prop == "magnify":
        right_arm = f'<ellipse cx="300" cy="380" rx="30" ry="44" fill="url(#{u}suit)" transform="rotate(-25 300 380)"/>'
        front = f'<g transform="translate(318 330)"><rect x="-9" y="30" width="18" height="70" rx="9" fill="#8a5a33" transform="rotate(-25)"/><circle r="48" fill="#dff3ff" fill-opacity=".55" stroke="#4a4f5e" stroke-width="12"/><ellipse cx="-16" cy="-16" rx="13" ry="7" fill="#fff" opacity=".85"/></g><circle cx="340" cy="415" r="25" fill="url(#{u}skin2)"/>'
    s.append(left_arm); s.append(right_arm)
    # 머리 (v3: 깔끔한 옆가르마 헤어 · 얇은 사각 안경 · 자신감 있는 표정)
    s.append('<circle cx="80" cy="192" r="22" fill="url(#%sskin2)"/><circle cx="320" cy="192" r="22" fill="url(#%sskin2)"/>' % (u, u))
    s.append(f'<ellipse cx="200" cy="178" rx="122" ry="128" fill="url(#{u}skin)"/>')
    # 헤어
    s.append(f'<path d="M78 176 C 62 92, 118 30, 205 30 C 292 30, 342 86, 324 172 C 318 146, 310 124, 292 108 C 252 118, 204 112, 172 94 C 162 112, 140 124, 110 130 C 96 142, 86 156, 78 176 Z" fill="url(#{u}hair)"/>')
    s.append(f'<path d="M168 92 C 176 52, 222 22, 286 40 C 318 50, 330 74, 326 100 C 306 76, 272 64, 236 70 C 212 74, 188 82, 168 92 Z" fill="url(#{u}hair)"/>')
    s.append('<path d="M150 56 C 176 26, 234 24, 268 46 C 232 40, 198 46, 172 70 Z" fill="#fff" opacity=".22"/>')
    s.append('<path d="M172 94 C 166 76, 160 60, 150 44" stroke="#5a4a5e" stroke-width="4" fill="none" stroke-linecap="round" opacity=".8"/>')
    # 볼터치·코
    s.append('<ellipse cx="124" cy="226" rx="20" ry="11" fill="#ff8f9f" opacity=".45"/><ellipse cx="276" cy="226" rx="20" ry="11" fill="#ff8f9f" opacity=".45"/>')
    s.append('<path d="M195 212 q5 7 10 0" stroke="#d58f72" stroke-width="4" fill="none" stroke-linecap="round"/>')
    # 눈썹
    brow = {
        "smile": '<path d="M136 146 q24 -14 48 -4 M216 142 q24 -10 48 4" stroke="#2a2230" stroke-width="9" fill="none" stroke-linecap="round"/>',
        "wink":  '<path d="M136 146 q24 -14 48 -4 M216 140 q24 -12 48 2" stroke="#2a2230" stroke-width="9" fill="none" stroke-linecap="round"/>',
        "worry": '<path d="M138 146 q22 -2 44 -14 M218 132 q22 12 44 14" stroke="#2a2230" stroke-width="9" fill="none" stroke-linecap="round"/>',
        "wow":   '<path d="M136 134 q24 -18 48 -6 M216 128 q24 -12 48 6" stroke="#2a2230" stroke-width="9" fill="none" stroke-linecap="round"/>',
    }[expr]
    s.append(brow)
    # 눈
    eye = lambda x, ry=17: f'<ellipse cx="{x}" cy="184" rx="13" ry="{ry}" fill="#231c22"/><circle cx="{x+4}" cy="176" r="5.5" fill="#fff"/><circle cx="{x-4}" cy="191" r="2.4" fill="#fff" opacity=".8"/>'
    if expr == "wink":
        s.append(eye(162) + '<path d="M224 186 q14 -14 28 0" stroke="#231c22" stroke-width="7" fill="none" stroke-linecap="round"/>')
    elif expr == "wow":
        s.append(eye(162, 20) + eye(238, 20))
    else:
        s.append(eye(162) + eye(238))
    # 안경(얇은 사각 테)
    if glasses:
        s.append('<g fill="#fff" fill-opacity=".12" stroke="#22304f" stroke-width="4.5"><rect x="126" y="156" width="72" height="56" rx="20"/><rect x="202" y="156" width="72" height="56" rx="20"/></g>'
                 '<path d="M198 176 q2 -4 4 0" stroke="#2a2230" stroke-width="5" fill="none"/><path d="M126 172 L96 166 M274 172 L304 166" stroke="#2a2230" stroke-width="5" stroke-linecap="round"/>'
                 '<path d="M138 164 l14 0" stroke="#fff" stroke-width="4" stroke-linecap="round" opacity=".7"/><path d="M214 164 l14 0" stroke="#fff" stroke-width="4" stroke-linecap="round" opacity=".7"/>')
    # 입
    mouth = {
        "smile": '<path d="M166 232 Q200 284 234 232 Q200 242 166 232 Z" fill="#8f2f2a"/><path d="M170 234 Q200 243 230 234 L227 243 Q200 251 173 243 Z" fill="#fff"/><path d="M184 262 q16 10 32 0 q-16 -9 -32 0" fill="#ff8a8a"/>',
        "wink":  '<path d="M166 232 Q200 284 234 232 Q200 242 166 232 Z" fill="#8f2f2a"/><path d="M170 234 Q200 243 230 234 L227 243 Q200 251 173 243 Z" fill="#fff"/><path d="M184 262 q16 10 32 0 q-16 -9 -32 0" fill="#ff8a8a"/>',
        "worry": '<path d="M180 248 q10 -10 20 0 q10 10 20 0" stroke="#7a3b2e" stroke-width="6" fill="none" stroke-linecap="round"/>',
        "wow":   '<ellipse cx="200" cy="246" rx="15" ry="19" fill="#8f2f2a"/><ellipse cx="200" cy="255" rx="9" ry="7" fill="#ff8a8a"/>',
    }[expr]
    s.append(mouth)
    if expr in ("smile", "wink") and not sweat:
        star = lambda x, y, k: f'<path transform="translate({x} {y}) scale({k})" d="M0 -14 C 2 -4, 4 -2, 14 0 C 4 2, 2 4, 0 14 C -2 4, -4 2, -14 0 C -4 -2, -2 -4, 0 -14 Z" fill="#ffd84a"/>'
        s.append(star(338, 60, 1.6) + star(362, 104, .9) + star(60, 92, 1.0))
    if sweat:
        s.append(f'<path d="M312 70 C 300 100, 288 118, 290 136 a 24 24 0 0 0 46 2 C 338 118, 326 100, 312 70 Z" fill="url(#{u}drop)"/>'
                 '<ellipse cx="303" cy="128" rx="5" ry="9" fill="#fff" opacity=".8"/>')
    s.append(front)
    s.append('</svg>')
    return "\n".join(s)


if __name__ == "__main__":
    import os
    import sys
    d = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), "ch")
    os.makedirs(d, exist_ok=True)
    n = 0
    for e in ["smile", "worry", "wow", "wink"]:
        for p in ["none", "piggy", "calc", "doc", "wave", "thumb", "magnify"]:
            for sw in (False, True):
                name = f"{e}-{p}{'-sweat' if sw else ''}.svg"
                open(os.path.join(d, name), "w", encoding="utf-8").write(mascot(e, p, sw, uid="m"))
                n += 1
    print(n, "files ->", d)
