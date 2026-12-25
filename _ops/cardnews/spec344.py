import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]
CTA = runpy.run_path(os.path.join(_D, 'cta.py'))['CTA']

NUM = 344
SLUG = 'hometown-love-donation-credit-regional-2027'
CAT = '종합소득세'
DATE = '2026-12-25'
TITLE = '2027년 고향사랑기부금부터 세액공제가 지역별로 달라집니다 — 10만 원까지는 전액(110분의 100) 그대로, 10만~20만 원 구간은 40% 또는 50%, 20만 원 초과분은 15% 또는 25%(4권역), 여러 곳에 기부하면 합계로 계산'
DESC = '2026년 12월 22일 공포된 개정 조세특례제한법(법률 제22152호) 제58조로 2027년 1월 1일 이후 기부하는 고향사랑기부금의 세액공제율이 기부 대상 지방자치단체가 속한 지방우대권역에 따라 달라집니다. 10만 원 이하는 110분의 100 그대로, 10만 원 초과 20만 원 이하 부분은 1·2권역 등 40%·3·4권역 등 50%, 20만 원 초과 2천만 원 이하 부분은 1~3권역 등 15%·4권역 등 25%(특별재난지역 30%). 둘 이상의 지자체에 기부하면 합계액 기준. 권역별 지역은 대통령령으로 정하며, 2026년 기부분은 종전 규정(부칙 제51조). 2026-12-25 공포 법령 기준.'
OGDESC = '조세특례제한법 제58조①④(2027.1.1. 시행), 법률 제22152호 부칙 제51조'
TAGS = ['고향사랑기부금', '기부금세액공제', '연말정산', '지방우대권역', '2027세법개정', '부산세무사']
ALTS = ['고향사랑기부금 2027 (표지)', '고향사랑기부금 2027 (상담 질문)', '고향사랑기부금 2027 (구간별 공제율)', '고향사랑기부금 2027 (O·X 퀴즈)', '고향사랑기부금 2027 (계산 예시)', '고향사랑기부금 2027 (챙길 것)', '고향사랑기부금 2027 (상담 안내)']

