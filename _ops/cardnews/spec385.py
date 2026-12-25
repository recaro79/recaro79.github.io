import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]
CTA = runpy.run_path(os.path.join(_D, 'cta.py'))['CTA']

NUM = 385
SLUG = 'overseas-dividend-foreign-tax-credit'
CAT = '종합소득세'
DATE = '2026-12-25'
TITLE = '미국 주식 배당금, 세금을 두 번 내지 않습니다 — 외국에서 뗀 세금은 국내 원천징수에서 빼고, 금융소득 종합과세 때는 외국납부세액공제(한도 초과분 10년 이월)'
DESC = '소득세법 제129조제4항에 따라 해외 배당·이자를 국내 증권사에서 받을 때 외국에서 낸 소득세는 국내 원천징수세액(14%)에서 빼고, 외국 세금이 더 많으면 초과분은 없는 것으로 봅니다. 금융소득이 2천만 원을 넘어 종합과세되면 제57조에 따라 공제한도(종합소득산출세액 × 국외원천소득 ÷ 종합소득금액) 안에서 외국납부세액공제를 받고, 한도 초과분은 10년간 이월공제합니다. 2026-12-25 현행 법령 기준.'
OGDESC = '소득세법 제57조, 시행령 제117조, 소득세법 제129조제4항, 제14조제3항제6호'
TAGS = ['해외주식배당', '외국납부세액공제', '금융소득종합과세', '미국주식', '배당소득세', '부산세무사']
ALTS = ['해외 배당 외국납부세액공제 (표지)', '해외 배당 외국납부세액공제 (상담 질문)', '해외 배당 외국납부세액공제 (원천징수)', '해외 배당 외국납부세액공제 (O·X 퀴즈)', '해외 배당 외국납부세액공제 (공제한도)', '해외 배당 외국납부세액공제 (신청 방법)', '해외 배당 외국납부세액공제 (상담 안내)']

