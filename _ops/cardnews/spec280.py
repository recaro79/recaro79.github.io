import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]

NUM = 280
SLUG = 'inheritance-tax-calculation-7-steps'
CAT = '상속세'
DATE = '2026-12-11'
TITLE = '상속세는 이렇게 계산합니다, 7단계 한눈에 — 재산 25억 원·배우자와 자녀 둘이면 채무·장례비를 빼고, 배우자 8억·일괄 5억·금융 4천만 원 공제 후 세율 40% 구간, 신고하면 3% 공제'
DESC = '상속세는 ① 총상속재산(본래·간주·추정·사전증여 합산) ② 채무·공과금·장례비를 뺀 과세가액 ③ 배우자상속공제(실제 상속액, 법정상속분·30억 원 한도, 최소 5억 원)·일괄공제 5억 원·금융재산공제(순금융재산 20%, 최대 2억 원) 등 상속공제 ④ 과세표준 ⑤ 세율 10~50% ⑥ 신고세액공제 3% ⑦ 납부(분납·연부연납) 순서로 계산합니다. 상속재산 25억 원, 배우자와 자녀 두 명인 사례를 단계별로 계산했습니다. 상속세 및 증여세법 제13조·제14조·제19조·제21조·제22조·제26조·제69조 기준. 2026-12-11 현행 법령 기준.'
OGDESC = '상속세 및 증여세법 제13·14·19·21·22·26·69조'
TAGS = ['상속세계산', '상속공제', '배우자상속공제', '일괄공제', '신고세액공제', '부산세무사']
ALTS = ['상속세 계산 7단계 (표지)', '상속세 계산 7단계 (상담 질문)', '상속세 계산 7단계 (순서)', '상속세 계산 7단계 (O·X 퀴즈)', '상속세 계산 7단계 (계산)', '상속세 계산 7단계 (공제)', '상속세 계산 7단계 (상담 안내)']

