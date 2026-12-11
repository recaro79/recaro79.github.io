import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]

NUM = 283
SLUG = 'business-income-tax-calculation-steps'
CAT = '종합소득세'
DATE = '2026-12-11'
TITLE = '사장님 종합소득세는 이렇게 계산합니다, 한눈에 — 매출에서 경비를 빼고, 인적공제·국민연금 공제, 세율 6~45%, 자녀세액공제(2026년 9세 이상)·표준세액공제, 11월 중간예납 차감, 지방소득세 10%'
DESC = '개인사업자의 종합소득세는 ① 총수입금액 − 필요경비 = 사업소득금액 ② 다른 종합소득 합산 ③ 인적공제(1명당 150만 원 등)·연금보험료 공제 등 소득공제 ④ 과세표준 × 기본세율 6~45% ⑤ 자녀세액공제·표준세액공제(7만 원, 성실사업자 12만 원) 등 세액공제·감면 ⑥ 중간예납·원천징수세액 차감 ⑦ 지방소득세 10% 순서로 계산해 다음 해 5월에 신고합니다. 연 매출 3억 원 음식점 사례로 단계별로 계산했습니다. 소득세법 제19조·제50조·제51조의3·제55조·제59조의2·제59조의4·제70조 기준. 2026-12-11 현행 법령 기준.'
OGDESC = '소득세법 제19·50·51의3·55·59의2·59의4·70조'
TAGS = ['종합소득세계산', '개인사업자', '5월신고', '필요경비', '세액공제', '부산세무사']
ALTS = ['종합소득세 계산 한눈에 (표지)', '종합소득세 계산 한눈에 (상담 질문)', '종합소득세 계산 한눈에 (순서)', '종합소득세 계산 한눈에 (O·X 퀴즈)', '종합소득세 계산 한눈에 (계산)', '종합소득세 계산 한눈에 (세율표)', '종합소득세 계산 한눈에 (상담 안내)']

