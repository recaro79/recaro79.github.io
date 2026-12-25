import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]
CTA = runpy.run_path(os.path.join(_D, 'cta.py'))['CTA']

NUM = 369
SLUG = 'earned-income-tax-credit-changes-2027'
CAT = '종합소득세'
DATE = '2026-12-25'
TITLE = '근로장려금, 2027년 소득분부터 받는 분이 늘고 금액도 커집니다 — 총소득기준 단독 2,600만·홑벌이 3,700만·맞벌이 5,200만 원 미만, 최대 180만·310만·360만 원(2026년 소득분까지는 종전 기준), 자녀장려금은 그대로'
DESC = '2026년 12월 22일 공포된 개정 조세특례제한법(법률 제22152호) 제100조의3①2호·제100조의5①으로 2027년 1월 1일 이후 개시하는 과세기간에 발생한 소득분부터 근로장려금 총소득기준금액이 단독가구 2,200만→2,600만 원, 홑벌이 3,200만→3,700만 원, 맞벌이 4,400만→5,200만 원 미만으로 오르고, 최대 지급액도 165만→180만, 285만→310만, 330만→360만 원으로 늘어납니다. 2026년 소득분(2027년 5월 신청)은 종전 규정(부칙 제61조). 재산 2억4천만 원 미만 요건과 자녀장려금(총소득 7천만 원 미만, 자녀 1명당 최대 100만 원)은 바뀌지 않았습니다. 2026-12-25 공포 법령 기준.'
OGDESC = '조세특례제한법 제100조의3①2호·제100조의5①(2027.1.1. 시행), 법률 제22152호 부칙 제61조'
TAGS = ['근로장려금', '자녀장려금', '2027세법개정', '맞벌이', '프리랜서', '부산세무사']
ALTS = ['근로장려금 2027 개정 (표지)', '근로장려금 2027 개정 (상담 질문)', '근로장려금 2027 개정 (소득기준)', '근로장려금 2027 개정 (O·X 퀴즈)', '근로장려금 2027 개정 (계산 예시)', '근로장려금 2027 개정 (최대 지급액)', '근로장려금 2027 개정 (상담 안내)']

