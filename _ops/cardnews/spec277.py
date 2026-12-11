import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]

NUM = 277
SLUG = 'employee-side-job-income-tax'
CAT = '종합소득세'
DATE = '2026-12-11'
TITLE = '직장인인데 유튜브·블로그·배달 부업 수입이 있다면 — 연말정산으로 끝나지 않습니다, 다음 해 5월에 월급과 합쳐 신고, 계속·반복이면 사업소득·일시적이면 기타소득, 3.3% 떼인 세금은 정산'
DESC = '근로소득만 있으면 연말정산으로 끝나지만, 유튜브 광고·블로그 원고료·배달 대행 등 부업 소득이 있으면 다음 해 5월 1일~31일에 근로소득과 합산해 종합소득세를 확정신고해야 합니다. 영리를 목적으로 계속·반복하면 사업소득, 일시적이면 기타소득으로 구분하며, 기타소득금액이 연 300만 원 이하이면 분리과세를 선택할 수 있습니다. 지급할 때 떼인 3.3%(사업소득)나 8.8%(기타소득)는 신고 때 정산합니다. 소득세법 제14조·제19조·제21조·제70조·제73조·제129조 기준. 2026-12-11 현행 법령 기준.'
OGDESC = '소득세법 제19조·제70조·제73조'
TAGS = ['직장인부업', '유튜브세금', '종합소득세', '5월신고', '사업소득', '부산세무사']
ALTS = ['직장인 부업 세금 (표지)', '직장인 부업 세금 (상담 질문)', '직장인 부업 세금 (소득 구분)', '직장인 부업 세금 (O·X 퀴즈)', '직장인 부업 세금 (계산)', '직장인 부업 세금 (준비 사항)', '직장인 부업 세금 (상담 안내)']

