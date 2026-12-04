import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]

NUM = 256
SLUG = 'year-end-tax-checklist-2026'
CAT = '종합소득세'
DATE = '2026-12-04'
TITLE = '12월 31일이 지나면 늦습니다 — 2026년 연말 절세 체크리스트 10가지(연금계좌·IRP, 청약저축, 기부·고향사랑, 혼인신고, 노란우산, 카드, 부동산 잔금일, 상생임대 계약, 법인 결산)'
DESC = '올해 안에 해야 효과가 있는 절세 항목을 한 번에 정리했습니다. 연금저축·IRP 납입(연 900만 원 한도, 12~15% 세액공제), 주택청약종합저축(연 300만 원의 40% 소득공제), 기부금·고향사랑기부금, 2026년 12월 31일까지 혼인신고 시 50만 원 세액공제, 노란우산공제, 카드 사용액, 부동산 잔금일 조정, 상생임대차계약 체결 기한, 법인 결산 전 최저한세 점검까지 각각의 기준과 자세한 칼럼을 안내합니다. 소득세법 제59조의3·제98조, 조세특례제한법 제58조·제86조의3·제87조·제92조·제126조의2·제132조 등 기준. 2026-12-04 현행 법령 기준.'
OGDESC = '2026년 연말 절세 체크리스트 — 연금계좌, 청약저축, 기부, 혼인신고, 노란우산, 잔금일'
TAGS = ['연말절세', '연말정산', 'IRP', '연금저축', '혼인세액공제', '부산세무사']
ALTS = ['연말 절세 체크리스트 (표지)', '연말 절세 체크리스트 (상담 질문)', '연말 절세 체크리스트 (직장인)', '연말 절세 체크리스트 (O·X 퀴즈)', '연말 절세 체크리스트 (IRP 계산)', '연말 절세 체크리스트 (사장님·부동산)', '연말 절세 체크리스트 (상담 안내)']

