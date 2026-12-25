import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]
CTA = runpy.run_path(os.path.join(_D, 'cta.py'))['CTA']

NUM = 387
SLUG = 'financial-assets-gift-valuation-deposit-dollar-fund'
CAT = '증여세'
DATE = '2026-12-25'
TITLE = '자녀 계좌로 예금·달러·펀드·주식을 옮겨 주신다면 — 증여재산은 이렇게 평가합니다(예금은 원금+이자−원천징수세액, 달러는 증여일 기준환율, 펀드·ETF는 기준가격, 국내 상장주식은 앞뒤 2개월 평균)'
DESC = '상속세 및 증여세법 제63조와 시행령 제52조의2·제58조제3항·제58조의4에 따라 예금은 증여일 현재 예입총액과 미수이자에서 원천징수세액 상당액을 뺀 금액, 외화자산은 증여일 기준환율 또는 재정환율로 환산한 금액, 집합투자증권(펀드·ETF)은 증여일 기준가격, 유가증권·코스닥시장 상장주식은 증여일 전후 각 2개월 종가 평균으로 평가합니다. 2026-12-25 현행 법령 기준.'
OGDESC = '상속세 및 증여세법 제63조제1항제1호가목·제4항, 시행령 제52조의2·제58조제3항·제58조의3·제58조의4'
TAGS = ['자녀증여', '증여재산평가', '달러증여', '펀드증여', '주식증여', '부산세무사']
ALTS = ['금융재산 증여 평가 (표지)', '금융재산 증여 평가 (상담 질문)', '금융재산 증여 평가 (재산별 평가)', '금융재산 증여 평가 (O·X 퀴즈)', '금융재산 증여 평가 (세금 예시)', '금융재산 증여 평가 (챙길 것)', '금융재산 증여 평가 (상담 안내)']

