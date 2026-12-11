import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]

NUM = 314
SLUG = 'overseas-work-income-tax-free'
CAT = '종합소득세'
DATE = '2026-12-11'
TITLE = '해외 현장·해외 지사에서 일하시는 분 — 국외근로 보수는 월 100만 원까지 비과세, 해외 건설현장(설계·감리 포함)·원양어선·국제항행 선박은 월 500만 원까지, 국내에서 받아도 적용'
DESC = '국외(북한지역 포함)에서 근로를 제공하고 받는 보수는 월 100만 원까지 소득세가 비과세되고, 원양어업 선박·국외 항행 선박의 승무원이나 국외 건설현장 등에서 근로(설계·감리 포함)하는 경우에는 월 500만 원까지 비과세됩니다. 급여를 국내에서 받아도 적용됩니다(소득세법 시행령 제16조). 해외 근무 직원의 연말정산과 회사의 원천징수 때 꼭 반영하셔야 합니다. 2026-12-11 현행 법령 기준.'
OGDESC = '소득세법 제12조3호거목, 시행령 제16조'
TAGS = ['국외근로소득', '해외파견', '비과세근로소득', '해외건설현장', '연말정산', '부산세무사']
ALTS = ['국외근로소득 비과세 (표지)', '국외근로소득 비과세 (상담 질문)', '국외근로소득 비과세 (한도)', '국외근로소득 비과세 (O·X 퀴즈)', '국외근로소득 비과세 (계산)', '국외근로소득 비과세 (체크포인트)', '국외근로소득 비과세 (상담 안내)']

BODY = '''<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
부산에는 조선·해운·건설 관련 회사가 많아 <b>해외 현장이나 선박</b>에서 일하시는 분들이 많습니다. <b>"해외에서 일한 급여도 한국에서 세금을 다 내나요?"</b>라는 질문을 자주 받는데, 국외에서 근로하고 받는 보수에는 <b>월 100만 원(해외 건설현장·선박 등은 월 500만 원)</b>까지 비과세 혜택이 있습니다. 오늘은 국외근로소득 비과세를 정리해 드리겠습니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li>국외(북한지역 포함)에서 근로를 제공하고 받는 보수는 <b>월 100만 원</b>까지 비과세입니다.</li><li><b>원양어업 선박, 국외를 항행하는 선박, 국외 건설현장 등</b>(설계·감리 포함)에서 일하면 <b>월 500만 원</b>까지 비과세입니다.</li><li>급여를 <b>국내에서 받아도</b> 적용되며, 회사의 원천징수와 연말정산에 비과세 금액을 반영해야 합니다.</li></ol>
<div class="small" style="margin-top:8px">(소득세법 제12조3호거목, 소득세법 시행령 제16조 / 2026-12-11 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"중동 플랜트 현장에서 1년 동안 일하고 월급 700만 원을 받습니다. 세금이 얼마나 줄어드나요?"</div>

<h2>1. 비과세 한도</h2>
<div class="tbl"><table>
<tr><th>근로 장소·형태</th><th>비과세 한도</th></tr>
<tr><td>국외(북한지역 포함)에서 근로를 제공하고 받는 보수(일반)</td><td><b>월 100만 원</b></td></tr>
<tr><td>원양어업 선박에서 근로(승무원이 원양어업에 종사하며 받는 급여)</td><td><b>월 500만 원</b></td></tr>
<tr><td>국외를 항행하는 선박·항공기(국외 항행 기간의 근로)</td><td>선박은 <b>월 500만 원</b>, 그 밖은 월 100만 원</td></tr>
<tr><td>국외 건설현장 등에서 근로(설계·감리 업무 포함)</td><td><b>월 500만 원</b></td></tr>
<tr><td>공무원·코트라·한국국제협력단 등 종사자의 국외근무 실비변상 수당</td><td>고시 금액</td></tr>
</table></div>
<p class="small">※ 시행령 제16조①③. 원양어업 선박, 국외 건설현장 등과 승무원의 범위는 시행규칙에서 정합니다(같은 조 ④). 근로 대가를 국내에서 받는 경우도 포함합니다(같은 조 ②).</p>

<h2>2. 계산 예시</h2>
<div class="tbl"><table>
<tr><th>구분</th><th>해외 건설현장(월 700만 원)</th><th>해외 지사 사무직(월 400만 원)</th></tr>
<tr><td>월 비과세</td><td>500만 원</td><td>100만 원</td></tr>
<tr><td>연간 비과세(12개월)</td><td><b>6,000만 원</b></td><td><b>1,200만 원</b></td></tr>
<tr><td>참고: 한계세율 24% 가정 시 소득세 감소</td><td>약 1,440만 원</td><td>약 288만 원</td></tr>
</table></div>
<p class="small">※ 이해를 돕기 위해 구성한 가상 사례이며 python으로 계산·검산했습니다. 실제 세액은 다른 공제와 과세표준 구간에 따라 달라지고, 지방소득세는 별도입니다. 국외에서 낸 소득세가 있으면 외국납부세액공제도 검토합니다.</p>

<h2>3. 체크포인트</h2>
<ul class="check">
<li>☐ 근로 장소가 <b>국외 건설현장·선박</b> 등 월 500만 원 대상인지, 일반 국외근로(월 100만 원)인지 구분했다.</li>
<li>☐ 회사가 매달 <b>원천징수 때 비과세 금액을 빼고</b> 계산하는지 확인했다(<a href="/column/291-wage-withholding-ratio-80-100-120.html">칼럼 291</a>).</li>
<li>☐ 연말정산에서 빠졌다면 <b>5년 안 경정청구</b>로 돌려받을 수 있다는 점을 알았다(<a href="/column/109-income-tax-refund-claim.html">칼럼 109</a>).</li>
<li>☐ 장기간 해외에 머문다면 <b>거주자·비거주자</b> 판정도 함께 확인했다(<a href="/column/117-emigration-house-exemption.html">칼럼 117</a>).</li>
</ul>
<p>해외 근무 급여는 비과세 한도를 제대로 반영하는지에 따라 세금 차이가 큽니다. 회사 담당자님과 근로자분 모두 편하게 문의해 주세요.</p>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>파견 명령서·근무지 확인 서류</td><td>국외 근로 장소·기간</td></tr>
<tr><td>급여명세서·근로소득 원천징수영수증</td><td>비과세 반영 여부</td></tr>
<tr><td>해외 납부 세금 증명</td><td>외국납부세액공제</td></tr>
</table></div>
''' + _CTA