BODY = """<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
2026년부터 10만~20만 원 구간 공제율이 40%로 오른 <b>고향사랑기부금 세액공제</b>(2026년 기준은 <a href="/column/211-hometown-love-donation-credit-2026.html">칼럼 211</a>)가 <b>2027년 1월 1일 기부분</b>부터 한 번 더 바뀝니다. <b>2026년 12월 22일 공포된 개정 조세특례제한법</b>으로, 이제는 <b>어느 지역(지방우대권역)의 지방자치단체에 기부하느냐</b>에 따라 10만 원 초과분의 공제율이 달라집니다. 올해(2026년) 12월 31일까지 기부하신 금액은 지금 규정 그대로입니다(부칙 제51조).</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li><b>10만 원 이하</b>: 어느 지역이든 <b>기부금 × 110분의 100</b> 그대로(10만 원이면 90,909원).</li><li><b>10만 원 초과 20만 원 이하 부분</b>: 1·2권역 등 <b>40%</b>, 3·4권역 등 <b>50%</b>. <b>20만 원 초과 2천만 원 이하 부분</b>: 1~3권역 등 <b>15%</b>, 4권역 등 <b>25%</b>(특별재난지역 정해진 기간 내 기부는 30%).</li><li>한 해에 <b>여러 지자체</b>에 기부하면 <b>합계액</b>을 기준으로 계산합니다(적용 순서는 시행령). 어느 지자체가 몇 권역인지는 <b>시행령으로 정합니다</b>.</li></ol>
<div class="small" style="margin-top:8px">(조세특례제한법 제58조①④, 법률 제22152호(2026. 12. 22. 공포) 부칙 제1조·제51조 / 2026-12-25 공포 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"내년에도 고향사랑기부를 하려는데, 어느 지역에 하느냐에 따라 돌려받는 세금이 달라진다면서요?"</div>

<h2>1. 구간별 공제율이 이렇게 바뀝니다</h2>
<div class="tbl"><table>
<tr><th>기부 금액 구간</th><th>2026년 기부분</th><th>2027년 기부분부터</th></tr>
<tr><td>10만 원 이하</td><td>110분의 100</td><td>110분의 100 (같음)</td></tr>
<tr><td>10만 원 초과 20만 원 이하 부분</td><td>40%</td><td>1·2권역 등 <b>40%</b> / 3·4권역 등 <b>50%</b></td></tr>
<tr><td>20만 원 초과 2천만 원 이하 부분</td><td>15%</td><td>1·2권역 등, 3권역 등 <b>15%</b> / 4권역 등 <b>25%</b></td></tr>
<tr><td>특별재난지역 지자체(선포일부터 정해진 기간 내)</td><td>20만 원 초과분 30%</td><td>20만 원 초과분 <b>30%</b> (같음)</td></tr>
</table></div>
<p class="small">※ 조문은 "지방우대권역 중 1권역 및 2권역 등 대통령령으로 정하는 지역"처럼 구체적인 지역을 <b>대통령령(시행령)</b>에 맡기고 있습니다. 이 글을 쓰는 2026년 12월 25일 현재 이 부분 개정 시행령은 아직 공포되지 않았으므로, 기부하실 지자체가 몇 권역인지는 시행령 공포 후 확인하셔야 합니다. 시행령이 나오면 이 글에 보완하겠습니다.</p>

<h2>2. 그대로인 것</h2>
<div class="tbl"><table>
<tr><th>항목</th><th>내용</th><th>근거</th></tr>
<tr><td>공제 한도</td><td>종합소득산출세액이 한도</td><td>조특법 제58조②</td></tr>
<tr><td>사업자인 거주자</td><td>10만 원 이하는 세액공제, 10만 원 초과분은 이월결손금을 뺀 소득금액 범위에서 필요경비</td><td>같은 조 ① 단서·②</td></tr>
<tr><td>일반 기부금 공제와 중복</td><td>고향사랑기부금으로 공제받은 금액에는 소득세법 기부금 공제를 다시 적용하지 않음</td><td>같은 조 ③</td></tr>
<tr><td>기부 상한액</td><td>개인별 연간 2천만 원</td><td>고향사랑 기부금법 제8조③</td></tr>
<tr><td>기부할 수 있는 곳</td><td>내가 주민으로 있는 지자체에는 기부할 수 없음</td><td>같은 법 제4조①</td></tr>
<tr><td>답례품</td><td>매회 기부금액의 30% 이내</td><td>같은 법 시행령 제5조①</td></tr>
</table></div>

<h2>3. 계산 예시 (가상 사례)</h2>
<p>직장인 서○○ 님(가칭)이 2027년에 한 지자체에 고향사랑기부금을 기부한다고 가정하면, 소득세 세액공제액은 기부 대상 지자체의 권역에 따라 이렇게 달라집니다.</p>
<div class="tbl"><table>
<tr><th>기부금</th><th>1·2권역 등</th><th>3권역 등</th><th>4권역 등</th></tr>
<tr><td>100,000원</td><td>90,909원</td><td>90,909원</td><td>90,909원</td></tr>
<tr><td>200,000원</td><td>130,909원</td><td>140,909원</td><td>140,909원</td></tr>
<tr><td>300,000원</td><td>145,909원</td><td>155,909원</td><td><b>165,909원</b></td></tr>
<tr><td>500,000원</td><td>175,909원</td><td>185,909원</td><td><b>215,909원</b></td></tr>
<tr><td>1,000,000원</td><td>250,909원</td><td>260,909원</td><td><b>340,909원</b></td></tr>
</table></div>
<p class="small">※ python으로 계산·검산한 가상 사례입니다(원 미만 절사). 소득세 세액공제액만 표시했고, 산출세액이 공제액보다 충분히 크다고 가정했습니다. 지방소득세와 답례품은 별도입니다. 1·2권역 등의 금액은 2026년 기부분과 같습니다. 여러 지자체에 나누어 기부하면 합계액을 기준으로 계산하되, 어느 지자체 기부금부터 적용하는지는 시행령으로 정합니다.</p>

<h2>4. 챙겨 두실 것</h2>
<ul class="check">
<li>☐ 2026년 기부분은 12월 31일까지 기부해야 2026년 귀속(2027년 초 연말정산)에 반영되고, 지금 공제율이 적용됩니다.</li>
<li>☐ 2027년 기부 전에는 시행령으로 정해지는 <b>지자체별 권역</b>을 확인하세요.</li>
<li>☐ 10만 원까지는 어느 지역이든 같습니다. 차이는 10만 원을 넘는 부분에서 생깁니다.</li>
<li>☐ 산출세액이 적은 분은 공제를 다 못 받을 수 있으니 결정세액을 먼저 확인하세요.</li>
<li>☐ 사업자라면 10만 원 초과분은 세액공제가 아니라 필요경비로 처리됩니다.</li>
</ul>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>고향사랑기부금 영수증</td><td>기부일·금액·기부처(지자체)</td></tr>
<tr><td>연말정산 간소화 자료</td><td>다른 기부금, 결정세액</td></tr>
<tr><td>원천징수영수증(전년도)</td><td>산출세액 규모</td></tr>
</table></div>
""" + _CTA