BODY = '''<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
벌써 12월입니다. 세금은 대부분 <b>"그해에 얼마를 냈느냐, 언제 했느냐"</b>로 정해지기 때문에, <b>12월 31일이 지나면 되돌릴 수 없는 절세</b>가 많습니다. 오늘은 직장인·사장님·부동산을 가진 분들이 올해 안에 꼭 확인하셔야 할 10가지를 한 번에 모았습니다. 항목마다 자세한 칼럼을 연결해 두었으니 필요한 부분만 골라 보세요.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li><b>직장인</b>: 연금저축·IRP, 청약저축, 기부(고향사랑기부금 포함), 카드 사용액, 혼인신고(<b>2026.12.31.까지</b>)를 확인하세요.</li><li><b>사장님</b>: 노란우산공제 납입, 법인 결산 전 세액공제와 <b>최저한세</b> 점검이 필요합니다.</li><li><b>부동산</b>: 양도 <b>잔금일</b>을 언제로 할지, <b>상생임대차계약</b>(2026.12.31.까지 체결)을 챙기세요.</li></ol>
<div class="small" style="margin-top:8px">(각 항목의 근거 법령은 표와 연결 칼럼에 적었습니다 / 2026-12-04 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"올해가 한 달도 안 남았는데, 지금 해서 세금이 줄어드는 게 있을까요?"</div>

<h2>1. 직장인 — 12월 31일까지</h2>
<div class="tbl"><table>
<tr><th>항목</th><th>핵심 기준</th><th>자세히</th></tr>
<tr><td>① 연금저축·IRP</td><td>납입액의 12%(종합소득 4,500만 원 이하·근로소득만 있으면 총급여 5,500만 원 이하 15%) 세액공제. 연금저축 600만 원, 퇴직연금 합산 900만 원 한도</td><td><a href="/column/152-pension-account-tax-credit.html">칼럼 152</a></td></tr>
<tr><td>② 주택청약종합저축</td><td>총급여 7천만 원 이하 무주택 세대주(배우자) — 연 300만 원 한도 납입액의 40% 소득공제</td><td><a href="/column/208-housing-subscription-savings-deduction.html">칼럼 208</a></td></tr>
<tr><td>③ 기부금</td><td>1천만 원 이하 15%, 초과분 30% 세액공제, 못 받은 공제는 10년 이월</td><td><a href="/column/78-donation-tax-credit.html">칼럼 78</a></td></tr>
<tr><td>④ 고향사랑기부금</td><td>10만 원까지 110분의 100, 10만~20만 원 구간 40%(2026년 신설), 20만 원 초과 15%</td><td><a href="/column/211-hometown-love-donation-credit-2026.html">칼럼 211</a></td></tr>
<tr><td>⑤ 카드 사용액</td><td>총급여 25% 초과분부터 공제. 체크카드·현금영수증 30%, 전통시장·대중교통 40%. 2026년 사용분부터 자녀 수에 따라 한도 확대</td><td><a href="/column/185-credit-card-deduction-2026-children.html">칼럼 185</a></td></tr>
<tr><td>⑥ 혼인신고</td><td><b>2026.12.31.까지</b> 혼인신고하면 생애 1회 50만 원 세액공제(부부 각각)</td><td><a href="/column/167-marriage-tax-credit-2026.html">칼럼 167</a></td></tr>
</table></div>

<h2>2. 사장님 — 올해 안에</h2>
<div class="tbl"><table>
<tr><th>항목</th><th>핵심 기준</th><th>자세히</th></tr>
<tr><td>⑦ 노란우산공제</td><td>사업소득금액에 따라 연 600만·500만·400만·200만 원까지 소득공제(부동산임대업 소득 제외)</td><td><a href="/column/37-yellow-umbrella-deduction.html">칼럼 37</a></td></tr>
<tr><td>⑧ 법인 결산 점검</td><td>투자·고용 세액공제를 받아도 중소기업은 과세표준의 7%(최저한세) 아래로 내려가지 않음 — 못 받은 공제는 10년 이월</td><td><a href="/column/230-minimum-tax-sme-carryforward.html">칼럼 230</a></td></tr>
</table></div>

<h2>3. 부동산 — 날짜가 세금을 바꿉니다</h2>
<div class="tbl"><table>
<tr><th>항목</th><th>핵심 기준</th><th>자세히</th></tr>
<tr><td>⑨ 잔금일</td><td>양도·취득시기는 잔금일과 등기접수일 중 빠른 날. 올해 이미 판 부동산이 있으면 다음 해 1월로 잔금을 넘겨 합산을 피할 수 있음(등기를 먼저 넘기면 소용없음)</td><td><a href="/column/96-transfer-acquisition-date.html">칼럼 96</a></td></tr>
<tr><td>⑩ 상생임대차계약</td><td>직전 계약보다 5% 이하 인상한 새 계약을 <b>2026.12.31.까지</b> 체결(계약금 수령)해야 1세대1주택 거주요건 특례</td><td><a href="/column/55-win-win-rental-house.html">칼럼 55</a></td></tr>
</table></div>

<h2>4. 예를 들어 IRP에 지금 넣으면</h2>
<div class="tbl"><table>
<tr><th>구분</th><th>금액(원)</th></tr>
<tr><td>올해 연금저축·IRP 합계 납입액</td><td>9,000,000</td></tr>
<tr><td>세액공제율(총급여 5,500만 원 이하)</td><td>15%</td></tr>
<tr><td>연금계좌세액공제</td><td><b>1,350,000</b></td></tr>
</table></div>
<p>총급여 5,500만 원 이하 직장인이 12월 31일까지 연금계좌에 900만 원을 채우면 소득세에서 <b>135만 원</b>(지방소득세 포함 약 148만 원)을 공제받습니다. 다만 연금계좌는 오래 묶이는 돈이고 중도해지하면 공제받은 부분에 세금이 다시 붙으니, 생활 자금 계획과 함께 정하세요.</p>
<p class="small">※ python으로 계산·검산했습니다. 공제액은 낼 세금(산출세액) 범위 안에서만 효과가 있습니다.</p>

<h2>5. 한 장으로 점검하세요</h2>
<ul class="check">
<li>☐ 연금저축·IRP 올해 납입액 확인(900만 원까지)</li>
<li>☐ 청약저축 올해 납입액 확인(300만 원까지)</li>
<li>☐ 기부금·고향사랑기부금 영수증 확인</li>
<li>☐ 혼인 예정이라면 혼인신고 날짜 확인(12월 31일)</li>
<li>☐ 노란우산공제 납입액 확인(사장님)</li>
<li>☐ 법인 가결산으로 세액공제·최저한세 점검(법인)</li>
<li>☐ 부동산 잔금일·상생임대 계약일 확인</li>
</ul>
<p>올해 남은 날 동안 할 수 있는 것부터 하나씩 챙겨 보세요. 우리 집·우리 회사에 맞는 항목이 궁금하시면 편하게 상담해 주세요.</p>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>올해 급여명세서·원천징수 내역</td><td>예상 세액</td></tr>
<tr><td>연금저축·IRP·청약저축 납입 내역</td><td>남은 한도</td></tr>
<tr><td>법인 가결산 자료(법인)</td><td>세액공제·최저한세</td></tr>
<tr><td>부동산 매매계약서(예정)</td><td>잔금일</td></tr>
</table></div>
''' + _CTA

