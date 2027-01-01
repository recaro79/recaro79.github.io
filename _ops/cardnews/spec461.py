import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]
CTA = runpy.run_path(os.path.join(_D, 'cta.py'))['CTA']

NUM = 461
SERIES = '64'
SLUG = 'separately-living-parents-basic-deduction-year-end'
CAT = '종합소득세'
DATE = '2027-01-01'
TITLE = '따로 사시는 부모님도 연말정산 기본공제 — 주거 형편상 별거해도 60세 이상·소득 요건만 맞으면 공제, 해외에 사시는 부모님은 안 되고, 형제 중 한 사람만 받습니다'
DESC = '직계존속이 주거 형편에 따라 별거하고 있는 경우에도 생계를 같이 하는 사람으로 보아 기본공제를 받을 수 있습니다(소득세법 제53조③). 60세 이상이고 소득금액 요건(2026년 귀속은 연 100만 원·근로소득만 있으면 총급여 500만 원 이하, 2027년 귀속부터 300만 원·750만 원 이하)을 갖추어야 하며, 해외에 거주하는 직계존속은 주거 형편상 별거로 보지 않아 공제할 수 없습니다(국세청 서면인터넷방문상담1팀-1360). 형제자매가 중복으로 공제할 수는 없습니다(제50조③). 2027-01-01 현행 법령 기준.'
OGDESC = '소득세법 제50조①③·제51조①1호·제53조③④⑤, 국세청 서면1팀-1360, 기획재정부 소득세제과-84, 법인46013-131'
TAGS = ['종합소득세', '연말정산', '부양가족공제', '부모님공제', '경로우대', '부산세무사']
ALTS = ['따로 사는 부모님 기본공제 (표지)', '부모님 공제 문의 (상담 질문)', '부모님 공제 요건 (숫자 타일)', '해외 부모님 O·X 퀴즈', '이런 경우는 주의 (목록)', '부모님 공제 절세 예시 (계산 예시)', '연말정산 부양가족 (상담 안내)']

