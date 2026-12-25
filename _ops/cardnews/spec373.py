import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]
CTA = runpy.run_path(os.path.join(_D, 'cta.py'))['CTA']

NUM = 373
SLUG = 'preschool-academy-education-credit-arts-only-2027'
CAT = '종합소득세'
DATE = '2026-12-25'
TITLE = '미취학 아이 학원비 교육비 공제, 2027년 지급분부터는 예능 학원·체육시설만 — 영어 등 예능이 아닌 학원비는 빠지고, 어린이집·유치원·태권도장 등은 그대로(1명당 연 300만 원 한도, 15%)'
DESC = '2026년 12월 22일 공포된 개정 소득세법(법률 제22151호) 제59조의4③1호라목으로 2027년 1월 1일 이후 지급하는 교육비부터 초등학교 취학 전 아동의 학원비는 "예능을 교습하는 학원으로서 대통령령으로 정하는 학원"에 낸 것만 교육비 세액공제 대상입니다. 어린이집, 대통령령으로 정하는 체육시설, 유치원(가목)은 그대로이고, 1명당 연 300만 원 한도·15% 공제율도 같습니다. 2026년까지 지급한 교육비는 종전 규정(부칙 제22조). 2026-12-25 공포 법령 기준.'
OGDESC = '소득세법 제59조의4③1호라목(2027.1.1. 시행), 법률 제22151호 부칙 제22조'
TAGS = ['교육비세액공제', '미취학아동', '학원비', '연말정산', '2027세법개정', '부산세무사']
ALTS = ['미취학 학원비 공제 변경 (표지)', '미취학 학원비 공제 변경 (상담 질문)', '미취학 학원비 공제 변경 (바뀌는 것)', '미취학 학원비 공제 변경 (O·X 퀴즈)', '미취학 학원비 공제 변경 (계산 예시)', '미취학 학원비 공제 변경 (챙길 것)', '미취학 학원비 공제 변경 (상담 안내)']