BASIS = '2026.12.25 공포 법령 기준'
def HD(): return '<div class="ver">2026 Ver.</div><div class="brand"><img src="mark.png">세무법인 인성</div>'
def FT(n, basis=True, law=''): return (f'<div class="basis">{law + " · " if law else ""}{BASIS}</div>' if basis else '') + f'<div class="pg">{n} / 7</div>'

CARDS = [
f"""<div class="c bg-orange">{HD()}
<div class="bokeh" style="left:90px;top:220px;width:120px;height:120px;background:#ffe3b0;opacity:.3"></div>
<div class="bokeh" style="left:860px;top:260px;width:90px;height:90px;background:#fff0c0;opacity:.35"></div>
<div class="cv-glow"></div>
<img class="ch" src="ch/smile-piggy.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">2027년 기부분부터</div><div class="t">고향사랑기부금<br>지역별로 달라져요</div><div class="series">세법 개정 series 16편</div></div>
{FT(1, False)}</div>""",
f"""<div class="c dk bg-cream">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#a0522d">직장인의 질문</div>
<div class="bub" style="left:60px;top:240px;width:840px"><div class="who">서○○ 님</div><div class="say">고향사랑기부,<br>어디에 하느냐에<br><span class="mk">따라 달라요?</span></div></div>
<div class="bub r" style="right:60px;top:690px;width:680px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">2027년부터는<br><span class="hl">10만 원 초과분</span>이요</div></div>
<img class="ch" src="ch/smile-doc.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#a0522d">공제율 보기 →</div>
{FT(2, False)}</div>""",
f"""<div class="c bg-forest">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">2027년 기부분부터</div><div class="h1" style="margin-top:8px">구간별 공제율</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#2fa36b">①</div><div class="tx">10만 원까지<br><span style="color:#1f8a57">110분의 100 그대로</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">10만~20만 원<br><span style="color:#1b5fa8">40% · 50%(3·4권역)</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">20만 원 초과<br><span style="color:#c0392b">15% · 25%(4권역)</span></div></div>
</div>
{FT(3, True, '조특법 제58조①')}</div>""",
f"""<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:60px;font-weight:900;line-height:1.3;letter-spacing:-2px">10만 원만 기부해도<br>지역에 따라<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">공제가 다르다?</span></div>
<div class="ox x" style="left:60px;top:640px"></div>
<img class="ch" src="ch/wow-none.svg" style="left:470px;top:620px;width:460px">
<div class="note" style="top:1020px">정답은 <b class="hl" style="font-weight:900">X</b>! 10만 원까지는<br><b style="font-weight:900">어디든 90,909원</b>이에요.</div>
{FT(4, True, '조특법 제58조①1호')}</div>""",
f"""<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">50만 원 기부 (가상)</div><div class="h1" style="font-size:62px;margin-top:6px">소득세 세액공제</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>1·2권역 등</small><b style="color:#2fa36b;font-size:52px">175,909</b></div><div class="op">→</div><div class="bx"><small>4권역 등</small><b style="color:#ff5c8a;font-size:52px">215,909</b></div></div>
<div class="total" style="top:610px"><small>3권역 등은</small><b>185,909원</b><span>원 미만 절사 · 지방소득세 별도</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e">권역은<br><b style="color:#e0463c">시행령으로 정해요</b></div>
{FT(5, True, '조특법 제58조①')}</div>""",
f"""<div class="c bg-night">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:34px">이것만 챙기세요</div><div class="h1" style="margin-top:8px">기부 전 체크</div></div>
<div class="rows" style="top:390px">
 <div class="row"><div class="ic" style="background:#2fa36b">①</div><div class="tx">2026년분<br><span style="color:#1f8a57">12.31.까지 종전대로</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">여러 곳 기부<br><span style="color:#1b5fa8">합계액으로 계산</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">한도<br><span style="color:#c0392b">산출세액까지</span></div></div>
</div>
{FT(6, True, '조특법 제58조②④, 부칙 제51조')}</div>""",
CTA('고향사랑기부금,', '<span class="hl">권역</span>부터 확인하세요!', '2026.12.25'),
]