BODY = """<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
연말정산 때 "부모님과 주민등록이 따로 되어 있는데 공제받을 수 있느냐"는 질문을 가장 많이 받습니다. 결론부터 말씀드리면 <b>부모님(직계존속)은 따로 사셔도</b> 요건만 맞으면 기본공제를 받을 수 있습니다. 다만 <b>해외에 사시는 부모님</b>, <b>형제가 같이 공제</b>하는 경우 등은 주의하셔야 합니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li>부모님(배우자의 부모님 포함)이 <b>주거 형편상 따로 사셔도</b> 생계를 같이 하는 것으로 보아 기본공제 <b>1명당 150만 원</b>을 받을 수 있습니다(소득세법 제53조③). <b>70세 이상</b>이면 경로우대 100만 원이 더해집니다.</li><li>요건은 <b>60세 이상</b>과 <b>소득 요건</b>입니다. 지금 하시는 <b>2026년 귀속 연말정산</b>은 소득금액 연 <b>100만 원</b>(근로소득만 있으면 총급여 500만 원) 이하, <b>2027년 귀속부터</b>는 <b>300만 원</b>(750만 원) 이하로 넓어집니다.</li><li><b>해외에 사시는 부모님</b>은 공제할 수 없고(서면1팀-1360), 한 분을 <b>형제 여러 명이 중복 공제할 수 없습니다</b>(제50조③).</li></ol>
<div class="small" style="margin-top:8px">(소득세법 제50조·제51조·제53조 / 2027-01-01 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"부모님은 시골에서 두 분이 따로 사시고 생활비는 매달 제가 보내 드립니다. 주민등록이 달라도 부모님을 공제받을 수 있나요? 형도 공제하겠다고 하는데 어떻게 나눠야 하죠?"</div>

<h2>1. 법은 이렇게 정하고 있습니다</h2>
<div class="tbl"><table>
<tr><th>조문</th><th>내용</th></tr>
<tr><td>소득세법 제50조①3호가목</td><td>거주자(배우자 포함)와 생계를 같이 하는 <b>60세 이상 직계존속</b>으로서 소득 요건을 갖춘 사람: 1명당 <b>연 150만 원</b></td></tr>
<tr><td>소득 요건<br>(2026년 귀속)</td><td>소득금액 합계 <b>100만 원 이하</b>(총급여 <b>500만 원</b> 이하의 근로소득만 있는 경우 포함)</td></tr>
<tr><td>소득 요건<br>(2027년 귀속부터)</td><td>소득금액 합계 <b>300만 원 이하</b>(총급여 <b>750만 원</b> 이하의 근로소득만 있는 경우 포함) — <a href="/column/329-dependent-income-limit-3m-2027.html">칼럼 329</a></td></tr>
<tr><td>소득세법 제53조③</td><td>거주자(배우자 포함)의 <b>직계존속이 주거 형편에 따라 별거</b>하고 있으면 생계를 같이 하는 사람으로 봄</td></tr>
<tr><td>소득세법 제53조④⑤</td><td>해당 여부는 <b>12월 31일 현재</b>로 판정(그 전에 돌아가시면 사망일 전날), 나이는 <b>그해 중 해당 나이가 되는 날</b>이 있으면 충족</td></tr>
<tr><td>소득세법 제51조①1호</td><td><b>70세 이상</b>(경로우대자): 1명당 <b>연 100만 원</b> 추가공제</td></tr>
<tr><td>소득세법 제50조③</td><td>부양가족이 다른 거주자의 부양가족에도 해당하면 <b>어느 한 사람</b>만 공제</td></tr>
</table></div>

<h2>2. 국세청·기획재정부는 이렇게 봅니다</h2>
<div class="tbl"><table>
<tr><th>해석</th><th>내용</th></tr>
<tr><td>법인46013-131<br>(1999.1.12.)</td><td>주거 형편에 따라 별거하고 있는 부친을 <b>실제로 부양</b>하는 경우 기본공제·추가공제 적용</td></tr>
<tr><td>서면인터넷방문상담1팀-1360<br>(2007.10.5.)</td><td><b>해외에 거주하는 직계존속</b>은 주거 형편에 따라 별거하고 있다고 볼 수 없어 부양가족공제를 받을 수 없음</td></tr>
<tr><td>기획재정부 소득세제과-84<br>(2010.2.10.)</td><td><b>외국인 거주자</b>의 직계존속이나 거주자의 <b>외국인 배우자의 직계존속</b>이 해외 본국에 거주하는 경우, 거주자가 <b>실제 부양하고 있음이 확인</b>되면 기본공제 적용 가능</td></tr>
</table></div>

<h2>3. 2026년 귀속 연말정산, 몇 년생부터 될까요</h2>
<div class="tbl"><table>
<tr><th>구분</th><th>출생 기준(2026년 귀속)</th><th>공제</th></tr>
<tr><td>기본공제(60세 이상)</td><td><b>1966.12.31. 이전</b> 출생</td><td>150만 원</td></tr>
<tr><td>경로우대(70세 이상)</td><td><b>1956.12.31. 이전</b> 출생</td><td>+100만 원</td></tr>
</table></div>

<h2>4. 가상 사례로 보면</h2>
<p>소득이 없으신 아버지(72세)·어머니(65세)가 따로 사시고, 자녀가 생활비를 보내 드리는 경우입니다.</p>
<div class="tbl"><table>
<tr><th>공제</th><th>금액</th></tr>
<tr><td>기본공제 2명 × 150만 원</td><td>300만 원</td></tr>
<tr><td>경로우대(아버지) 100만 원</td><td>100만 원</td></tr>
<tr><td><b>합계 소득공제</b></td><td><b>400만 원</b></td></tr>
<tr><td>과세표준 15% 구간이라면 줄어드는 세금(지방소득세 포함)</td><td><b>약 66만 원</b></td></tr>
</table></div>
<p class="small">※ 가상 사례입니다. 형제와 나눠서 한 분씩 공제할 수도 있지만, 같은 분을 두 사람이 공제하면 나중에 한 사람 것이 취소되고 가산세가 붙을 수 있습니다.</p>

<h2>5. 이런 점을 꼭 확인하세요</h2>
<ul>
<li>부모님의 <b>연금·이자·배당·임대소득</b>이 있으면 소득금액을 꼭 확인하세요. 국민연금 등 연금소득은 연금소득공제를 뺀 금액으로 봅니다(<a href="/column/261-public-pension-income-tax.html">칼럼 261</a>).</li>
<li>부모님 명의 <b>부동산 양도소득</b>이 그해에 있었다면 그 소득금액도 포함되어 요건을 넘을 수 있습니다.</li>
<li>공제 요건이 안 되더라도 부모님을 위해 쓴 <b>의료비</b>는 나이·소득과 관계없이 공제되는 경우가 있습니다(<a href="/column/155-medical-expense-tax-credit.html">칼럼 155</a>).</li>
<li><b>실제로 부양</b>하고 있다는 사실(생활비 송금 내역 등)을 남겨 두세요.</li>
<li>맞벌이 부부라면 배우자 부모님을 누가 공제할지도 함께 정하세요(<a href="/column/153-dual-income-dependent-deduction.html">칼럼 153</a>).</li>
</ul>

<h2>6. 챙겨 두실 것</h2>
<ul class="check">
<li>☐ <b>가족관계증명서</b>(주민등록이 달라 회사에서 확인이 안 될 때)</li>
<li>☐ 부모님 그해 소득 내역(연금·금융소득·양도 여부)</li>
<li>☐ 생활비 <b>송금 내역</b>(실제 부양 확인)</li>
<li>☐ 형제자매와 <b>누가 공제받을지</b> 정리</li>
</ul>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>가족관계증명서</td><td>직계존속 관계, 출생연도</td></tr>
<tr><td>부모님 소득 자료</td><td>소득금액 100만 원(2027년부터 300만 원) 기준</td></tr>
<tr><td>전년도 연말정산 내역</td><td>형제 간 중복 공제 여부</td></tr>
</table></div>
""" + _CTA