BODY = """<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
요즘은 자녀에게 집보다 <b>예금·달러·펀드·주식</b>을 먼저 넘겨 주시는 분이 많습니다. 금융재산은 금액이 분명해 보이지만, 세법은 재산 종류마다 <b>평가하는 날과 방법</b>을 따로 정해 두었습니다. 특히 <b>국내 상장주식은 증여한 날 주가가 아니라 앞뒤 2개월 평균</b>으로 평가하니, 신고 전에 꼭 확인하세요.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li><b>예금</b>은 증여일 현재 원금 + 이미 지난 미수이자 − 원천징수세액 상당액, <b>달러 등 외화</b>는 증여일의 <b>기준환율(재정환율)</b>로 환산합니다.</li><li><b>펀드·ETF(집합투자증권)</b>는 증여일 현재 거래소 기준가격 또는 운용사가 공고한 <b>기준가격</b>으로 평가합니다.</li><li><b>유가증권·코스닥시장 상장주식</b>은 증여일 <b>이전·이후 각 2개월 종가 평균</b>으로 평가하고, 최대주주 등은 할증될 수 있습니다.</li></ol>
<div class="small" style="margin-top:8px">(상속세 및 증여세법 제63조제1항제1호가목·제3항·제4항, 시행령 제52조의2·제58조제3항·제58조의4 / 2026-12-25 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"성인 아들 계좌로 제 달러예금 3만 달러와 펀드 3,000만 원을 옮겨 주려고 합니다. 증여세는 얼마로 신고해야 하나요?"</div>

<h2>1. 재산별 평가 방법</h2>
<div class="tbl"><table>
<tr><th>재산</th><th>평가 방법</th><th>근거</th></tr>
<tr><td>예금·적금</td><td>증여일 현재 <b>예입 총액 + 이미 지난 미수이자 − 원천징수세액 상당액</b></td><td>상증법 제63조④</td></tr>
<tr><td>달러 등 외화자산</td><td>증여일 현재 「외국환거래법」에 따른 <b>기준환율 또는 재정환율</b>로 환산</td><td>시행령 제58조의4</td></tr>
<tr><td>펀드·ETF(집합투자증권)</td><td>증여일 현재 <b>거래소 기준가격</b> 또는 운용사·투자회사가 산정·공고한 <b>기준가격</b>(없으면 환매가격 또는 가장 가까운 날의 기준가격)</td><td>시행령 제58조③</td></tr>
<tr><td>국내 상장주식(유가증권·코스닥시장)</td><td>증여일 <b>이전·이후 각 2개월</b> 동안의 매일 종가 <b>평균</b>(증여일이 토·공휴일이면 그 전날 기준)</td><td>상증법 제63조①1호가목, 시행령 제52조의2</td></tr>
<tr><td>최대주주 등의 주식</td><td>위 평가액에 <b>20% 가산</b>(중소기업 등 제외)</td><td>상증법 제63조③</td></tr>
</table></div>
<p class="small">※ 상장주식이라도 증여일 전후 2개월 안에 <b>매매거래 정지·관리종목 지정</b> 기간이 있으면 평균 규정이 아닌 다른 방법으로 평가합니다(시행령 제52조의2③). 평균 규정은 <b>유가증권시장·코스닥시장</b> 주식에 적용되므로 <b>해외 상장주식</b>은 따로 검토해야 합니다. 2028년부터 바뀌는 저PBR 상장주식 평가는 <a href="/column/341-low-pbr-listed-stock-valuation-2028.html">칼럼 341</a>을 보세요.</p>

<h2>2. 세금 예시 (가상 사례)</h2>
<p>성인 자녀에게 <b>달러예금 3만 달러</b>(증여일 기준환율 1달러 = 1,400원 가정, 미수이자 없음)와 <b>펀드 기준가격 3,000만 원</b>어치를 증여하고, 10년 안에 다른 증여가 없었다고 가정합니다.</p>
<div class="tbl"><table>
<tr><th>구분</th><th>금액</th></tr>
<tr><td>달러예금 평가액</td><td>3만 달러 × 1,400원 = 4,200만 원</td></tr>
<tr><td>펀드 평가액</td><td>3,000만 원</td></tr>
<tr><td>증여재산가액 합계</td><td>7,200만 원</td></tr>
<tr><td>증여재산공제(성인 자녀)</td><td>− 5,000만 원</td></tr>
<tr><td>과세표준</td><td>2,200만 원</td></tr>
<tr><td>산출세액(10%)</td><td>220만 원</td></tr>
<tr><td>신고세액공제 3% 후 납부세액</td><td><b>213만 4천 원</b></td></tr>
</table></div>
<p class="small">※ python으로 계산·검산한 가상 사례입니다. 환율은 예시일 뿐이니 실제로는 증여일의 「외국환거래법」상 기준환율(또는 재정환율)을 확인하세요. 미성년 자녀의 증여재산공제는 2,000만 원입니다(<a href="/column/03-gift-deduction-10year-rule.html">칼럼 03</a>).</p>

<h2>3. 주의할 점</h2>
<ul>
<li>국내 상장주식은 <b>증여 후 2개월 주가</b>까지 평균에 들어가므로, 증여 직후 주가가 크게 오르면 평가액도 올라갑니다. 신고기한(증여일이 속하는 달의 말일부터 3개월) 안에 평균을 확인해 신고하세요.</li>
<li>주가가 떨어져 다시 하고 싶다면 <b>신고기한 안에 반환</b>하는 방법이 있습니다(<a href="/column/25-gift-tax-deadline-return.html">칼럼 25</a>). 상장주식 평가 자세한 내용은 <a href="/column/102-listed-stock-crypto-gift-valuation.html">칼럼 102</a>를 보세요.</li>
<li>부모님 계좌에서 자녀 이름 계좌로 옮겨만 두고 실제로는 부모님이 관리하시면 <b>차명계좌</b> 문제가 생길 수 있습니다(<a href="/column/81-borrowed-name-account-gift.html">칼럼 81</a>).</li>
</ul>

<h2>4. 챙겨 두실 것</h2>
<ul class="check">
<li>☐ 증여일(이체일)의 <b>예금 잔액 증명·미수이자</b> 자료를 받아 두세요.</li>
<li>☐ 달러는 증여일의 <b>기준환율</b>을 캡처해 두세요.</li>
<li>☐ 펀드·ETF는 증여일 <b>기준가격</b>이 나온 잔고증명서를 받으세요.</li>
<li>☐ 국내 상장주식은 증여일 <b>앞뒤 2개월 종가</b>를 내려받아 평균을 계산하세요.</li>
<li>☐ 10년 안에 같은 분(부모님은 한 사람으로 봄)께 받은 증여가 있는지 확인하세요.</li>
</ul>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>이체 내역·잔고증명서</td><td>증여일·재산별 금액</td></tr>
<tr><td>기준환율·기준가격·종가 자료</td><td>평가액</td></tr>
<tr><td>10년 이내 증여 신고서</td><td>합산·공제 잔액</td></tr>
</table></div>
""" + _CTA