BODY = """<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
미국 주식이나 해외 ETF에서 배당금을 받으시면 <b>외국에서 먼저 세금</b>을 떼고 들어옵니다. "외국에서 냈는데 우리나라에서 또 내야 하나요?" 걱정하시는데, 세법은 <b>같은 소득에 세금을 두 번 매기지 않도록</b> 외국에서 낸 세금을 빼 드립니다. 금융소득이 적을 때와 많을 때(종합과세) 방법이 다르니 나눠서 정리해 드립니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li>국내 증권사를 통해 받는 해외 배당·이자는 <b>국내 원천징수세액(배당 14%)에서 외국에서 낸 세금을 뺀 만큼만</b> 원천징수합니다. 외국 세금이 더 크면 차액은 <b>없는 것</b>으로 봅니다(환급 없음).</li><li><b>원천징수된</b> 이자·배당 합계가 <b>연 2천만 원 이하</b>면 원천징수로 끝나고, <b>2천만 원을 넘거나 해외 계좌에서 직접 받아 국내 원천징수가 안 된 배당</b>은 5월에 종합과세 신고를 하며 <b>외국납부세액공제</b>를 받습니다.</li><li>공제한도는 <b>종합소득산출세액 × 국외원천소득 ÷ 종합소득금액</b>이고, 한도를 넘은 외국 세금은 <b>10년간 이월</b>해 공제받을 수 있습니다.</li></ol>
<div class="small" style="margin-top:8px">(소득세법 제14조제3항제6호·제57조·제129조제4항, 시행령 제117조 / 2026-12-25 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"미국 배당주에서 올해 배당을 꽤 받았는데, 미국에서 15%를 떼고 들어왔더라고요. 우리나라 세금은 또 나오나요?"</div>

<h2>1. 금융소득 2천만 원 이하 — 원천징수로 끝</h2>
<div class="tbl"><table>
<tr><th>구분</th><th>내용</th><th>근거</th></tr>
<tr><td>국내 원천징수</td><td>배당소득 원천징수세율 14% 기준 세액에서 <b>외국에서 낸 소득세를 뺀 금액</b></td><td>소득세법 제129조④</td></tr>
<tr><td>외국 세금이 더 클 때</td><td>초과분은 <b>없는 것</b>으로 봄 → 국내 원천징수 0원, 돌려받지는 못함</td><td>같은 항 후단</td></tr>
<tr><td>빼 주는 외국 세금</td><td>외국정부에 낸 개인 소득세 등(가산세 제외). 조세조약 제한세율로 계산한 세액을 넘는 부분은 제외</td><td>시행령 제117조①</td></tr>
<tr><td>종합과세 여부</td><td><b>원천징수된</b> 이자·배당 합계가 연 2천만 원 이하이면 분리과세로 끝</td><td>소득세법 제14조③6호</td></tr>
</table></div>
<p class="small">※ 예) 배당 1,000만 원, 외국 원천징수 15%(150만 원) → 국내 원천징수 140만 원 − 150만 원 = 0원(초과 10만 원은 없는 것으로 봄). 지방소득세는 별도입니다. 외국 원천징수율은 나라와 조약에 따라 다르니 증권사 배당 내역서로 확인하세요.</p>

<h2>2. 금융소득 2천만 원 초과 — 종합과세 + 외국납부세액공제</h2>
<p>금융소득이 2천만 원을 넘으면 다른 종합소득과 합쳐 다음 해 5월에 신고합니다(<a href="/column/60-financial-income-comprehensive-tax.html">칼럼 60</a>). 이때 외국에서 낸 세금은 아래 <b>한도 안에서</b> 산출세액에서 뺍니다.</p>
<div class="tbl"><table>
<tr><th>공제한도 계산 (가상 사례)</th><th>금액</th></tr>
<tr><td>A. 종합소득산출세액</td><td>3,000만 원</td></tr>
<tr><td>B. 국외원천소득(해외 배당 등)</td><td>4,000만 원</td></tr>
<tr><td>C. 종합소득금액</td><td>1억 5,000만 원</td></tr>
<tr><td>공제한도 = A × B ÷ C</td><td><b>800만 원</b></td></tr>
<tr><td>외국에서 낸 세금이 600만 원이면</td><td><b>600만 원 전액 공제</b></td></tr>
<tr><td>외국에서 낸 세금이 1,000만 원이면</td><td>800만 원 공제, <b>200만 원은 10년간 이월</b></td></tr>
</table></div>
<p class="small">※ python으로 계산·검산한 가상 사례입니다. 10년 안에 다 공제받지 못한 금액은 그 다음 과세기간에 필요경비로 넣을 수 있습니다(소득세법 제57조②, 사업소득이 있는 경우). 국외원천소득은 그 소득에 대응하는 비용을 빼고 계산합니다(시행령 제117조②). 금융소득 종합과세는 비교과세 등 계산이 복잡하니 실제 세액은 상담 때 정확히 계산해 드립니다.</p>

<h2>3. 신청 방법</h2>
<ul>
<li>국외원천소득이 들어간 해의 <b>종합소득세 확정신고(5월) 때 외국납부세액공제신청서</b>를 냅니다(시행령 제117조③).</li>
<li>외국 정부의 결정 통지가 늦어 5월에 못 내면 <b>통지를 받은 날부터 3개월 안</b>에 낼 수 있습니다(같은 조 ④). 외국에서 세액이 바뀐 경우도 같습니다(같은 조 ⑤).</li>
<li>해외 증권사 계좌로 직접 받아 <b>국내에서 원천징수되지 않은 배당</b>은 2천만 원 이하 분리과세 대상이 아니므로(소득세법 제14조③6호), 금액이 적어도 <b>5월 종합소득세 신고</b>를 하셔야 합니다.</li>
</ul>

<h2>4. 챙겨 두실 것</h2>
<ul class="check">
<li>☐ 증권사 <b>해외 배당 원천징수 내역서</b>(외국 세액·국내 세액)를 연말에 받아 두세요.</li>
<li>☐ 이자·배당 합계가 <b>2천만 원</b>에 가까우면 배당 시기·계좌를 미리 점검하세요.</li>
<li>☐ <b>해외 증권사 계좌</b>로 받은 배당이 있는지 확인하세요.</li>
<li>☐ 해외 금융계좌 잔액이 큰 분은 <b>해외금융계좌 신고</b>도 확인하세요(<a href="/column/241-overseas-financial-account-reporting.html">칼럼 241</a>).</li>
<li>☐ 해외 주식을 <b>팔아서 생긴 이익</b>은 배당과 별개로 양도소득세 대상입니다(<a href="/column/182-overseas-stock-capital-gains-tax.html">칼럼 182</a>).</li>
</ul>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>증권사 금융소득 원천징수영수증·해외 배당 내역</td><td>배당액·외국 세액·국내 세액</td></tr>
<tr><td>해외 증권사 연간 거래·배당 보고서</td><td>국내 원천징수 없는 배당</td></tr>
<tr><td>다른 종합소득 자료(근로·사업·연금)</td><td>종합과세 산출세액·공제한도</td></tr>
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
<img class="ch" src="ch/smile-piggy.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">미국 주식 배당금</div><div class="t">세금 두 번<br>내지 않습니다</div><div class="series">종합소득세 절세 series 48편</div></div>
{FT(1, False)}</div>""",
f"""<div class="c dk bg-cream">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#a0522d">고객님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:840px"><div class="who">서○○ 고객님</div><div class="say">미국에서 배당 15%를<br>떼고 들어왔어요.<br><span class="mk">한국 세금 또 내나요?</span></div></div>
<div class="bub r" style="right:60px;top:690px;width:680px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">외국 세금만큼<br><span class="hl">빼 드려요</span></div></div>
<img class="ch" src="ch/smile-thumb.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#a0522d">계산 보기 →</div>
{FT(2, False)}</div>""",
f"""<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">배당 1,000만 원, 외국 15% (가상)</div><div class="h1" style="font-size:62px;margin-top:6px">국내 원천징수</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>국내 14%</small><b style="font-size:54px">140만</b></div><div class="op">−</div><div class="bx"><small>외국 세금</small><b style="font-size:54px">150만</b></div></div>
<div class="total" style="top:610px"><small>국내에서 더 떼는 세금</small><b>0원</b><span>초과 10만 원은 없는 것으로 봄</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e">해외 계좌로 직접 받은 배당은<br><b style="color:#e0463c">5월 신고 필요</b></div>
{FT(3, True, '소득세법 제129조④')}</div>""",
f"""<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:60px;font-weight:900;line-height:1.3;letter-spacing:-2px">외국 세금이 14%보다<br>많으면 차액을<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">돌려받는다?</span></div>
<div class="ox x" style="left:60px;top:640px"></div>
<img class="ch" src="ch/wow-none.svg" style="left:470px;top:620px;width:460px">
<div class="note" style="top:1020px">정답은 <b class="hl" style="font-weight:900">X</b>! 초과분은<br><b style="font-weight:900">없는 것으로 봐서 환급되지 않아요.</b></div>
{FT(4, True, '소득세법 제129조④ 후단')}</div>""",
f"""<div class="c bg-navy">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">2천만 원 넘으면 종합과세</div><div class="h1" style="margin-top:8px">공제한도</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#3d8bff">①</div><div class="tx">종합소득산출세액<br><span style="color:#1b5fa8">× 국외원천소득</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">②</div><div class="tx">÷ 종합소득금액<br><span style="color:#1f8a57">= 공제한도</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">한도 넘은 외국 세금<br><span style="color:#c0392b">10년간 이월공제</span></div></div>
</div>
{FT(5, True, '소득세법 제57조①②')}</div>""",
f"""<div class="c bg-sunset">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:34px">5월 종합소득세 신고 때</div><div class="h1" style="margin-top:8px">신청 방법</div></div>
<div class="rows" style="top:390px">
 <div class="row"><div class="ic" style="background:#3d8bff">①</div><div class="tx">외국납부세액<br><span style="color:#1b5fa8">공제신청서 제출</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">②</div><div class="tx">외국 통지 늦으면<br><span style="color:#1f8a57">받은 날부터 3개월</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">해외 계좌 배당은<br><span style="color:#c0392b">신고 대상 확인</span></div></div>
</div>
<div class="abs" style="left:60px;right:60px;top:1060px;font-size:34px;font-weight:800;color:#fff">증권사 배당 내역서 꼭 받아 두세요!</div>
{FT(6, True, '소득세법 시행령 제117조③④')}</div>""",
CTA('해외 배당 받으셨다면,', '<span class="hl">이중과세</span> 막으세요!', '2026.12.25'),
]