BASIS = '2027.01.01 현행 법령 기준'
def HD(): return '<div class="ver">2027 Ver.</div><div class="brand"><img src="mark.png">세무법인 인성</div>'
def FT(n, basis=True, law=''): return (f'<div class="basis">{law + " · " if law else ""}{BASIS}</div>' if basis else '') + f'<div class="pg">{n} / 7</div>'

CARDS = [
f"""<div class="c bg-sunset">{HD()}
<div class="bokeh" style="left:90px;top:220px;width:120px;height:120px;background:#ffe3b0;opacity:.3"></div>
<div class="bokeh" style="left:860px;top:260px;width:90px;height:90px;background:#ffd1dc;opacity:.3"></div>
<div class="cv-glow"></div>
<img class="ch" src="ch/smile-thumb.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">연말정산 부모님 공제</div><div class="t">따로 사셔도<br>공제받을 수 있어요</div><div class="series">종합소득세 절세 series {SERIES}편</div></div>
{FT(1, False)}</div>""",
f"""<div class="c dk bg-cream">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#a0522d">고객님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:840px"><div class="who">서○○ 고객님</div><div class="say">부모님은 시골에 따로 사세요.<br>주민등록이 달라도<br><span class="mk">공제되나요?</span></div></div>
<div class="bub r" style="right:60px;top:690px;width:680px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">주거 형편상 별거면<br><span class="hl">공제 가능해요</span></div></div>
<img class="ch" src="ch/wink-none.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#a0522d">요건 보기 →</div>
{FT(2, False)}</div>""",
f"""<div class="c bg-navy">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">부모님 기본공제</div><div class="h1" style="margin-top:8px">숫자로 보면</div></div>
<div class="tiles" style="top:390px">
 <div class="tile t-green"><div class="who">나이</div><div class="amt" style="font-size:54px">60세 이상</div></div>
 <div class="tile t-blue"><div class="who">2026년 귀속 소득</div><div class="amt" style="font-size:54px">100만 이하</div></div>
 <div class="tile t-orange"><div class="who">2027년 귀속부터</div><div class="amt" style="font-size:54px">300만 이하</div></div>
 <div class="tile t-violet"><div class="who">70세 이상</div><div class="amt" style="font-size:54px">+100만</div></div>
</div>
<div class="abs" style="left:60px;right:60px;top:1060px;font-size:32px;font-weight:800;color:#fff">근로소득만 있으면 총급여 500만(2027년부터 750만) 이하</div>
{FT(3, True, '소득세법 제50조①3호, 제51조①1호')}</div>""",
f"""<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:58px;font-weight:900;line-height:1.3;letter-spacing:-2px">미국에 사시는 부모님께<br>생활비를 보내 드리면<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">기본공제 된다?</span></div>
<div class="ox x" style="left:60px;top:640px"></div>
<img class="ch" src="ch/wow-none.svg" style="left:470px;top:620px;width:460px">
<div class="note" style="top:1020px">정답은 <b class="hl" style="font-weight:900">X</b>! 해외 거주 부모님은<br><b style="font-weight:900">주거 형편상 별거로 안 봐요</b></div>
{FT(4, True, '국세청 서면1팀-1360')}</div>""",
f"""<div class="c bg-forest">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">이런 경우는</div><div class="h1" style="margin-top:8px">꼭 주의하세요</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#e0463c">①</div><div class="tx">형제가 같은 부모님을<br><span style="color:#c0392b">중복 공제 불가</span></div></div>
 <div class="row"><div class="ic" style="background:#f08c2e">②</div><div class="tx">부모님 연금·금융·양도소득<br><span style="color:#c0392b">소득금액 확인</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">③</div><div class="tx">외국인 배우자 본국 부모님<br><span style="color:#1f8a57">실제 부양 확인 시 가능</span></div></div>
</div>
{FT(5, True, '소득세법 제50조③, 소득세제과-84')}</div>""",
f"""<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">아버지 72세·어머니 65세 (가상)</div><div class="h1" style="font-size:62px;margin-top:6px">줄어드는 세금은?</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>기본 300만 + 경로 100만</small><b style="font-size:54px">400만</b></div><div class="op">×</div><div class="bx"><small>15% 구간(지방세 포함)</small><b style="font-size:54px">16.5%</b></div></div>
<div class="total" style="top:610px"><small>부모님 공제로 줄어드는 세금</small><b>약 66만 원</b><span>소득 없으신 부모님 두 분 기준</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e">생활비 송금 내역<br><b style="color:#e0463c">꼭 남겨 두세요</b></div>
{FT(6, True, '소득세법 제50조·제51조·제55조')}</div>""",
CTA('부모님 공제, 놓치지 마세요!', '<span class="hl">연말정산</span> 함께 점검해요', '2027.01.01').replace('2026 Ver.', '2027 Ver.'),
]