BASIS = '2026.12.25 현행 법령 기준'
def HD(): return '<div class="ver">2026 Ver.</div><div class="brand"><img src="mark.png">세무법인 인성</div>'
def FT(n, basis=True, law=''): return (f'<div class="basis">{law + " · " if law else ""}{BASIS}</div>' if basis else '') + f'<div class="pg">{n} / 7</div>'

CARDS = [
f"""<div class="c bg-night">{HD()}
<div class="bokeh" style="left:90px;top:220px;width:120px;height:120px;background:#bfe3ff;opacity:.25"></div>
<div class="bokeh" style="left:860px;top:260px;width:90px;height:90px;background:#ffe3b0;opacity:.3"></div>
<div class="cv-glow"></div>
<img class="ch" src="ch/wink-piggy.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">예금·달러·펀드·주식 증여</div><div class="t">재산마다<br>평가법이 달라요</div><div class="series">증여세 절세 series 20편</div></div>
{FT(1, False)}</div>""",
f"""<div class="c dk bg-cream">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#a0522d">고객님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:840px"><div class="who">강○○ 고객님</div><div class="say">아들에게 달러예금과<br>펀드를 넘기려 해요.<br><span class="mk">얼마로 신고하나요?</span></div></div>
<div class="bub r" style="right:60px;top:690px;width:680px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">달러는 <span class="hl">기준환율</span>,<br>펀드는 <span class="hl">기준가격</span>!</div></div>
<img class="ch" src="ch/smile-thumb.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#a0522d">평가법 보기 →</div>
{FT(2, False)}</div>""",
f"""<div class="c bg-navy">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">증여일 기준</div><div class="h1" style="margin-top:8px">재산별 평가</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#2fa36b">①</div><div class="tx">예금: 원금+이자<br><span style="color:#1f8a57">− 원천징수세액</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">달러: <span style="color:#1b5fa8">기준환율 환산</span><br>펀드·ETF: <span style="color:#1b5fa8">기준가격</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">국내 상장주식<br><span style="color:#c0392b">앞뒤 2개월 평균</span></div></div>
</div>
{FT(3, True, '상증법 제63조①④, 시행령 제58조③·제58조의4')}</div>""",
f"""<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:60px;font-weight:900;line-height:1.3;letter-spacing:-2px">상장회사 주식은<br>증여한 날 종가로<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">신고한다?</span></div>
<div class="ox x" style="left:60px;top:640px"></div>
<img class="ch" src="ch/wow-none.svg" style="left:470px;top:620px;width:460px">
<div class="note" style="top:1020px">정답은 <b class="hl" style="font-weight:900">X</b>! 국내 상장주식은<br><b style="font-weight:900">증여일 앞뒤 2개월 종가 평균</b>이에요.</div>
{FT(4, True, '상증법 제63조①1호가목')}</div>""",
f"""<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">3만 달러(1,400원 가정) + 펀드 3천만 (가상)</div><div class="h1" style="font-size:62px;margin-top:6px">증여세 계산</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>평가액 합계</small><b style="font-size:54px">7,200만</b></div><div class="op">−</div><div class="bx"><small>성인 자녀 공제</small><b style="font-size:54px">5,000만</b></div></div>
<div class="total" style="top:610px"><small>납부세액(신고세액공제 3% 후)</small><b>213만 4천 원</b><span>과세표준 2,200만 × 10%</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e">미성년 자녀는<br><b style="color:#e0463c">공제 2,000만 원</b></div>
{FT(5, True, '상증법 제53조·제56조·제69조')}</div>""",
f"""<div class="c bg-sunset">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:34px">증여일에 바로</div><div class="h1" style="margin-top:8px">챙기실 자료</div></div>
<div class="rows" style="top:390px">
 <div class="row"><div class="ic" style="background:#3d8bff">①</div><div class="tx">잔고증명서<br><span style="color:#1b5fa8">예금·펀드</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">②</div><div class="tx">증여일<br><span style="color:#1f8a57">기준환율 캡처</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">주식은 앞뒤<br><span style="color:#c0392b">2개월 종가</span></div></div>
</div>
<div class="abs" style="left:60px;right:60px;top:1060px;font-size:34px;font-weight:800;color:#fff">신고기한은 말일부터 3개월!</div>
{FT(6, True, '상증법 제68조')}</div>""",
CTA('금융재산 증여 전에,', '<span class="hl">평가 방법</span> 확인!', '2026.12.25'),
]