BASIS = '2026.12.04 현행 법령 기준'
def HD(): return '<div class="ver">2026 Ver.</div><div class="brand"><img src="mark.png">세무법인 인성</div>'
def FT(n, basis=True, law=''): return (f'<div class="basis">{law + " · " if law else ""}{BASIS}</div>' if basis else '') + f'<div class="pg">{n} / 7</div>'

_S217 = runpy.run_path(os.path.join(_D, 'spec217.py'))

CARDS = [
# 1 표지
f'''<div class="c bg-navy">{HD()}
<div class="bokeh" style="left:90px;top:220px;width:120px;height:120px;background:#ffe3b0;opacity:.3"></div>
<div class="bokeh" style="left:860px;top:260px;width:90px;height:90px;background:#9fe0ff;opacity:.35"></div>
<div class="cv-glow"></div>
<img class="ch" src="ch/wow-calc.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">12월 31일이 지나면 늦어요</div><div class="t">2026 연말<br>절세 체크리스트</div><div class="series">종합소득세 절세 series 22편</div></div>
{FT(1, False)}</div>''',
# 2 대화
f'''<div class="c dk bg-sky">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#1b5fa8">12월의 질문</div>
<div class="bub" style="left:60px;top:240px;width:820px"><div class="who">고객님</div><div class="say">지금 해도<br><span class="mk">세금</span>이 줄어드는<br>게 있나요?</div></div>
<div class="bub r" style="right:60px;top:690px;width:660px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">12월 31일까지<br><span class="hl">10가지</span> 챙기세요!</div></div>
<img class="ch" src="ch/smile-doc.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#1b5fa8">직장인부터 →</div>
{FT(2, False)}</div>''',
# 3 목록
f'''<div class="c bg-forest">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">직장인 연말 체크</div><div class="h1" style="margin-top:8px">채우고 확인할 것</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#3d8bff">①</div><div class="tx">연금저축 · IRP<br><span style="color:#1b5fa8">900만 원까지 12~15%</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">②</div><div class="tx">청약저축<br><span style="color:#1f8a57">300만 원의 40% 공제</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">기부 · 고향사랑<br><span style="color:#c0392b">10만 원은 거의 전액</span></div></div>
</div>
{FT(3, True, '소득세법 제59조의3, 조특법 제58조·제87조')}</div>''',
# 4 OX
f'''<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:62px;font-weight:900;line-height:1.3;letter-spacing:-2px">혼인 세액공제 50만 원,<br>내년에 혼인신고해도<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">받을 수 있다?</span></div>
<div class="ox x" style="left:60px;top:600px"></div>
<img class="ch" src="ch/wow-none.svg" style="left:470px;top:580px;width:480px">
<div class="note" style="top:1000px">정답은 <b class="hl" style="font-weight:900">X</b>! 현행법상<br><b style="font-weight:900">2026.12.31.까지 혼인신고</b>분만이에요.</div>
{FT(4, True, '조특법 제92조')}</div>''',
# 5 계산
f'''<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">총급여 5,500만 원 이하 직장인 (예시)</div><div class="h1" style="font-size:62px;margin-top:6px">IRP 채우면</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>연금계좌 납입</small><b style="color:#16213e">900만</b></div><div class="op">×</div><div class="bx"><small>공제율</small><b style="color:#2fa36b">15%</b></div></div>
<div class="total" style="top:610px"><small>연금계좌세액공제</small><b>135만 원</b><span>지방소득세 포함 약 148만 원</span></div>
<img class="ch" src="ch/smile-piggy.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e"><b style="color:#e0463c">참고</b><br>· 낼 세금 범위에서만 효과<br>· 중도해지 시 다시 과세</div>
{FT(5, True, '소득세법 제59조의3')}</div>''',
# 6 확인
f'''<div class="c bg-orange">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#fff3c4;font-size:34px">사장님 · 부동산</div><div class="h1" style="margin-top:8px">날짜가 세금</div></div>
<div class="rows" style="top:390px">
 <div class="row"><div class="ic" style="background:#2fa36b">①</div><div class="tx">노란우산공제<br><span style="color:#1f8a57">최대 600만 원 공제</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">부동산 잔금일<br><span style="color:#1b5fa8">1월로 넘기면 분산</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">상생임대 계약<br><span style="color:#c0392b">12월 31일까지</span></div></div>
</div>
{FT(6, True, '조특법 제86조의3, 소득세법 제98조')}</div>''',
# 7 상담 안내
_S217['CARDS'][6].replace('공익 출연 전에', '올해가 가기 전에').replace('<span class="hl">기한</span> 확인!', '<span class="hl">절세</span> 확인!').replace('2026.11.27 현행', '2026.12.04 현행'),
]
