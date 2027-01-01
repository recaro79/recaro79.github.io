import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]
CTA = runpy.run_path(os.path.join(_D, 'cta.py'))['CTA']

NUM = 440
SLUG = 'dividend-gross-up-rate-11-percent-2027'
CAT = '종합소득세(세법 개정)'
DATE = '2027-01-01'
TITLE = '[2027년 개정] 배당을 많이 받으시는 분께 — 배당가산율(Gross-up)이 10%에서 11%로 올랐습니다, 2027년 1월 1일 이후 받는 배당부터'
DESC = '종합과세되는 배당소득 중 법인세가 과세된 이익으로 받은 배당은 받은 금액에 일정 비율을 더해(배당가산, Gross-up) 종합소득에 합산하고 같은 금액을 배당세액공제로 빼 줍니다(소득세법 제17조③, 제56조). 이 가산율이 100분의 10에서 100분의 11로 올랐고, 2027.1.1.부터 시행하며 2026.12.31. 이전에 지급받은 배당은 종전 10%를 적용합니다(법률 제21221호 부칙 제1조2호·제14조). 배당세액공제 대상은 종합과세기준금액(2천만 원)을 초과하는 배당소득금액입니다(제56조④). 2027-01-01 현행 법령 기준.'
OGDESC = '소득세법 제14조③6호·제17조③·제56조·제62조, 부칙(법률 제21221호) 제1조2호·제14조'
TAGS = ['종합소득세', '배당소득', '배당가산', 'GrossUp', '배당세액공제', '가족법인', '부산세무사']
ALTS = ['배당가산율 11% (표지)', '배당가산율 11% (상담 질문)', '배당 세금 계산 흐름 (목록)', '배당가산 O·X 퀴즈', '가산액 비교 (계산 예시)', '숫자로 보는 배당 세금 (숫자 타일)', '배당가산율 11% (상담 안내)']