BODY = """<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
연말정산 교육비 세액공제에서는 초등학교에 들어가기 전 아이의 <b>학원비</b>도 공제받을 수 있었습니다(<a href="/column/200-education-expense-tax-credit-2026.html">칼럼 200</a>). 그런데 <b>2026년 12월 22일 공포된 개정 소득세법</b>으로 <b>2027년 1월 1일 이후 내는 학원비</b>부터는 <b>예능을 가르치는 학원</b>(시행령으로 정함)에 낸 것만 공제됩니다. 초등 1·2학년 예체능 학원비 공제와 기준을 맞춘 것입니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li>취학 전 아동 학원비는 <b>2027년 지급분부터 "예능 학원"</b>에 낸 것만 교육비 세액공제 대상입니다. 영어 등 예능이 아닌 학원비는 빠집니다.</li><li><b>어린이집·유치원 비용</b>과 시행령으로 정하는 <b>체육시설</b>(태권도장 등) 수강료는 그대로 공제됩니다.</li><li>공제율 15%, 1명당 연 300만 원 한도는 같고, <b>2026년에 낸 학원비</b>는 종전대로 2027년 2월 연말정산에서 공제됩니다(부칙 제22조).</li></ol>
<div class="small" style="margin-top:8px">(소득세법 제59조의4③1호라목·마목, 법률 제22151호(2026. 12. 22. 공포) 부칙 제1조·제22조 / 2026-12-25 공포 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"여섯 살 아이가 영어학원이랑 태권도를 다녀요. 내년에도 학원비를 연말정산에서 공제받을 수 있나요?"</div>

<h2>1. 무엇이 바뀌나요</h2>
<div class="tbl"><table>
<tr><th>취학 전 아동 교육비</th><th>2026년 지급분까지</th><th>2027년 지급분부터</th></tr>
<tr><td>유치원(유아교육법)</td><td>공제</td><td>공제(변동 없음)</td></tr>
<tr><td>어린이집(영유아보육법)</td><td>공제</td><td>공제(변동 없음)</td></tr>
<tr><td>학원(학원법)</td><td>학원 종류 제한 없이 공제(시행령으로 정한 금액)</td><td><b>예능을 교습하는 학원으로서 시행령으로 정하는 학원만</b></td></tr>
<tr><td>체육시설(시행령으로 정함)</td><td>공제</td><td>공제(변동 없음)</td></tr>
<tr><td>한도·공제율</td><td colspan="2">1명당 연 300만 원 한도, 15% 세액공제 — 변동 없음</td></tr>
</table></div>
<p class="small">※ "예능 학원"의 구체적 범위는 시행령으로 정하는데, 2026-12-25 현재 개정 시행령은 아직 나오지 않았습니다. 학원·체육시설은 월 단위로 주 1회 이상 이용하는 경우 등 시행령으로 정하는 금액만 공제되는 점은 종전과 같습니다. 초등 1·2학년(9세 미만 포함) 예체능 학원비 공제(마목)는 그대로입니다.</p>

<h2>2. 계산 예시 (가상 사례)</h2>
<p>6세 아이가 영어학원(월 50만 원)과 태권도장(월 15만 원)을 1년 내내 다닌다고 가정하면,</p>
<div class="tbl"><table>
<tr><th>구분</th><th>2026년 지급분</th><th>2027년 지급분</th></tr>
<tr><td>공제 대상 교육비</td><td>영어 600만 + 태권도 180만 = 780만 → 한도 300만 원</td><td>태권도 180만 원</td></tr>
<tr><td>교육비 세액공제(15%)</td><td><b>45만 원</b></td><td><b>27만 원</b></td></tr>
</table></div>
<p class="small">※ python으로 계산·검산한 가상 사례입니다. 실제 공제액은 산출세액 범위 안에서 다른 세액공제와 함께 적용되며, 태권도장 등이 시행령의 체육시설 요건을 갖춰야 합니다.</p>

<h2>3. 챙겨 두실 것</h2>
<ul class="check">
<li>☐ <b>2026년에 낸 학원비</b>는 종전대로 공제되니 2027년 2월 연말정산 때 학원 <b>교육비 납입증명서</b>를 꼭 받아 두세요(간소화 자료에 안 나오는 경우가 많습니다).</li>
<li>☐ 2027년부터는 아이 학원이 <b>예능 학원인지</b> 확인하세요(시행령이 나오면 다시 안내드리겠습니다).</li>
<li>☐ 어린이집·유치원 비용, 태권도장·수영장 등 체육시설 수강료는 계속 공제됩니다.</li>
<li>☐ 교육비 공제는 근로소득자가 받는 공제입니다. 맞벌이라면 아이를 기본공제로 올린 쪽이 받습니다.</li>
</ul>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>학원·체육시설 교육비 납입증명서</td><td>지급 연도·금액, 학원 종류</td></tr>
<tr><td>어린이집·유치원 납입 내역</td><td>공제 대상 교육비</td></tr>
<tr><td>연말정산 간소화 자료</td><td>누락된 교육비</td></tr>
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
<img class="ch" src="ch/wow-doc.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">미취학 아이 학원비 공제</div><div class="t">2027년부터<br>예능 학원만</div><div class="series">종합소득세 절세 series 46편</div></div>
{FT(1, False)}</div>""",
f"""<div class="c dk bg-cream">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#a0522d">여섯 살 아이 엄마의 질문</div>
<div class="bub" style="left:60px;top:240px;width:840px"><div class="who">정○○ 님</div><div class="say">영어학원·태권도 학원비,<br>내년에도<br><span class="mk">공제되나요?</span></div></div>
<div class="bub r" style="right:60px;top:690px;width:680px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">태권도는 OK,<br>영어학원은 <span class="hl">빠져요</span></div></div>
<img class="ch" src="ch/smile-wave.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#a0522d">바뀌는 것 →</div>
{FT(2, False)}</div>""",
f"""<div class="c bg-navy">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">취학 전 아동, 2027년 지급분부터</div><div class="h1" style="margin-top:8px">공제 대상</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#2fa36b">O</div><div class="tx">어린이집·유치원<br><span style="color:#1f8a57">그대로 공제</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">O</div><div class="tx">예능 학원·체육시설<br><span style="color:#1b5fa8">그대로 공제</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">X</div><div class="tx">그 밖의 학원<br><span style="color:#c0392b">공제 대상에서 제외</span></div></div>
</div>
{FT(3, True, '소득세법 제59조의4③1호라목')}</div>""",
f"""<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:60px;font-weight:900;line-height:1.3;letter-spacing:-2px">2026년에 낸<br>영어학원비도<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">공제가 안 된다?</span></div>
<div class="ox x" style="left:60px;top:640px"></div>
<img class="ch" src="ch/wow-none.svg" style="left:470px;top:620px;width:460px">
<div class="note" style="top:1020px">정답은 <b class="hl" style="font-weight:900">X</b>! 2026년 지급분은 종전대로<br><b style="font-weight:900">2027년 2월 연말정산</b>에서 공제돼요.</div>
{FT(4, True, '부칙 제22조')}</div>""",
f"""<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">영어 월 50만 + 태권도 월 15만 (가상)</div><div class="h1" style="font-size:62px;margin-top:6px">교육비 세액공제</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>2026년 지급분</small><b style="color:#2fa36b;font-size:58px">45만</b></div><div class="op">→</div><div class="bx"><small>2027년 지급분</small><b style="color:#ff5c8a;font-size:58px">27만</b></div></div>
<div class="total" style="top:610px"><small>태권도 180만 원 × 15%</small><b>27만 원</b><span>1명당 한도 300만 원</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e">예능 학원 범위는<br><b style="color:#e0463c">시행령</b>으로 정해져요</div>
{FT(5, True, '소득세법 제59조의4③')}</div>""",
f"""<div class="c bg-night">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:34px">연말정산 전에</div><div class="h1" style="margin-top:8px">이렇게 준비</div></div>
<div class="rows" style="top:390px">
 <div class="row"><div class="ic" style="background:#2fa36b">①</div><div class="tx">2026년 학원비<br><span style="color:#1f8a57">납입증명서 받기</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">2027년 학원<br><span style="color:#1b5fa8">예능 학원인지 확인</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">체육시설 수강료<br><span style="color:#c0392b">계속 공제</span></div></div>
</div>
{FT(6, True, '소득세법 제59조의4③, 부칙 제22조')}</div>""",
CTA('아이 교육비 공제,', '<span class="hl">빠짐없이</span> 챙기세요!', '2026.12.25'),
]