BODY = """<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
일하는 저소득 가구에 현금으로 지급하는 <b>근로장려금</b>의 기준이 넓어집니다. <b>2026년 12월 22일 공포된 개정 조세특례제한법</b>으로 <b>2027년 1월 1일 이후 시작하는 과세기간에 번 소득</b>(2027년 소득분, 2028년 신청)부터 <b>소득기준이 오르고 최대 지급액도 늘어납니다</b>. 지금까지 "소득이 조금 넘어서 못 받았다"는 분들도 다시 확인해 보실 만합니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li>부부 합산 연간 총소득 기준이 <b>단독 2,600만 원·홑벌이 3,700만 원·맞벌이 5,200만 원 미만</b>으로 오릅니다(종전 2,200만·3,200만·4,400만 원).</li><li>최대 지급액이 <b>단독 180만 원·홑벌이 310만 원·맞벌이 360만 원</b>으로 늘어납니다(종전 165만·285만·330만 원).</li><li><b>2026년 소득분</b>(2027년 5월 신청)은 <b>종전 기준</b>이고, 재산 2억 4천만 원 미만 요건과 <b>자녀장려금</b>은 그대로입니다.</li></ol>
<div class="small" style="margin-top:8px">(조세특례제한법 제100조의3①2호·제100조의5①, 법률 제22152호(2026. 12. 22. 공포) 부칙 제1조·제61조 / 2026-12-25 공포 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"부부가 같이 일해서 작년엔 4,600만 원쯤 벌었더니 근로장려금 대상이 아니라고 하더라고요. 이제는 받을 수 있나요?"</div>

<h2>1. 소득기준이 이렇게 오릅니다</h2>
<div class="tbl"><table>
<tr><th>가구 구분</th><th>2026년 소득분까지<br>(총소득기준)</th><th>2027년 소득분부터<br>(총소득기준)</th></tr>
<tr><td>단독가구</td><td>2,200만 원 미만</td><td><b>2,600만 원 미만</b></td></tr>
<tr><td>홑벌이 가구</td><td>3,200만 원 미만</td><td><b>3,700만 원 미만</b></td></tr>
<tr><td>맞벌이 가구</td><td>4,400만 원 미만</td><td><b>5,200만 원 미만</b></td></tr>
<tr><td>재산(가구원 합계)</td><td colspan="2">2억 4천만 원 미만 — 변동 없음(1억 7천만 원 이상이면 50%만 지급)</td></tr>
</table></div>
<p class="small">※ 단독가구는 배우자·부양자녀·70세 이상 등 요건을 갖춘 부모님이 없는 가구, 홑벌이는 배우자의 총급여액 등이 300만 원 미만이거나 배우자 없이 부양자녀·요건을 갖춘 부모님이 있는 가구, 맞벌이는 부부 각각의 총급여액 등이 300만 원 이상인 가구입니다(조특법 제100조의3⑤). "연간 총소득"에는 근로·사업소득뿐 아니라 이자·배당·연금·기타소득 등도 들어가므로 시행령 기준을 함께 보셔야 합니다.</p>

<h2>2. 최대 지급액과 계산 구간</h2>
<div class="tbl"><table>
<tr><th>가구 구분</th><th>2026년 소득분까지</th><th>2027년 소득분부터</th></tr>
<tr><td>단독가구</td><td>최대 165만 원<br>(총급여액 등 400만~900만 원)</td><td><b>최대 180만 원</b><br>(400만~900만 원), 900만 원부터 줄어 2,600만 원에서 0</td></tr>
<tr><td>홑벌이 가구</td><td>최대 285만 원<br>(700만~1,400만 원)</td><td><b>최대 310만 원</b><br>(700만~1,400만 원), 1,400만 원부터 줄어 3,700만 원에서 0</td></tr>
<tr><td>맞벌이 가구</td><td>최대 330만 원<br>(800만~1,700만 원)</td><td><b>최대 360만 원</b><br>(800만~<b>1,800만 원</b>), 1,800만 원부터 줄어 5,200만 원에서 0</td></tr>
</table></div>

<h2>3. 계산 예시 (가상 사례)</h2>
<p>재산은 1억 7천만 원 미만이고, 다른 소득 없이 근로·사업소득만 있어 연간 총소득과 총급여액 등이 같다고 가정한 금액입니다.</p>
<div class="tbl"><table>
<tr><th>가구·총급여액 등</th><th>종전 기준</th><th>2027년 소득분부터</th></tr>
<tr><td>단독가구 1,500만 원</td><td>약 89만 원</td><td><b>약 116만 원</b></td></tr>
<tr><td>홑벌이 가구 2,500만 원</td><td>약 111만 원</td><td><b>약 162만 원</b></td></tr>
<tr><td>맞벌이 가구 4,800만 원</td><td>0원(기준 초과)</td><td><b>약 42만 원</b></td></tr>
</table></div>
<p class="small">※ 조특법 제100조의5①의 계산식으로 python 계산·검산한 가상 사례입니다(예: 맞벌이 360만 − (4,800만 − 1,800만) × 360/3,400 ≈ 42만 원). 실제 지급액은 시행령의 근로장려금산정표(구간별 금액)로 정해지고, 체납액 충당·신청 시기(기한 후 신청은 감액) 등에 따라 달라질 수 있습니다. 개정에 맞춘 시행령 산정표는 아직 나오지 않았습니다(2026-12-25 기준).</p>

<h2>4. 언제부터, 무엇이 그대로인가요</h2>
<ul class="check">
<li>☐ <b>2026년 소득분</b>(2027년 5월 정기 신청·2026년 하반기 반기 신청분)은 <b>종전 기준</b>으로 판단합니다(부칙 제61조).</li>
<li>☐ <b>2027년 소득분</b>부터 새 기준 — 근로소득자 반기 신청은 2027년 상반기분부터, 정기 신청은 2028년 5월입니다.</li>
<li>☐ <b>자녀장려금</b>(부부 합산 총소득 7천만 원 미만, 자녀 1명당 최대 100만 원)은 이번에 바뀌지 않았습니다(조특법 제100조의28·제100조의29). 지금 기준은 <a href="/column/264-earned-income-child-tax-credit.html">칼럼 264</a>에서 보실 수 있습니다.</li>
<li>☐ 사업소득이 있는 분은 종합소득세 신고와 장려금 신청을 함께 챙기세요. 국세청 안내문을 못 받았더라도 요건이 되면 직접 신청할 수 있습니다.</li>
</ul>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>부부의 근로소득 원천징수영수증·사업소득 자료</td><td>총급여액 등·연간 총소득</td></tr>
<tr><td>주민등록등본·가족관계증명서</td><td>가구 구분(단독·홑벌이·맞벌이)</td></tr>
<tr><td>재산 내역(주택·전세보증금·예금·자동차)</td><td>2억 4천만 원·1억 7천만 원 기준</td></tr>
</table></div>
""" + _CTA

