import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]
CTA = runpy.run_path(os.path.join(_D, 'cta.py'))['CTA']

NUM = 399
SLUG = 'family-business-inherited-shares-deemed-dividend-2027'
CAT = '상속세'
DATE = '2026-12-25'
TITLE = '가업상속공제를 받은 회사 주식, 나중에 회사가 사들여 소각하거나 청산하면 — 2027년부터는 의제배당을 계산할 때도 "피상속인 취득가액"을 반영합니다(양도세와 같은 방식)'
DESC = '2026.12.22. 개정 소득세법 제17조제5항제2호(2027.1.1. 이후 발생하는 의제배당부터, 부칙 제6조)에 따라 가업상속공제가 적용된 주식·출자지분의 소각·감자, 자기주식 취득, 해산 잔여재산 분배, 합병·분할로 의제배당을 계산할 때 그 주식의 취득에 사용한 금액은 제97조의2제4항에 따라 "피상속인의 취득가액 × 가업상속공제적용률 + 상속개시일 현재 가액 × (1 − 가업상속공제적용률)"로 봅니다. 취득에 사용한 금액이 불분명하면 액면가액으로 봅니다(같은 항 제1호). 2026-12-25 공포 법령 기준.'
OGDESC = '소득세법 제17조제2항·제5항(2026.12.22. 개정, 2027.1.1. 시행), 제97조의2제4항, 부칙 제6조'
TAGS = ['가업상속공제', '의제배당', '주식소각', '세법개정2027', '가업승계', '부산세무사']
ALTS = ['가업상속 주식 의제배당 (표지)', '가업상속 주식 의제배당 (상담 질문)', '가업상속 주식 의제배당 (적용 상황)', '가업상속 주식 의제배당 (O·X 퀴즈)', '가업상속 주식 의제배당 (계산 예시)', '가업상속 주식 의제배당 (바뀌는 점)', '가업상속 주식 의제배당 (상담 안내)']