BODY = '''<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
요즘은 직장을 다니면서 유튜브·블로그·스마트스토어·배달 대행 등으로 <b>부업 수입</b>을 올리시는 분이 많습니다. 그런데 <b>"회사에서 연말정산을 했으니 끝난 것 아닌가요?"</b>라고 생각하시다가 나중에 가산세 안내를 받는 경우가 있습니다. 오늘은 직장인 부업 소득의 신고 방법을 정리해 드리겠습니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li><b>근로소득만 있을 때</b>만 연말정산으로 끝납니다. 부업 소득이 있으면 다음 해 <b>5월 1일~31일</b>에 월급과 합쳐 종합소득세를 신고해야 합니다.</li><li>영리를 목적으로 <b>계속·반복</b>하면 <b>사업소득</b>(3.3% 원천징수), <b>일시적</b>이면 <b>기타소득</b>(8.8% 원천징수)입니다. 기타소득금액 연 300만 원 이하는 분리과세를 고를 수 있습니다.</li><li>지급받을 때 떼인 세금은 신고 때 정산되어, 다른 소득과 합친 세율에 따라 <b>더 내거나 돌려받습니다</b>.</li></ol>
<div class="small" style="margin-top:8px">(소득세법 제14조·제19조·제21조·제70조·제73조·제129조 / 2026-12-11 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"회사 다니면서 유튜브로 1년에 1,200만 원을 벌었는데, 연말정산 말고 따로 할 게 있나요?"</div>

<h2>사례로 먼저 보겠습니다</h2>
<p>최○○ 님(가칭)은 회사원으로 2026년 총급여가 <b>5,000만 원</b>이고 연말정산을 했습니다. 주말마다 운영하는 유튜브 채널로 국내 MCN 회사에서 <b>1,200만 원</b>을 받으면서 3.3%를 떼였고, 장부로 정리한 장비·편집 비용 등 경비는 <b>600만 원</b>입니다.</p>
<p class="small">※ 이해를 돕기 위해 구성한 가상 사례입니다.</p>

<h2>1. 부업 소득은 어떻게 구분하나요</h2>
<div class="tbl"><table>
<tr><th>구분</th><th>사업소득</th><th>기타소득</th></tr>
<tr><td>판단 기준</td><td>영리 목적으로 <b>계속·반복적</b>으로 하는 활동(유튜브 채널 운영, 배달 대행 등)</td><td><b>일시적·우발적</b> 강연·원고 등</td></tr>
<tr><td>원천징수</td><td>3%(지방세 포함 3.3%)</td><td>필요경비 60% 뺀 금액의 20%(지급액의 8.8%)</td></tr>
<tr><td>5월 신고</td><td>근로소득과 <b>반드시 합산</b></td><td>기타소득금액 연 300만 원 이하면 분리과세 선택 가능, 넘으면 합산</td></tr>
<tr><td>근거</td><td>소득세법 제19조①21호, 제129조①3호</td><td>제21조, 제14조③8호(<a href="/column/101-other-income-lecture-fee.html">칼럼 101</a>)</td></tr>
</table></div>
<p>근로소득만 있는 사람은 확정신고를 하지 않아도 되지만(제73조①1호), 사업소득·기타소득이 더해지면 이 예외가 적용되지 않습니다. 계속적으로 부업을 한다면 사업자등록 여부도 함께 검토해야 합니다.</p>

<h2>2. 최○○ 님 사례(대략 계산)</h2>
<div class="tbl"><table>
<tr><th>구분</th><th>금액(원)</th></tr>
<tr><td>유튜브 수입</td><td>12,000,000</td></tr>
<tr><td>필요경비(장부)</td><td>△6,000,000</td></tr>
<tr><td>사업소득금액(근로소득금액에 합산)</td><td>6,000,000</td></tr>
<tr><td>늘어나는 소득세(한계세율 15% 가정)</td><td>약 900,000</td></tr>
<tr><td>이미 떼인 소득세(3%)</td><td>△360,000</td></tr>
<tr><td><b>5월에 추가로 낼 소득세(대략)</b></td><td><b>약 540,000</b></td></tr>
</table></div>
<p>월급 5,000만 원인 경우 과세표준이 대개 1,400만~5,000만 원 구간(세율 15%)에 있어 부업 소득 600만 원에 약 15%가 더해집니다. 실제 세액은 공제 항목에 따라 달라지며, 지방소득세(10%)는 별도입니다. 장부 없이 신고하면 경비율로 계산합니다(<a href="/column/90-estimated-income-expense-rate.html">칼럼 90</a>).</p>
<p class="small">※ python으로 계산·검산했습니다(한계세율로 단순화한 계산).</p>

<h2>3. 이렇게 준비하세요</h2>
<ul class="check">
<li>☐ 부업 수입이 <b>계속·반복</b>되는지 판단하고, 필요하면 <b>사업자등록</b>을 했다.</li>
<li>☐ 장비·소프트웨어·촬영 소품 등 <b>경비 영수증</b>을 모아 두었다.</li>
<li>☐ 연말정산 원천징수영수증과 부업 <b>지급명세(3.3%·8.8%)</b>를 홈택스에서 확인했다.</li>
<li>☐ 5월 신고를 놓치면 <b>무신고가산세</b>가 붙는다는 점을 알고 있다(<a href="/column/257-tax-penalty-basics-nonfiling-underreporting.html">칼럼 257</a>).</li>
</ul>
<p>부업이 커지면 경비 처리와 장부가 세금을 크게 좌우합니다. 처음 신고하시는 분도 편하게 상담해 주세요.</p>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>근로소득 원천징수영수증</td><td>근로소득금액·기납부세액</td></tr>
<tr><td>부업 수입 내역·지급명세서</td><td>총수입금액·원천징수세액</td></tr>
<tr><td>경비 영수증·카드 내역</td><td>필요경비</td></tr>
<tr><td>사업자등록증(있는 경우)</td><td>업종·장부 의무</td></tr>
</table></div>
''' + _CTA

BASIS = '2026.12.11 현행 법령 기준'
def HD(): return '<div class="ver">2026 Ver.</div><div class="brand"><img src="mark.png">세무법인 인성</div>'
def FT(n, basis=True, law=''): return (f'<div class="basis">{law + " · " if law else ""}{BASIS}</div>' if basis else '') + f'<div class="pg">{n} / 7</div>'

_S217 = runpy.run_path(os.path.join(_D, 'spec217.py'))