BODY = '''<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
부모님이 돌아가신 뒤 가장 먼저 듣는 질문은 <b>"그래서 상속세가 얼마나 나오나요?"</b>입니다. 상속세는 재산에서 빚을 빼고, 여러 공제를 빼고, 세율을 곱하는 순서로 계산합니다. 오늘은 그 과정을 <b>7단계</b>로 나눠 실제 숫자로 보여 드리겠습니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li>상속세는 <b>총상속재산 → 과세가액 → 상속공제 → 과세표준 → 세율 → 세액공제 → 납부</b> 순서로 계산합니다.</li><li>배우자가 있으면 <b>배우자상속공제(최소 5억 원, 실제 상속액·법정상속분·30억 원 한도)</b>와 <b>일괄공제 5억 원</b>을 함께 받아, 최소 10억 원이 공제됩니다.</li><li>신고기한(사망한 달 말일부터 6개월) 안에 신고하면 산출세액의 <b>3%를 공제</b>받습니다.</li></ol>
<div class="small" style="margin-top:8px">(상속세 및 증여세법 제13조·제14조·제19조·제21조·제22조·제26조·제69조 / 2026-12-11 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"아버지가 아파트·상가·예금으로 25억 원을 남기셨습니다. 어머니와 자녀 둘인데 상속세가 얼마인가요?"</div>

<h2>사례로 먼저 보겠습니다</h2>
<p>박○○ 님(가칭)의 아버지가 아파트 18억 원, 상가 5억 원, 예금 2억 원 등 <b>25억 원</b>을 남기셨습니다. 상가 임대보증금 채무 1억 원, 장례비 1,000만 원이 있고, 상속인은 어머니와 자녀 두 명입니다. 어머니가 <b>8억 원</b>을 실제로 상속받기로 협의했고, 사전증여는 없습니다.</p>
<p class="small">※ 이해를 돕기 위해 구성한 가상 사례입니다.</p>

<h2>1. 7단계 계산</h2>
<div class="tbl"><table>
<tr><th>단계</th><th>내용</th><th>금액(원)</th></tr>
<tr><td>① 총상속재산</td><td>본래 상속재산(+간주·추정 상속재산, 10년 내 사전증여)</td><td>2,500,000,000</td></tr>
<tr><td>② 과세가액</td><td>채무 1억 원·장례비 1천만 원 차감(<a href="/column/48-funeral-debt-deduction.html">칼럼 48</a>)</td><td>2,390,000,000</td></tr>
<tr><td>③ 상속공제</td><td>배우자 8억 + 일괄 5억 + 금융재산 4천만</td><td>△1,340,000,000</td></tr>
<tr><td>④ 과세표준</td><td></td><td>1,050,000,000</td></tr>
<tr><td>⑤ 산출세액</td><td>2억 4천만 원 + 10억 원 초과분 × 40%</td><td>260,000,000</td></tr>
<tr><td>⑥ 신고세액공제</td><td>3%</td><td>△7,800,000</td></tr>
<tr><td>⑦ <b>납부할 세액</b></td><td>분납·연부연납 가능(<a href="/column/24-inheritance-tax-installment.html">칼럼 24</a>)</td><td><b>252,200,000</b></td></tr>
</table></div>
<p class="small">※ python으로 계산·검산했습니다. 감정평가수수료 공제, 동거주택 상속공제 등 다른 공제 가능성은 반영하지 않았습니다.</p>

<h2>2. 상속공제 자세히</h2>
<div class="tbl"><table>
<tr><th>공제</th><th>계산</th><th>사례</th><th>근거</th></tr>
<tr><td>배우자상속공제</td><td>실제 상속액. 다만 (상속재산가액 × 법정상속분 − 배우자 사전증여 과세표준)과 30억 원 중 작은 금액 한도. 실제 상속액이 없거나 5억 원 미만이면 5억 원</td><td>한도 약 10.24억 원(23.9억 원 × 1.5/3.5) 안의 실제 상속 <b>8억 원</b></td><td>제19조</td></tr>
<tr><td>일괄공제</td><td>기초공제 2억 원 + 인적공제와 5억 원 중 큰 금액</td><td><b>5억 원</b></td><td>제21조</td></tr>
<tr><td>금융재산공제</td><td>순금융재산 2천만 원 초과 시 20%(최소 2천만 원, 최대 2억 원)</td><td>2억 원 × 20% = <b>4천만 원</b></td><td>제22조</td></tr>
</table></div>
<p>배우자상속공제는 상속세 신고기한 다음 날부터 <b>9개월 안</b>에 배우자 몫을 실제로 분할(등기 등)하고 신고해야 실제 상속액으로 인정됩니다(제19조②, <a href="/column/151-inheritance-tax-deadlines-timeline.html">칼럼 151</a>). 배우자가 더 많이 상속받으면 상속세는 줄지만, 나중에 배우자가 돌아가실 때의 상속세도 함께 고려해야 합니다.</p>

<h2>3. 이렇게 점검하세요</h2>
<ul class="check">
<li>☐ 사망 전 10년(상속인 외 5년) 안 <b>사전증여</b>와 사망 전 인출·처분 재산(<a href="/column/189-pre-death-withdrawal-presumed-inheritance.html">칼럼 189</a>)을 확인했다.</li>
<li>☐ 보험금·퇴직금 등 <b>간주상속재산</b>을 빠뜨리지 않았다(<a href="/column/44-deemed-inheritance-insurance-retirement.html">칼럼 44</a>).</li>
<li>☐ 함께 살던 집이 있다면 <b>동거주택 상속공제</b>(최대 6억 원)를 검토했다(<a href="/column/14-cohabitation-house-deduction.html">칼럼 14</a>).</li>
<li>☐ 배우자 몫 <b>분할·등기 기한</b>을 일정표에 넣었다.</li>
</ul>
<p>상속세는 공제를 얼마나 챙기느냐에 따라 수천만 원이 달라집니다. 신고 전에 편하게 상담해 주세요.</p>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>사망진단서·가족관계증명서</td><td>상속개시일·상속인</td></tr>
<tr><td>안심상속 조회 결과(부동산·금융·채무)</td><td>총상속재산·채무</td></tr>
<tr><td>장례비 영수증·임대차계약서</td><td>공제할 비용·채무</td></tr>
<tr><td>최근 10년 증여 내역</td><td>사전증여 합산</td></tr>
</table></div>
''' + _CTA

BASIS = '2026.12.11 현행 법령 기준'
def HD(): return '<div class="ver">2026 Ver.</div><div class="brand"><img src="mark.png">세무법인 인성</div>'
def FT(n, basis=True, law=''): return (f'<div class="basis">{law + " · " if law else ""}{BASIS}</div>' if basis else '') + f'<div class="pg">{n} / 7</div>'

_S217 = runpy.run_path(os.path.join(_D, 'spec217.py'))