BODY = """<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
<b>가업상속공제</b>는 상속세를 크게 줄여 주는 대신, 나중에 그 재산을 처분할 때 <b>피상속인이 처음 산 가격</b>을 기준으로 세금을 매기도록 되어 있습니다(양도소득세, <a href="/column/57-family-business-inheritance-deduction.html">칼럼 57</a>). 그런데 주식을 팔지 않고 <b>회사가 주식을 사들여 소각</b>하거나 <b>청산</b>해 돈을 받으면 양도소득이 아니라 <b>의제배당(배당소득)</b>이 됩니다. 2027년부터는 이 의제배당을 계산할 때도 <b>같은 방식</b>을 적용합니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li>가업상속공제를 받은 주식으로 <b>소각·감자, 자기주식 취득, 청산, 합병·분할</b>에 따른 의제배당이 생기면, 2027.1.1. 이후 발생분부터 취득가액을 특례로 계산합니다.</li><li>취득가액 = <b>피상속인 취득가액 × 가업상속공제적용률</b> + <b>상속개시일 가액 × (1 − 적용률)</b>입니다. 공제를 많이 받을수록 취득가액이 낮아져 의제배당이 커집니다.</li><li>주식 취득에 쓴 금액이 <b>불분명</b>하면 <b>액면가액</b>(무액면주식은 취득일 당시 자본금 ÷ 발행주식총수)으로 봅니다.</li></ol>
<div class="small" style="margin-top:8px">(소득세법 제17조제2항·제5항(2026.12.22. 개정, 2027.1.1. 시행), 제97조의2제4항, 부칙 제6조 / 2026-12-25 공포 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"아버지 회사를 물려받으며 가업상속공제를 받았습니다. 몇 년 뒤 회사가 제 주식 일부를 사들여 소각하려고 하는데, 세금은 어떻게 계산되나요?"</div>

<h2>1. 언제 적용되나요?</h2>
<div class="tbl"><table>
<tr><th>의제배당 사유</th><th>근거</th></tr>
<tr><td>주식 <b>소각·자본 감소</b>로 받는 금전 등</td><td>소득세법 제17조②1호</td></tr>
<tr><td>법인의 <b>자기주식 취득</b>에 따른 의제배당(2027 신설)</td><td>같은 항 1호의2</td></tr>
<tr><td>법인 <b>해산</b>에 따른 잔여재산 분배</td><td>같은 항 3호</td></tr>
<tr><td><b>합병·분할</b>로 받는 주식·금전</td><td>같은 항 4호·6호</td></tr>
</table></div>
<p class="small">※ 위 경우 "주식 취득에 사용한 금액"을 제17조⑤에 따라 계산합니다. 2027.1.1. 이후 <b>의제배당이 발생하는 경우</b>부터 적용합니다(부칙 제6조). 자기주식 관련 개정은 <a href="/column/346-treasury-stock-deemed-dividend-2027.html">칼럼 346</a>을 보세요.</p>

<h2>2. 계산 예시 (가상 사례)</h2>
<p>아버지가 <b>1억 원</b>에 취득한 주식을 상속받았고, 상속개시일 현재 평가액은 <b>20억 원</b>, 가업상속공제적용률은 <b>50%</b>라고 가정합니다. 이후 회사가 이 주식을 <b>25억 원</b>에 사들여 소각합니다.</p>
<div class="tbl"><table>
<tr><th>구분</th><th>계산</th><th>금액</th></tr>
<tr><td>① 피상속인 취득가액 × 적용률</td><td>1억 × 50%</td><td>5,000만 원</td></tr>
<tr><td>② 상속개시일 가액 × (1 − 적용률)</td><td>20억 × 50%</td><td>10억 원</td></tr>
<tr><td>취득가액(①+②)</td><td></td><td><b>10억 5,000만 원</b></td></tr>
<tr><td>의제배당(배당소득)</td><td>25억 − 10억 5,000만</td><td><b>14억 5,000만 원</b></td></tr>
</table></div>
<p class="small">※ python으로 계산·검산한 가상 사례입니다. 가업상속공제적용률의 구체적 계산은 시행령으로 정합니다(제97조의2⑤). 의제배당은 배당소득으로 원천징수되고 금융소득 종합과세 대상이 될 수 있습니다(<a href="/column/60-financial-income-comprehensive-tax.html">칼럼 60</a>).</p>

<h2>3. 무엇이 달라지나요?</h2>
<ul>
<li>지금까지 법에는 가업상속 주식을 <b>팔 때(양도)</b>의 취득가액 특례(제97조의2④)만 있었고, 2027년부터 <b>의제배당</b>에도 같은 계산을 쓰도록 명시했습니다.</li>
<li>따라서 가업상속공제를 받은 주식은 <b>양도하든 소각·청산하든</b> 피상속인 취득가액이 세금 계산에 반영됩니다.</li>
<li>사후관리 위반으로 상속세를 추징할 때, 이 특례로 이미 낸(낼) <b>의제배당 소득세·양도소득세</b>가 있으면 대통령령으로 계산한 소득세 상당액을 상속세 산출세액에서 공제합니다(상증법 제18조의2⑩, 2026.12.22. 개정, 2027.1.1. 이후 부과분).</li>
<li>가업상속공제 자체의 2027.7.1. 개편 내용은 <a href="/column/336-family-business-inheritance-deduction-2027-reform.html">칼럼 336</a>을 보세요.</li>
</ul>

<h2>4. 챙겨 두실 것</h2>
<ul class="check">
<li>☐ <b>피상속인의 주식 취득가액</b>(설립 출자·증자 납입 내역)을 찾아 보관하세요.</li>
<li>☐ 상속세 결정서에서 <b>가업상속공제액과 가업상속재산가액</b>을 확인하세요.</li>
<li>☐ 회사의 <b>자기주식 취득·소각·청산 계획</b>이 있으면 실행 전에 의제배당 금액을 계산해 보세요.</li>
<li>☐ 가업상속공제 사후관리 기간 중 지분 감소는 <b>상속세 추징</b>과도 연결되니 함께 검토하세요.</li>
</ul>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>상속세 신고서·결정 통지서</td><td>가업상속공제액·적용률</td></tr>
<tr><td>주주명부·주식변동상황명세서</td><td>피상속인 취득 내역</td></tr>
<tr><td>소각·감자·청산 결의 자료</td><td>지급 금액·시기</td></tr>
</table></div>
""" + _CTA