BODY = """<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
가족 법인을 운영하시면서 <b>배당</b>으로 이익을 나누시는 대표님, 주식 배당을 많이 받으시는 분들께 알려 드릴 개정이 있습니다. 2027년 1월 1일부터 배당소득의 <b>배당가산율(Gross-up)</b>이 <b>10%에서 11%</b>로 올랐습니다. 숫자 하나 바뀐 것이지만, 배당 계획을 세우실 때 알아 두시면 좋습니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li>법인세를 낸 이익에서 받은 배당이 종합과세되면, 받은 배당에 <b>가산액</b>을 더해 소득에 합치고 같은 금액을 <b>배당세액공제</b>로 빼 줍니다(법인세와 소득세 이중과세 조정, 소득세법 제17조③·제56조).</li><li>가산율이 <b>100분의 10 → 100분의 11</b>로 올랐습니다. <b>2027.1.1. 이후 지급받는</b> 배당부터 적용되고, 2026.12.31. 이전에 받은 배당은 종전 10%입니다(부칙 제14조).</li><li>이자·배당이 연 <b>2천만 원 이하</b>이면 14% 원천징수로 끝나고(분리과세), 배당세액공제는 <b>2천만 원을 넘는</b> 배당소득금액에 적용됩니다(제14조③6호, 제56조④).</li></ol>
<div class="small" style="margin-top:8px">(소득세법 제14조③6호·제17조③·제56조·제62조, 법률 제21221호 부칙 제1조2호·제14조 / 2027-01-01 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"가족 법인에서 해마다 배당을 1억 원쯤 받습니다. 올해부터 배당 세금 계산이 달라진다던데, 무엇이 바뀌었나요?"</div>

<h2>1. 무엇이 바뀌었나요</h2>
<div class="tbl"><table>
<tr><th>구분</th><th>2026.12.31. 이전 지급 배당</th><th>2027.1.1. 이후 지급 배당</th></tr>
<tr><td>배당가산율(Gross-up)</td><td>100분의 10</td><td><b>100분의 11</b></td></tr>
<tr><td>근거</td><td colspan="2">소득세법 제17조③(2025.12.23. 개정, 2027.1.1. 시행), 부칙 제14조(배당가산율 인상에 관한 경과조치)</td></tr>
</table></div>
<p class="small">※ 가산 대상은 법인세가 과세된 소득으로 한 배당입니다. 자본준비금 감액 배당, 법인세가 과세되지 않은 일부 의제배당, 최저한세가 적용되지 않는 감면을 받은 소득의 배당 등은 가산하지 않습니다(제17조③ 각 호). 법인세율 1%p 인상은 <a href="/column/144-corporate-tax-rate-2026.html">칼럼 144</a>를 참고하세요.</p>

<h2>2. 배당 세금은 이렇게 계산됩니다</h2>
<div class="tbl"><table>
<tr><th>단계</th><th>내용</th></tr>
<tr><td>① 원천징수</td><td>배당을 받을 때 <b>14%</b> 원천징수(지방소득세 별도)</td></tr>
<tr><td>② 종합과세 여부</td><td>이자·배당 합계가 <b>2천만 원 이하</b>면 분리과세로 끝, 넘으면 다른 소득과 합산(제14조③6호)</td></tr>
<tr><td>③ 배당가산</td><td>종합과세되는 가산 대상 배당에 <b>11%</b>를 더해 소득금액 계산(제17조③)</td></tr>
<tr><td>④ 배당세액공제</td><td>더한 금액만큼 산출세액에서 공제. 대상은 종합과세기준금액(2천만 원)을 넘는 배당소득금액(제56조①④)</td></tr>
<tr><td>⑤ 비교과세</td><td>종합과세 세액과 원천징수세율로 계산한 세액 중 큰 금액(제62조)</td></tr>
</table></div>

<h2>3. 가산액 비교 (가상 사례)</h2>
<p>종합과세되는 가산 대상 배당이 <b>8,000만 원</b>(2천만 원을 넘는 부분)이라고 하면:</p>
<div class="tbl"><table>
<tr><th>구분</th><th>10%(종전)</th><th>11%(2027년~)</th></tr>
<tr><td>배당가산액(소득에 더하는 금액)</td><td>800만 원</td><td><b>880만 원</b></td></tr>
<tr><td>배당세액공제(가산액만큼)</td><td>800만 원</td><td><b>880만 원</b></td></tr>
</table></div>
<p>가산액이 늘어 소득금액은 커지지만 같은 금액을 세액공제로 빼 주므로, 소득세 세율 구간에 따라 실제 부담은 달라집니다. 실제 세액은 다른 소득과 비교과세(제62조) 결과로 정해지므로 개별 계산이 필요합니다.</p>
<p class="small">※ python으로 가산액을 계산·검산한 가상 사례입니다. 건강보험료 소득월액 등 다른 제도에 반영되는 소득 금액은 각 제도의 기준을 따로 확인하세요.</p>

<h2>4. 이런 점을 꼭 확인하세요</h2>
<ul>
<li>배당 <b>지급일</b>이 기준입니다. 2026년 결산 배당을 2027년에 지급하면 11%가 적용됩니다.</li>
<li>가족 법인은 배당과 급여 중 어느 쪽이 유리한지 법인세·소득세·건강보험료를 함께 비교하세요(<a href="/column/175-family-salary-corporate-expense.html">칼럼 175</a>).</li>
<li>금융소득 종합과세 전반은 <a href="/column/60-financial-income-comprehensive-tax.html">칼럼 60</a>, 고배당 상장사 배당 분리과세 특례는 <a href="/column/181-high-dividend-separate-taxation.html">칼럼 181</a>을 참고하세요.</li>
</ul>

<h2>5. 챙겨 두실 것</h2>
<ul class="check">
<li>☐ 배당 <b>결의·지급일</b>과 금액(법인 주총 의사록)</li>
<li>☐ 배당소득 <b>원천징수영수증</b></li>
<li>☐ 그해 이자·배당 합계(2천만 원 기준 확인)</li>
<li>☐ 근로·사업소득 등 다른 종합소득 자료</li>
</ul>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>법인 재무제표·이익잉여금</td><td>배당 가능액, 가산 대상 여부</td></tr>
<tr><td>가족 주주 명부</td><td>주주별 배당 배분</td></tr>
<tr><td>개인 소득 자료</td><td>종합과세·비교과세 계산</td></tr>
</table></div>
""" + _CTA

BASIS = '2027.01.01 현행 법령 기준'
def HD(): return '<div class="ver">2027 Ver.</div><div class="brand"><img src="mark.png">세무법인 인성</div>'
def FT(n, basis=True, law=''): return (f'<div class="basis">{law + " · " if law else ""}{BASIS}</div>' if basis else '') + f'<div class="pg">{n} / 7</div>'