CARDS = [
# 1 표지
f'''<div class="c bg-navy">{HD()}
<div class="bokeh" style="left:90px;top:220px;width:120px;height:120px;background:#ffe3b0;opacity:.3"></div>
<div class="bokeh" style="left:860px;top:260px;width:90px;height:90px;background:#9fe0ff;opacity:.35"></div>
<div class="cv-glow"></div>
<img class="ch" src="ch/smile-calc.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">상속세 계산 한눈에</div><div class="t">7단계면<br>이해돼요</div><div class="series">상속세 절세 series 12편</div></div>
{FT(1, False)}</div>''',
# 2 대화
f'''<div class="c dk bg-sky">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#1b5fa8">자녀분의 질문</div>
<div class="bub" style="left:60px;top:240px;width:820px"><div class="who">박○○ 님</div><div class="say">아버지 재산 <span class="mk">25억 원</span>,<br>상속세가<br>얼마인가요?</div></div>
<div class="bub r" style="right:60px;top:690px;width:660px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">공제 13.4억 빼면<br><span class="hl">약 2.5억 원</span>이에요</div></div>
<img class="ch" src="ch/smile-doc.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#1b5fa8">순서 보기 →</div>
{FT(2, False)}</div>''',
# 3 순서
f'''<div class="c bg-forest">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">이 순서로 계산해요</div><div class="h1" style="margin-top:8px">상속세 7단계</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#e0463c">①</div><div class="tx">재산 − 채무·장례비<br><span style="color:#c0392b">과세가액</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">− 배우자·일괄·금융<br><span style="color:#1b5fa8">과세표준</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">③</div><div class="tx">× 세율 − 신고공제 3%<br><span style="color:#1f8a57">납부세액</span></div></div>
</div>
{FT(3, True, '상증법 제13조·제14조·제26조·제69조')}</div>''',
# 4 OX
f'''<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:62px;font-weight:900;line-height:1.3;letter-spacing:-2px">배우자가 한 푼도<br>안 받으면 배우자공제는<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">0원이다?</span></div>
<div class="ox x" style="left:60px;top:600px"></div>
<img class="ch" src="ch/wow-none.svg" style="left:470px;top:580px;width:480px">
<div class="note" style="top:1000px">정답은 <b class="hl" style="font-weight:900">X</b>! 받은 게 없거나 5억 미만이어도<br><b style="font-weight:900">최소 5억 원</b>을 공제해요.</div>
{FT(4, True, '상증법 제19조④')}</div>''',
# 5 계산
f'''<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">재산 25억 · 배우자+자녀 2 (가상 사례)</div><div class="h1" style="font-size:62px;margin-top:6px">상속세 계산</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>과세가액</small><b style="color:#2fa36b">23.9억</b></div><div class="op">−</div><div class="bx"><small>상속공제</small><b style="color:#ff5c8a">13.4억</b></div></div>
<div class="total" style="top:610px"><small>과세표준 10.5억 → 산출세액 2.6억 − 3%</small><b>약 2억 5,220만 원</b><span>분납·연부연납 가능</span></div>
<img class="ch" src="ch/smile-piggy.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e"><b style="color:#e0463c">차감</b><br>· 채무 1억, 장례비 1천만<br>· 사전증여 없음</div>
{FT(5, True, '상증법 제26조·제69조')}</div>''',
# 6 공제
f'''<div class="c bg-lilac dk">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#5b3fa8;font-size:34px">사례의 상속공제</div><div class="h1" style="margin-top:8px">13억 4천만 원</div></div>
<div class="tiles" style="top:400px">
 <div class="tile wide t-red"><div class="who" style="font-size:36px">배우자 실제 상속(한도 내)</div><div class="amt">8억<small>원</small></div></div>
 <div class="tile t-blue"><div class="who">일괄공제</div><div class="amt">5억<small>원</small></div></div>
 <div class="tile t-green"><div class="who">금융재산 20%</div><div class="amt">4천만</div></div>
</div>
<div class="abs small" style="left:60px;right:60px;top:930px;font-size:30px;font-weight:600;color:#16213e">· 배우자 몫은 신고기한 다음 날부터 9개월 안 분할·등기<br>· 배우자공제 최소 5억, 최대 30억</div>
{FT(6, True, '상증법 제19조·제21조·제22조')}</div>''',
# 7 상담 안내
_S217['CARDS'][6].replace('공익 출연 전에', '상속세 신고 전에').replace('<span class="hl">기한</span> 확인!', '<span class="hl">공제</span> 확인!').replace('2026.11.27 현행', '2026.12.11 현행'),
]