BASIS = '2026.12.11 현행 법령 기준'
def HD(): return '<div class="ver">2026 Ver.</div><div class="brand"><img src="mark.png">세무법인 인성</div>'
def FT(n, basis=True, law=''): return (f'<div class="basis">{law + " · " if law else ""}{BASIS}</div>' if basis else '') + f'<div class="pg">{n} / 7</div>'

_S217 = runpy.run_path(os.path.join(_D, 'spec217.py'))

CARDS = [
# 1 표지
f'''<div class="c bg-sunset">{HD()}
<div class="bokeh" style="left:90px;top:220px;width:120px;height:120px;background:#ffe3b0;opacity:.3"></div>
<div class="bokeh" style="left:860px;top:260px;width:90px;height:90px;background:#ffd0e0;opacity:.35"></div>
<div class="cv-glow"></div>
<img class="ch" src="ch/smile-wave.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">해외 현장·선박 근무</div><div class="t">월 500만 원까지<br>소득세 비과세</div><div class="series">종합소득세 절세 series 36편</div></div>
{FT(1, False)}</div>''',
# 2 대화
f'''<div class="c dk bg-cream">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#a0522d">근로자의 질문</div>
<div class="bub" style="left:60px;top:240px;width:820px"><div class="who">박○○ 님</div><div class="say">중동 현장에서<br>월 <span class="mk">700만 원</span>,<br>세금 다 내나요?</div></div>
<div class="bub r" style="right:60px;top:690px;width:660px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">월 <span class="hl">500만 원</span>까지<br>비과세예요</div></div>
<img class="ch" src="ch/smile-doc.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#a0522d">한도 보기 →</div>
{FT(2, False)}</div>''',
# 3 한도
f'''<div class="c bg-forest">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">국외근로 보수</div><div class="h1" style="margin-top:8px">비과세 한도</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#3d8bff">100</div><div class="tx">일반 국외근로<br><span style="color:#1b5fa8">월 100만 원</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">500</div><div class="tx">해외 건설현장·설계·감리<br><span style="color:#c0392b">월 500만 원</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">500</div><div class="tx">원양어선·국외항행 선박<br><span style="color:#1f8a57">월 500만 원</span></div></div>
</div>
{FT(3, True, '소득세법 시행령 제16조①')}</div>''',
# 4 OX
f'''<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:62px;font-weight:900;line-height:1.3;letter-spacing:-2px">급여를 한국 통장으로<br>받으면 비과세가<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">안 된다?</span></div>
<div class="ox x" style="left:60px;top:600px"></div>
<img class="ch" src="ch/wow-none.svg" style="left:470px;top:580px;width:480px">
<div class="note" style="top:1000px">정답은 <b class="hl" style="font-weight:900">X</b>! 근로 대가를<br><b style="font-weight:900">국내에서 받아도</b> 적용돼요.</div>
{FT(4, True, '소득세법 시행령 제16조②')}</div>''',
# 5 계산
f'''<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">해외 건설현장 월 700만 원 · 12개월 (가상)</div><div class="h1" style="font-size:62px;margin-top:6px">비과세 금액</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>월</small><b style="color:#2fa36b;font-size:60px">500만</b></div><div class="op">×12</div><div class="bx"><small>연간</small><b style="color:#ff5c8a;font-size:60px">6,000만</b></div></div>
<div class="total" style="top:610px"><small>한계세율 24% 가정</small><b>약 1,440만 원 절세</b><span>실제 세액은 공제·구간에 따라 다름</span></div>
<img class="ch" src="ch/smile-piggy.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e"><b style="color:#e0463c">해외 지사 사무직</b>이면<br>월 100만 원 → 연 1,200만</div>
{FT(5, True, '소득세법 제12조3호거목, 시행령 제16조')}</div>''',
# 6 체크포인트
f'''<div class="c bg-night">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:34px">놓치지 마세요</div><div class="h1" style="margin-top:8px">체크포인트</div></div>
<div class="rows" style="top:390px">
 <div class="row"><div class="ic" style="background:#2fa36b">①</div><div class="tx">매달 원천징수 때<br><span style="color:#1f8a57">비과세 빼고 계산</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">연말정산 누락 시<br><span style="color:#1b5fa8">5년 안 경정청구</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">외국에서 낸 세금<br><span style="color:#c0392b">외국납부세액공제</span></div></div>
</div>
{FT(6, True, '국세기본법 제45조의2, 소득세법 제57조')}</div>''',
# 7 상담 안내
_S217['CARDS'][6].replace('공익 출연 전에', '연말정산 전에').replace('<span class="hl">기한</span> 확인!', '<span class="hl">비과세</span> 확인!').replace('2026.11.27 현행', '2026.12.11 현행'),
]