BASIS = '2026.12.25 공포 법령 기준'
def HD(): return '<div class="ver">2026 Ver.</div><div class="brand"><img src="mark.png">세무법인 인성</div>'
def FT(n, basis=True, law=''): return (f'<div class="basis">{law + " · " if law else ""}{BASIS}</div>' if basis else '') + f'<div class="pg">{n} / 7</div>'

CARDS = [
f"""<div class="c bg-sunset">{HD()}
<div class="bokeh" style="left:90px;top:220px;width:120px;height:120px;background:#ffe3b0;opacity:.3"></div>
<div class="bokeh" style="left:860px;top:260px;width:90px;height:90px;background:#ffd0e0;opacity:.35"></div>
<div class="cv-glow"></div>
<img class="ch" src="ch/wow-piggy.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">2027년 소득분부터</div><div class="t">근로장려금<br>기준이 넓어져요</div><div class="series">종합소득세 절세 series 42편</div></div>
{FT(1, False)}</div>""",
f"""<div class="c dk bg-cream">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#a0522d">맞벌이 부부의 질문</div>
<div class="bub" style="left:60px;top:240px;width:840px"><div class="who">김○○ 님</div><div class="say">둘이 합쳐 4,600만 원,<br>작년엔 안 됐는데<br><span class="mk">이제는요?</span></div></div>
<div class="bub r" style="right:60px;top:690px;width:680px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">2027년 소득분부터<br><span class="hl">5,200만 원 미만</span>이면 OK</div></div>
<img class="ch" src="ch/smile-wave.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#a0522d">기준 보기 →</div>
{FT(2, False)}</div>""",
f"""<div class="c bg-navy">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">부부 합산 연간 총소득</div><div class="h1" style="margin-top:8px">소득기준 ↑</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#e0463c">단</div><div class="tx">단독 2,200만 →<br><span style="color:#c0392b">2,600만 원 미만</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">홑</div><div class="tx">홑벌이 3,200만 →<br><span style="color:#1b5fa8">3,700만 원 미만</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">맞</div><div class="tx">맞벌이 4,400만 →<br><span style="color:#1f8a57">5,200만 원 미만</span></div></div>
</div>
{FT(3, True, '조특법 제100조의3①2호')}</div>""",
f"""<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:60px;font-weight:900;line-height:1.3;letter-spacing:-2px">내년 5월에 신청하는<br>2026년 소득분도<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">새 기준이다?</span></div>
<div class="ox x" style="left:60px;top:640px"></div>
<img class="ch" src="ch/wow-none.svg" style="left:470px;top:620px;width:460px">
<div class="note" style="top:1020px">정답은 <b class="hl" style="font-weight:900">X</b>! 2026년 소득분은 종전 기준,<br><b style="font-weight:900">2027년 소득분부터</b> 새 기준이에요.</div>
{FT(4, True, '부칙 제61조')}</div>""",
f"""<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">맞벌이, 총급여액 등 4,800만 원 (가상)</div><div class="h1" style="font-size:62px;margin-top:6px">근로장려금</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>종전 기준</small><b style="color:#ff5c8a;font-size:58px">0원</b></div><div class="op">→</div><div class="bx"><small>2027년 소득분</small><b style="color:#2fa36b;font-size:58px">약 42만</b></div></div>
<div class="total" style="top:610px"><small>360만 − 3,000만 × 360/3,400</small><b>약 42만 원</b><span>재산 1.7억 원 미만 가정</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e">실제 금액은<br><b style="color:#e0463c">시행령 산정표</b>로 정해져요</div>
{FT(5, True, '조특법 제100조의5①3호')}</div>""",
f"""<div class="c bg-night">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:34px">2027년 소득분부터</div><div class="h1" style="margin-top:8px">최대 지급액 ↑</div></div>
<div class="rows" style="top:390px">
 <div class="row"><div class="ic" style="background:#e0463c">단</div><div class="tx">단독 165만 →<br><span style="color:#c0392b">180만 원</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">홑</div><div class="tx">홑벌이 285만 →<br><span style="color:#1b5fa8">310만 원</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">맞</div><div class="tx">맞벌이 330만 →<br><span style="color:#1f8a57">360만 원</span></div></div>
</div>
{FT(6, True, '조특법 제100조의5①')}</div>""",
CTA('근로장려금 받을 수 있을지,', '<span class="hl">미리</span> 확인해 보세요!', '2026.12.25'),
]