BASIS = '2026.12.25 현행 법령 기준'
def HD(): return '<div class="ver">2026 Ver.</div><div class="brand"><img src="mark.png">세무법인 인성</div>'
def FT(n, basis=True, law=''): return (f'<div class="basis">{law + " · " if law else ""}{BASIS}</div>' if basis else '') + f'<div class="pg">{n} / 7</div>'

CARDS = [
f"""<div class="c bg-night">{HD()}
<div class="bokeh" style="left:90px;top:220px;width:120px;height:120px;background:#ffe3b0;opacity:.25"></div>
<div class="bokeh" style="left:860px;top:260px;width:90px;height:90px;background:#bfe3ff;opacity:.3"></div>
<div class="cv-glow"></div>
<img class="ch" src="ch/wink-calc.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">가업상속공제 받은 주식</div><div class="t">소각·청산 때도<br>피상속인 취득가액</div><div class="series">세법 개정 series 33편</div></div>
{FT(1, False)}</div>""",
f"""<div class="c dk bg-cream">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#a0522d">대표님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:840px"><div class="who">장○○ 대표님</div><div class="say">가업상속공제 받은 주식을<br>회사가 사서 소각해요.<br><span class="mk">세금 계산은요?</span></div></div>
<div class="bub r" style="right:60px;top:690px;width:680px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">2027년부터<br><span class="hl">의제배당</span>도 특례 계산</div></div>
<img class="ch" src="ch/smile-thumb.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#a0522d">적용 상황 →</div>
{FT(2, False)}</div>""",
f"""<div class="c bg-navy">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">이럴 때 적용돼요</div><div class="h1" style="margin-top:8px">의제배당 사유</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#3d8bff">①</div><div class="tx">주식 소각·감자<br><span style="color:#1b5fa8">자기주식 취득</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">②</div><div class="tx">법인 해산<br><span style="color:#1f8a57">잔여재산 분배</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">합병·분할로<br><span style="color:#c0392b">받는 대가</span></div></div>
</div>
{FT(3, True, '소득세법 제17조②·⑤')}</div>""",
f"""<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:60px;font-weight:900;line-height:1.3;letter-spacing:-2px">상속받은 주식의 취득가액은<br>언제나 상속 당시<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">평가액이다?</span></div>
<div class="ox x" style="left:60px;top:640px"></div>
<img class="ch" src="ch/wow-none.svg" style="left:470px;top:620px;width:460px">
<div class="note" style="top:1020px">정답은 <b class="hl" style="font-weight:900">X</b>! 가업상속공제분은<br><b style="font-weight:900">피상속인 취득가액</b>을 반영해요.</div>
{FT(4, True, '소득세법 제97조의2④')}</div>""",
f"""<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">피상속인 1억, 상속 20억, 적용률 50% (가상)</div><div class="h1" style="font-size:62px;margin-top:6px">취득가액</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>1억 × 50%</small><b style="font-size:54px">5,000만</b></div><div class="op">+</div><div class="bx"><small>20억 × 50%</small><b style="font-size:54px">10억</b></div></div>
<div class="total" style="top:610px"><small>25억에 소각 시 의제배당</small><b>14억 5,000만 원</b><span>취득가액 10억 5,000만 원</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e">공제를 많이 받을수록<br><b style="color:#e0463c">의제배당이 커져요</b></div>
{FT(5, True, '소득세법 제17조⑤2호, 제97조의2④')}</div>""",
f"""<div class="c bg-sunset">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:34px">2027년 1월 1일부터</div><div class="h1" style="margin-top:8px">바뀌는 점</div></div>
<div class="rows" style="top:390px">
 <div class="row"><div class="ic" style="background:#3d8bff">①</div><div class="tx">양도뿐 아니라<br><span style="color:#1b5fa8">의제배당에도 특례</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">②</div><div class="tx">2027년 이후<br><span style="color:#1f8a57">발생하는 의제배당부터</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">취득가액 불분명하면<br><span style="color:#c0392b">액면가액</span></div></div>
</div>
<div class="abs" style="left:60px;right:60px;top:1060px;font-size:34px;font-weight:800;color:#fff">소각·청산 전에 꼭 계산해 보세요!</div>
{FT(6, True, '소득세법 제17조⑤, 부칙 제6조')}</div>""",
CTA('가업 주식 소각·청산 전,', '<span class="hl">의제배당</span> 미리 계산!', '2026.12.25'),
]