CARDS = [
# 1 표지
f'''<div class="c bg-pink">{HD()}
<div class="bokeh" style="left:90px;top:220px;width:120px;height:120px;background:#ffe3b0;opacity:.3"></div>
<div class="bokeh" style="left:860px;top:260px;width:90px;height:90px;background:#fff;opacity:.35"></div>
<div class="cv-glow"></div>
<img class="ch" src="ch/wink-doc.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">직장인 유튜브·블로그 부업</div><div class="t">5월에 월급과<br>합쳐 신고</div><div class="series">종합소득세 절세 series 29편</div></div>
{FT(1, False)}</div>''',
# 2 대화
f'''<div class="c dk bg-sky">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#1b5fa8">직장인의 질문</div>
<div class="bub" style="left:60px;top:240px;width:820px"><div class="who">최○○ 님</div><div class="say">연말정산 했는데<br><span class="mk">유튜브 수입</span>도<br>신고하나요?</div></div>
<div class="bub r" style="right:60px;top:690px;width:660px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">네, <span class="hl">5월에 합산</span><br>신고하셔야 해요</div></div>
<img class="ch" src="ch/smile-doc.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#1b5fa8">구분 보기 →</div>
{FT(2, False)}</div>''',
# 3 구분
f'''<div class="c bg-forest">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">부업 소득은 둘 중 하나</div><div class="h1" style="margin-top:8px">소득 구분</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#e0463c">①</div><div class="tx">계속·반복<br><span style="color:#c0392b">사업소득 3.3%</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">일시적<br><span style="color:#1b5fa8">기타소득 8.8%</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">③</div><div class="tx">기타소득 300만 이하<br><span style="color:#1f8a57">분리과세 선택</span></div></div>
</div>
{FT(3, True, '소득세법 제19조①21호·제21조·제14조③8호')}</div>''',
# 4 OX
f'''<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:62px;font-weight:900;line-height:1.3;letter-spacing:-2px">3.3%를 떼였으니<br>부업 소득은<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">신고 안 해도 된다?</span></div>
<div class="ox x" style="left:60px;top:600px"></div>
<img class="ch" src="ch/wow-none.svg" style="left:470px;top:580px;width:480px">
<div class="note" style="top:1000px">정답은 <b class="hl" style="font-weight:900">X</b>! 3.3%는 미리 낸 세금,<br><b style="font-weight:900">5월에 합산해 정산</b>해요.</div>
{FT(4, True, '소득세법 제70조①·제73조①')}</div>''',
# 5 계산
f'''<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">월급 5,000만 · 유튜브 1,200만 · 경비 600만</div><div class="h1" style="font-size:62px;margin-top:6px">5월 추가 세금</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>600만 × 15%</small><b style="color:#ff5c8a">약 90만</b></div><div class="op">−</div><div class="bx"><small>떼인 3%</small><b style="color:#2fa36b">36만</b></div></div>
<div class="total" style="top:610px"><small>한계세율로 단순화한 계산</small><b>약 54만 원 추가</b><span>지방소득세 별도</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e"><b style="color:#e0463c">포인트</b><br>· 경비 영수증이 세금을 줄여요<br>· 신고 안 하면 가산세</div>
{FT(5, True, '소득세법 제19조②·제55조')}</div>''',
# 6 준비
f'''<div class="c bg-orange">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#fff3c4;font-size:34px">지금부터 챙기세요</div><div class="h1" style="margin-top:8px">5월 신고 준비</div></div>
<div class="rows" style="top:390px">
 <div class="row"><div class="ic" style="background:#e0463c">①</div><div class="tx">장비·편집 비용<br><span style="color:#c0392b">영수증 보관</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">계속하는 부업이면<br><span style="color:#1b5fa8">사업자등록 검토</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">③</div><div class="tx">홈택스에서<br><span style="color:#1f8a57">지급명세 확인</span></div></div>
</div>
{FT(6, True, '소득세법 제70조④')}</div>''',
# 7 상담 안내
_S217['CARDS'][6].replace('공익 출연 전에', '부업 수입이 있다면').replace('<span class="hl">기한</span> 확인!', '<span class="hl">5월 신고</span> 확인!').replace('2026.11.27 현행', '2026.12.11 현행'),
]