CARDS = [
f"""<div class="c bg-night">{HD()}
<div class="bokeh" style="left:90px;top:220px;width:120px;height:120px;background:#ffe3b0;opacity:.25"></div>
<div class="bokeh" style="left:860px;top:260px;width:90px;height:90px;background:#bfe3ff;opacity:.3"></div>
<div class="cv-glow"></div>
<img class="ch" src="ch/wow-piggy.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">2027년 1월부터 받는 배당</div><div class="t">배당가산율<br>10% → 11%</div><div class="series">세법 개정 series 37편</div></div>
{FT(1, False)}</div>""",
f"""<div class="c dk bg-cream">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#a0522d">대표님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:840px"><div class="who">유○○ 대표님</div><div class="say">가족 법인 배당 1억 원,<br>올해부터 계산이<br><span class="mk">달라지나요?</span></div></div>
<div class="bub r" style="right:60px;top:690px;width:680px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">가산율이<br><span class="hl">11%</span>로 올랐어요</div></div>
<img class="ch" src="ch/smile-thumb.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#a0522d">계산 흐름 →</div>
{FT(2, False)}</div>""",
f"""<div class="c bg-navy">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">배당 세금</div><div class="h1" style="margin-top:8px">계산 흐름</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#3d8bff">①</div><div class="tx">받을 때<br><span style="color:#1b5fa8">14% 원천징수</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">②</div><div class="tx">2천만 원 넘으면<br><span style="color:#1f8a57">종합과세 + 11% 가산</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">가산한 만큼<br><span style="color:#c0392b">배당세액공제</span></div></div>
</div>
{FT(3, True, '소득세법 제14조③·제17조③·제56조')}</div>""",
f"""<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:60px;font-weight:900;line-height:1.3;letter-spacing:-2px">2026년 결산 배당을<br>2027년에 받으면<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">종전 10%?</span></div>
<div class="ox x" style="left:60px;top:640px"></div>
<img class="ch" src="ch/wow-none.svg" style="left:470px;top:620px;width:460px">
<div class="note" style="top:1020px">정답은 <b class="hl" style="font-weight:900">X</b>! 기준은 지급일,<br><b style="font-weight:900">2027년 지급분은 11%</b></div>
{FT(4, True, '부칙(법률 제21221호) 제14조')}</div>""",
f"""<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">종합과세 가산 대상 배당 8,000만 원 (가상)</div><div class="h1" style="font-size:62px;margin-top:6px">가산액은?</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>종전 10%</small><b style="font-size:54px">800만</b></div><div class="op">→</div><div class="bx"><small>2027년 11%</small><b style="font-size:54px">880만</b></div></div>
<div class="total" style="top:610px"><small>배당세액공제도 같이</small><b>880만 원</b><span>실제 세액은 세율 구간·비교과세로 달라요</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e">2천만 원 이하면<br><b style="color:#e0463c">14%로 끝</b></div>
{FT(5, True, '소득세법 제17조③·제56조')}</div>""",
f"""<div class="c bg-sunset">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:34px">숫자로 기억하세요</div><div class="h1" style="margin-top:8px">배당 세금</div></div>
<div class="tiles" style="top:390px">
 <div class="tile t-blue"><div class="who">원천징수</div><div class="amt" style="font-size:54px">14%</div></div>
 <div class="tile t-green"><div class="who">종합과세 기준</div><div class="amt" style="font-size:54px">2천만 원</div></div>
 <div class="tile t-red"><div class="who">배당가산율</div><div class="amt" style="font-size:54px">11%</div></div>
 <div class="tile t-green"><div class="who">적용 시작</div><div class="amt" style="font-size:50px">2027.1.1. 지급</div></div>
</div>
<div class="abs" style="left:60px;right:60px;top:1060px;font-size:32px;font-weight:800;color:#fff">배당·급여 중 유리한 쪽을 비교하세요</div>
{FT(6, True, '소득세법 제129조①2호')}</div>""",
CTA('법인 배당을 계획하신다면,', '<span class="hl">11% 가산</span>부터 확인!', '2027.01.01').replace('2026 Ver.', '2027 Ver.'),
]
