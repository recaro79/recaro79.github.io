import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]

NUM = 251
SLUG = 'isa-account-tax-free-limit'
CAT = '종합소득세'
DATE = '2026-12-04'
TITLE = 'ISA(개인종합자산관리계좌), 세금이 얼마나 줄까요 — 이자·배당 200만 원(서민형 400만 원)까지 비과세, 넘는 금액은 9% 분리과세, 3년 이상 유지, 만기 후 연금계좌로 옮기면 추가 세액공제'
DESC = '19세 이상(직전 연도 근로소득이 있으면 15세 이상) 거주자가 ISA에 가입하면 계좌에서 생긴 이자·배당소득(손실과 통산)을 해지할 때 200만 원(총급여 5천만 원 이하·종합소득 3,800만 원 이하 등 서민형은 400만 원)까지 비과세하고, 넘는 금액은 9%로 분리과세해 종합소득에 합산하지 않습니다. 1인 1계좌, 계약기간 3년 이상, 연 2천만 원·총 1억 원 납입 한도이며, 3년 안에 해지하면 감면세액을 추징합니다. 조세특례제한법 제91조의18 기준. 2026-12-04 현행 법령 기준.'
OGDESC = '조세특례제한법 제91조의18, 소득세법 제59조의3'
TAGS = ['ISA', '개인종합자산관리계좌', '비과세', '분리과세', '연금계좌', '부산세무사']
ALTS = ['ISA 비과세 (표지)', 'ISA 비과세 (상담 질문)', 'ISA 비과세 (가입 요건)', 'ISA 비과세 (O·X 퀴즈)', 'ISA 비과세 (세금 계산)', 'ISA 비과세 (한도)', 'ISA 비과세 (상담 안내)']