BODY = '''<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
개인사업자 사장님들께 5월 종합소득세는 1년 장사를 정리하는 일입니다. <b>"매출이 3억 원이면 세금이 얼마쯤 나오나요?"</b>라는 질문에 답하려면 계산 순서를 알아야 합니다. 오늘은 개인사업자 종합소득세 계산을 단계별로 정리해 드리겠습니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li>종합소득세는 <b>매출 − 경비 = 소득금액 → 소득공제 → 과세표준 × 세율 → 세액공제 → 미리 낸 세금 차감</b> 순서로 계산합니다.</li><li>세율은 과세표준에 따라 <b>6~45%</b>이고, 자녀세액공제는 <b>2026년 귀속분부터 9세 이상</b>(2017년생 제외) 자녀가 대상입니다.</li><li>11월에 낸 <b>중간예납</b>은 5월에 빼 주고, 소득세의 <b>10%를 지방소득세</b>로 따로 냅니다.</li></ol>
<div class="small" style="margin-top:8px">(소득세법 제19조·제50조·제51조의3·제55조·제59조의2·제59조의4·제70조 / 2026-12-11 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"음식점 매출이 3억 원인데, 내년 5월에 종합소득세가 얼마쯤 나올까요?"</div>

<h2>사례로 먼저 보겠습니다</h2>
<p>오○○ 사장님(가칭)은 음식점을 운영하며 2026년 매출(총수입금액) <b>3억 원</b>, 장부로 정리한 경비 <b>2억 4천만 원</b>입니다. 배우자(소득 없음)와 10살·12살 자녀 두 명을 부양하고, 국민연금 보험료로 300만 원을 냈습니다. 11월 중간예납으로 <b>250만 원</b>을 냈고, 다른 소득은 없습니다.</p>
<p class="small">※ 이해를 돕기 위해 구성한 가상 사례입니다.</p>

<h2>1. 단계별 계산</h2>
<div class="tbl"><table>
<tr><th>단계</th><th>내용</th><th>금액(원)</th></tr>
<tr><td>① 총수입금액</td><td>매출</td><td>300,000,000</td></tr>
<tr><td>② 필요경비</td><td>재료비·인건비·임차료·감가상각비 등(장부·증빙)</td><td>△240,000,000</td></tr>
<tr><td>③ 사업소득금액</td><td>(다른 종합소득이 있으면 합산)</td><td>60,000,000</td></tr>
<tr><td>④ 소득공제</td><td>인적공제 4명 × 150만 원 + 국민연금 보험료 300만 원</td><td>△9,000,000</td></tr>
<tr><td>⑤ 과세표준</td><td></td><td>51,000,000</td></tr>
<tr><td>⑥ 산출세액</td><td>624만 원 + 5천만 원 초과분 × 24%</td><td>6,480,000</td></tr>
<tr><td>⑦ 세액공제</td><td>자녀세액공제 2명 55만 원 + 표준세액공제 7만 원</td><td>△620,000</td></tr>
<tr><td>⑧ 결정세액</td><td></td><td>5,860,000</td></tr>
<tr><td>⑨ 기납부세액</td><td>11월 중간예납</td><td>△2,500,000</td></tr>
<tr><td>⑩ <b>5월에 낼 소득세</b></td><td></td><td><b>3,360,000</b></td></tr>
<tr><td>⑪ 지방소득세</td><td>결정세액의 10%(따로 신고·납부)</td><td>586,000</td></tr>
</table></div>
<p class="small">※ python으로 계산·검산했습니다. 장부 대신 경비율로 신고하면 소득금액이 달라집니다(<a href="/column/90-estimated-income-expense-rate.html">칼럼 90</a>).</p>

<h2>2. 종합소득세 기본세율(2026년 귀속)</h2>
<div class="tbl"><table>
<tr><th>과세표준</th><th>세율</th></tr>
<tr><td>1,400만 원 이하</td><td>6%</td></tr>
<tr><td>1,400만~5,000만 원</td><td>84만 원 + 초과분 15%</td></tr>
<tr><td>5,000만~8,800만 원</td><td>624만 원 + 초과분 24%</td></tr>
<tr><td>8,800만~1억 5천만 원</td><td>1,536만 원 + 초과분 35%</td></tr>
<tr><td>1억 5천만~3억 원</td><td>3,706만 원 + 초과분 38%</td></tr>
<tr><td>3억~5억 원</td><td>9,406만 원 + 초과분 40%</td></tr>
<tr><td>5억~10억 원</td><td>1억 7,406만 원 + 초과분 42%</td></tr>
<tr><td>10억 원 초과</td><td>3억 8,406만 원 + 초과분 45%</td></tr>
</table></div>
<p>자녀세액공제 나이 기준은 2026년 4월 법 개정으로 2026년 9세 이상(2017년생 제외), 2027년 10세, 2028년 11세, 2029년 12세, 2030년부터 13세 이상으로 올라갑니다(<a href="/column/226-child-birth-adoption-tax-credit.html">칼럼 226</a>). 표준세액공제는 근로소득이 없는 사업자 7만 원, 성실사업자 12만 원입니다(제59조의4제9항).</p>

<h2>3. 세금을 줄이는 점검 포인트</h2>
<ul class="check">
<li>☐ 사업용 카드·세금계산서 등 <b>적격 증빙</b>으로 경비를 챙겼다(<a href="/column/140-expense-evidence-penalty.html">칼럼 140</a>).</li>
<li>☐ 사장님 본인 <b>건강보험료</b>를 필요경비로 넣었다(<a href="/column/177-owner-social-insurance-deduction.html">칼럼 177</a>).</li>
<li>☐ <b>노란우산공제</b>(<a href="/column/37-yellow-umbrella-deduction.html">칼럼 37</a>)와 <b>중소기업 특별세액감면</b>(<a href="/column/64-sme-special-tax-reduction.html">칼럼 64</a>) 대상인지 확인했다.</li>
<li>☐ 부양가족 공제를 <b>배우자와 겹치지 않게</b> 정했다.</li>
</ul>
<p>종합소득세는 12월 31일 전에 할 수 있는 절세가 많습니다. 결산 전에 편하게 상담해 주세요.</p>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>매출 자료(카드·현금영수증·세금계산서)</td><td>총수입금액</td></tr>
<tr><td>경비 증빙·인건비 신고 내역</td><td>필요경비</td></tr>
<tr><td>가족관계증명서·국민연금 납부 내역</td><td>소득공제</td></tr>
<tr><td>중간예납 고지서·납부 영수증</td><td>기납부세액</td></tr>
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
<img class="ch" src="ch/smile-calc.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">사장님 종합소득세 한눈에</div><div class="t">매출 3억 원이면<br>세금은?</div><div class="series">종합소득세 절세 series 30편</div></div>
{FT(1, False)}</div>''',
# 2 대화
f'''<div class="c dk bg-cream">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#a0522d">사장님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:820px"><div class="who">오○○ 사장님</div><div class="say">매출 <span class="mk">3억 원</span>이면<br>5월에 세금이<br>얼마인가요?</div></div>
<div class="bub r" style="right:60px;top:690px;width:660px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">중간예납 빼고<br><span class="hl">약 336만 원</span></div></div>
<img class="ch" src="ch/smile-doc.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#a0522d">순서 보기 →</div>
{FT(2, False)}</div>''',
# 3 순서
f'''<div class="c bg-forest">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">이 순서로 계산해요</div><div class="h1" style="margin-top:8px">종합소득세 계산</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#e0463c">①</div><div class="tx">매출 − 경비<br><span style="color:#c0392b">사업소득금액</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">− 인적·연금 공제<br><span style="color:#1b5fa8">과세표준 × 세율</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">③</div><div class="tx">− 세액공제 − 중간예납<br><span style="color:#1f8a57">5월 납부세액</span></div></div>
</div>
{FT(3, True, '소득세법 제19조②·제55조·제70조')}</div>''',
# 4 OX
f'''<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:62px;font-weight:900;line-height:1.3;letter-spacing:-2px">2026년 귀속도<br>8세 자녀면<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">자녀세액공제?</span></div>
<div class="ox x" style="left:60px;top:600px"></div>
<img class="ch" src="ch/wow-none.svg" style="left:470px;top:580px;width:480px">
<div class="note" style="top:1000px">정답은 <b class="hl" style="font-weight:900">X</b>! 법 개정으로 2026년은<br><b style="font-weight:900">9세 이상(2017년생 제외)</b>이에요.</div>
{FT(4, True, '소득세법 제59조의2①, 부칙(2026.4.21.) 제2조')}</div>''',
# 5 계산
f'''<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">매출 3억 · 경비 2.4억 · 4인 가족 (가상 사례)</div><div class="h1" style="font-size:62px;margin-top:6px">5월 세금</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>과세표준</small><b style="color:#2fa36b">5,100만</b></div><div class="op">→</div><div class="bx"><small>결정세액</small><b style="color:#ff5c8a">586만</b></div></div>
<div class="total" style="top:610px"><small>중간예납 250만 원 차감</small><b>336만 원</b><span>지방소득세 58.6만 원 별도</span></div>
<img class="ch" src="ch/smile-piggy.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e"><b style="color:#e0463c">세액공제</b><br>· 자녀 2명 55만<br>· 표준세액공제 7만</div>
{FT(5, True, '소득세법 제55조·제59조의2·제59조의4⑨')}</div>''',
# 6 세율
f'''<div class="c bg-night">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:34px">과세표준별</div><div class="h1" style="margin-top:8px">기본세율</div></div>
<div class="rows" style="top:390px">
 <div class="row"><div class="ic" style="background:#2fa36b">①</div><div class="tx">1,400만 이하 6%<br><span style="color:#1f8a57">5,000만 이하 15%</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">8,800만 이하 24%<br><span style="color:#1b5fa8">1.5억 이하 35%</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">3억 이하 38%<br><span style="color:#c0392b">10억 초과 45%</span></div></div>
</div>
{FT(6, True, '소득세법 제55조①')}</div>''',
# 7 상담 안내
_S217['CARDS'][6].replace('공익 출연 전에', '결산 전에').replace('<span class="hl">기한</span> 확인!', '<span class="hl">절세</span> 점검!').replace('2026.11.27 현행', '2026.12.11 현행'),
]