BODY = '''<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
예금 이자나 펀드·주식 배당을 받으면 보통 <b>15.4%</b>(지방소득세 포함)를 세금으로 떼고, 한 해 금융소득이 2천만 원을 넘으면 종합소득세까지 걱정해야 합니다. 이럴 때 많이 쓰는 절세 통장이 <b>ISA(개인종합자산관리계좌)</b>입니다. 계좌 안에서 생긴 이익을 모아 <b>200만 원(서민형 400만 원)까지 비과세</b>하고, 넘는 금액도 <b>9%</b>로 낮게 과세합니다. 오늘은 ISA의 세금 혜택과 주의할 점을 정리해 드리겠습니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li>ISA에서 생긴 이자·배당소득은 손실과 합쳐 계산한 뒤 <b>200만 원</b>(서민형 <b>400만 원</b>)까지 비과세, 넘는 금액은 <b>9% 분리과세</b>(종합소득 합산 안 함)입니다.</li><li>1인 1계좌, 계약기간 <b>3년 이상</b>, 납입 한도 <b>연 2천만 원(미납분 이월)·총 1억 원</b>입니다. 3년 안에 해지하면 감면받은 세금을 추징합니다(사망·해외이주 등 예외).</li><li>3년이 지난 뒤 계좌 잔액을 <b>연금계좌로 옮기면</b> 옮긴 금액의 10%(최대 300만 원)를 연금계좌세액공제 대상에 더할 수 있습니다.</li></ol>
<div class="small" style="margin-top:8px">(조세특례제한법 제91조의18, 소득세법 제59조의3 / 2026-12-04 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"예금 대신 ISA에 넣으면 세금이 얼마나 줄어드나요? 저는 연봉이 4,500만 원입니다."</div>

<h2>사례로 먼저 보겠습니다</h2>
<p>회사원 권○○ 님(가칭, 직전 연도 총급여 4,500만 원)은 ISA에 가입해 3년 동안 예금·펀드·배당주에 투자했고, 만기에 이자·배당 순이익이 <b>600만 원</b>이 되었습니다.</p>
<p class="small">※ 이해를 돕기 위해 구성한 가상 사례입니다.</p>

<h2>1. 누가, 어떻게 가입하나요</h2>
<div class="tbl"><table>
<tr><th>구분</th><th>내용</th><th>근거</th></tr>
<tr><td>가입 대상</td><td>가입일(연장일) 기준 <b>19세 이상</b> 거주자, 또는 <b>15세 이상</b>으로 직전 연도 근로소득이 있는 거주자</td><td>조특법 제91조의18제1항</td></tr>
<tr><td>서민형(400만 원)</td><td>직전 연도 <b>총급여 5천만 원 이하</b>(근로소득만 있는 경우 등), 또는 <b>종합소득금액 3,800만 원 이하</b>, 일정 농어민</td><td>같은 조 제2항제1호</td></tr>
<tr><td>일반형(200만 원)</td><td>그 밖의 가입자</td><td>같은 항 제2호</td></tr>
<tr><td>계좌 요건</td><td>1인 1계좌, 계약기간 3년 이상, 연 2천만 원 × (1 + 경과 연수, 최대 4년) − 누적 납입액, 총 1억 원 한도</td><td>같은 조 제3항</td></tr>
<tr><td>운용 대상</td><td>예금·적금, 국내 펀드, 파생결합증권, 상장주식 등</td><td>같은 항 제3호</td></tr>
</table></div>

<h2>2. 권○○ 님 사례 — 일반 계좌와 비교</h2>
<div class="tbl"><table>
<tr><th>구분</th><th>일반 계좌(원)</th><th>ISA 서민형(원)</th></tr>
<tr><td>이자·배당 이익</td><td>6,000,000</td><td>6,000,000</td></tr>
<tr><td>비과세</td><td>-</td><td>△4,000,000</td></tr>
<tr><td>과세 대상</td><td>6,000,000</td><td>2,000,000</td></tr>
<tr><td>세율</td><td>14%</td><td>9%</td></tr>
<tr><td>소득세</td><td>840,000</td><td><b>180,000</b></td></tr>
</table></div>
<p>같은 이익이라도 소득세가 <b>84만 원 → 18만 원</b>으로 줄어 <b>66만 원</b>을 아낄 수 있습니다(지방소득세는 각각 소득세의 10% 별도). 또 ISA의 소득은 <b>금융소득 종합과세 2천만 원 기준</b>에도 합산되지 않습니다(<a href="/column/60-financial-income-comprehensive-tax.html">칼럼 60</a>).</p>
<p class="small">※ python으로 계산·검산했습니다. 일반 계좌는 이자·배당 원천징수세율 14%를 적용한 단순 비교이며, 실제로는 상품별 과세 여부(국내 상장주식 매매차익 등)에 따라 달라집니다.</p>

<h2>3. 주의할 점</h2>
<ul class="check">
<li>✔ <b>3년 안에 해지</b>하면 그동안 비과세·저율과세로 덜 낸 세금을 추징합니다. 다만 사망·해외이주 등 부득이한 사유는 예외입니다(같은 조 제7항).</li>
<li>✔ 3년 안에 <b>납입 원금을 넘는 금액</b>을 인출하면 중도해지로 봅니다(같은 조 제8항).</li>
<li>✔ 15세 이상 근로소득 요건으로 가입했는데 국세청 확인 결과 요건이 안 되면 그날 해지된 것으로 봅니다(같은 조 제10항).</li>
<li>✔ 3년 이후 잔액을 연금계좌로 옮기면 만기로 보며, 옮긴 금액의 10%(최대 300만 원)를 연금계좌세액공제에 더할 수 있습니다(<a href="/column/152-pension-account-tax-credit.html">칼럼 152</a>).</li>
</ul>

<h2>4. 이렇게 점검하세요</h2>
<ul class="check">
<li>☐ 직전 연도 소득으로 <b>서민형(400만 원)</b> 해당 여부를 확인했다.</li>
<li>☐ <b>3년 이상</b> 유지할 수 있는 자금인지 확인했다.</li>
<li>☐ 연간 납입 한도(미납분 이월)를 계획에 반영했다.</li>
<li>☐ 만기 후 <b>연금계좌 이전</b>까지 함께 계획했다.</li>
</ul>
<p>금융소득이 많으시거나 은퇴 자금을 준비하신다면 ISA와 연금계좌를 함께 설계해 보세요. 편하게 상담해 주세요.</p>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>직전 연도 근로소득 원천징수영수증·종합소득세 신고서</td><td>서민형 여부</td></tr>
<tr><td>보유 금융상품 목록</td><td>금융소득 규모</td></tr>
<tr><td>연금저축·IRP 납입 내역</td><td>연금계좌 이전 계획</td></tr>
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
<img class="ch" src="ch/wow-piggy.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">절세 통장 ISA</div><div class="t">이자·배당<br>400만 원까지 비과세</div><div class="series">종합소득세 절세 series 18편</div></div>
{FT(1, False)}</div>''',
# 2 대화
f'''<div class="c dk bg-sky">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#1b5fa8">회사원의 질문</div>
<div class="bub" style="left:60px;top:240px;width:820px"><div class="who">권○○ 님</div><div class="say">ISA에 넣으면<br><span class="mk">세금</span>이 얼마나<br>줄어요?</div></div>
<div class="bub r" style="right:60px;top:690px;width:660px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">서민형이면<br><span class="hl">400만 원</span> 비과세!</div></div>
<img class="ch" src="ch/smile-thumb.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#1b5fa8">요건 보기 →</div>
{FT(2, False)}</div>''',
# 3 목록
f'''<div class="c bg-forest">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">ISA 기본 규칙</div><div class="h1" style="margin-top:8px">가입 요건</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#3d8bff">①</div><div class="tx">19세 이상<br><span style="color:#1b5fa8">근로소득 있으면 15세</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">②</div><div class="tx">1인 1계좌<br><span style="color:#1f8a57">3년 이상 유지</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">납입 한도<br><span style="color:#c0392b">연 2천만 · 총 1억</span></div></div>
</div>
{FT(3, True, '조특법 제91조의18①③')}</div>''',
# 4 OX
f'''<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:62px;font-weight:900;line-height:1.3;letter-spacing:-2px">ISA를 1년 만에<br>해지해도<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">비과세 그대로?</span></div>
<div class="ox x" style="left:60px;top:600px"></div>
<img class="ch" src="ch/wow-none.svg" style="left:470px;top:580px;width:480px">
<div class="note" style="top:1000px">정답은 <b class="hl" style="font-weight:900">X</b>! 3년 안에 해지하면<br><b style="font-weight:900">덜 낸 세금을 추징</b>해요.</div>
{FT(4, True, '조특법 제91조의18⑦')}</div>''',
# 5 계산
f'''<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">3년 이익 600만 원 · 서민형 (가상 사례)</div><div class="h1" style="font-size:62px;margin-top:6px">세금 비교</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>일반 계좌 14%</small><b style="color:#ff5c8a">84만</b></div><div class="op">→</div><div class="bx"><small>ISA</small><b style="color:#2fa36b">18만</b></div></div>
<div class="total" style="top:610px"><small>400만 비과세 + 200만 × 9%</small><b>66만 원 절세</b><span>지방소득세 10% 별도</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e"><b style="color:#e0463c">참고</b><br>· 손실과 이익을 통산<br>· 종합과세 합산 안 함</div>
{FT(5, True, '조특법 제91조의18①②')}</div>''',
# 6 숫자 타일
f'''<div class="c bg-orange">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#fff3c4;font-size:34px">해지할 때 계산</div><div class="h1" style="margin-top:8px">비과세 한도</div></div>
<div class="rows" style="top:390px">
 <div class="row"><div class="ic" style="background:#2fa36b">400</div><div class="tx">서민형<br><span style="color:#1f8a57">총급여 5천만 이하 등</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">200</div><div class="tx">일반형<br><span style="color:#1b5fa8">그 밖의 가입자</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">9%</div><div class="tx">한도 초과분<br><span style="color:#c0392b">분리과세로 끝</span></div></div>
</div>
{FT(6, True, '조특법 제91조의18①②')}</div>''',
# 7 상담 안내
_S217['CARDS'][6].replace('공익 출연 전에', 'ISA 가입 전에').replace('<span class="hl">기한</span> 확인!', '<span class="hl">절세</span> 설계!').replace('2026.11.27 현행', '2026.12.04 현행'),
]
