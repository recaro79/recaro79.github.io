import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]

NUM = 282
SLUG = 'capital-gains-tax-calculation-steps'
CAT = '양도소득세'
DATE = '2026-12-11'
TITLE = '양도소득세는 이렇게 계산합니다, 한눈에 — 판 값에서 산 값·경비를 빼고, 3년 넘게 가졌으면 장기보유특별공제(최대 30%, 1세대1주택 80%), 기본공제 250만 원, 세율 6~45%, 지방소득세 10% 별도'
DESC = '양도소득세는 ① 양도가액 ② 취득가액·자본적지출·양도비용 등 필요경비 차감(양도차익) ③ 장기보유특별공제(토지·건물 3년 이상 6~30%, 1세대 1주택은 보유·거주 합산 최대 80%) ④ 양도소득 기본공제 연 250만 원 ⑤ 세율(기본세율 6~45%, 단기·비사업용 토지·미등기 등은 별도) ⑥ 지방소득세(양도소득세의 10%) 순서로 계산합니다. 2014년 5억 원에 산 상가를 2026년 9억 원에 파는 사례로 단계별로 계산했습니다. 소득세법 제92조·제95조·제97조·제103조·제104조·제105조 기준. 2026-12-11 현행 법령 기준.'
OGDESC = '소득세법 제92·95·97·103·104조'
TAGS = ['양도세계산', '장기보유특별공제', '필요경비', '양도소득세', '예정신고', '부산세무사']
ALTS = ['양도세 계산 한눈에 (표지)', '양도세 계산 한눈에 (상담 질문)', '양도세 계산 한눈에 (순서)', '양도세 계산 한눈에 (O·X 퀴즈)', '양도세 계산 한눈에 (계산)', '양도세 계산 한눈에 (장기보유특별공제)', '양도세 계산 한눈에 (상담 안내)']

BODY = '''<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
부동산을 팔기 전에 가장 궁금하신 것은 <b>"세금을 빼고 손에 얼마가 남느냐"</b>입니다. 양도소득세는 판 값에서 산 값을 빼는 것에서 시작해, 공제를 빼고 세율을 곱하는 순서로 계산합니다. 오늘은 그 순서를 실제 숫자로 한눈에 정리해 드리겠습니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li>양도소득세는 <b>양도가액 − 취득가액·필요경비 → 장기보유특별공제 → 기본공제 250만 원 → 세율</b> 순서로 계산합니다.</li><li>토지·건물을 <b>3년 이상</b> 가졌다면 장기보유특별공제를 해마다 2%씩(최대 <b>30%</b>) 받고, 1세대 1주택은 보유·거주를 합쳐 최대 <b>80%</b>입니다.</li><li>세율은 보통 <b>6~45%</b>이며, 양도소득세의 <b>10%를 지방소득세</b>로 따로 냅니다. 양도한 달 말일부터 2개월 안에 예정신고합니다.</li></ol>
<div class="small" style="margin-top:8px">(소득세법 제92조·제95조·제97조·제103조·제104조·제105조 / 2026-12-11 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"2014년에 5억 원에 산 상가를 9억 원에 팔려고 합니다. 세금을 내고 얼마가 남을까요?"</div>

<h2>사례로 먼저 보겠습니다</h2>
<p>한○○ 님(가칭)은 2014년에 <b>5억 원</b>에 산 상가를 2026년에 <b>9억 원</b>에 팔려고 합니다. 살 때 낸 취득세·중개수수료와 팔 때 중개수수료 등 필요경비가 <b>3천만 원</b>이고, 보유기간은 <b>12년</b>입니다. 같은 해 다른 부동산 양도는 없습니다.</p>
<p class="small">※ 이해를 돕기 위해 구성한 가상 사례입니다.</p>

<h2>1. 양도소득세 계산 순서와 사례</h2>
<div class="tbl"><table>
<tr><th>단계</th><th>내용</th><th>금액(원)</th></tr>
<tr><td>① 양도가액</td><td>실제 판 금액</td><td>900,000,000</td></tr>
<tr><td>② 필요경비</td><td>취득가액 5억 + 취득세·중개수수료 등 3천만(<a href="/column/39-capital-gains-necessary-expenses.html">칼럼 39</a>)</td><td>△530,000,000</td></tr>
<tr><td>③ 양도차익</td><td></td><td>370,000,000</td></tr>
<tr><td>④ 장기보유특별공제</td><td>12년 보유 → 24%</td><td>△88,800,000</td></tr>
<tr><td>⑤ 양도소득금액</td><td></td><td>281,200,000</td></tr>
<tr><td>⑥ 기본공제</td><td>연 250만 원</td><td>△2,500,000</td></tr>
<tr><td>⑦ 과세표준</td><td></td><td>278,700,000</td></tr>
<tr><td>⑧ 양도소득세</td><td>3,706만 원 + 1억 5천만 원 초과분 × 38%</td><td><b>85,966,000</b></td></tr>
<tr><td>⑨ 지방소득세</td><td>양도소득세의 10%</td><td>8,596,600</td></tr>
<tr><td colspan="2"><b>세금 합계</b></td><td><b>94,562,600</b></td></tr>
</table></div>
<p>세금을 내고 나면 판 금액 9억 원에서 필요경비를 제외한 이익 3억 7천만 원 중 약 2억 7,544만 원이 남습니다.</p>
<p class="small">※ python으로 계산·검산했습니다.</p>

<h2>2. 장기보유특별공제와 세율 한눈에</h2>
<div class="tbl"><table>
<tr><th>구분</th><th>내용</th><th>근거</th></tr>
<tr><td>일반 토지·건물</td><td>3년 6%부터 해마다 2%씩, 15년 이상 <b>30%</b></td><td>제95조② 표1</td></tr>
<tr><td>1세대 1주택(12억 원 초과분 등)</td><td>보유 연 4%(최대 40%) + 거주 연 4%(최대 40%) = <b>최대 80%</b>(<a href="/column/36-long-term-holding-deduction-80.html">칼럼 36</a>)</td><td>제95조② 표2</td></tr>
<tr><td>공제 제외</td><td>미등기 자산, 중과 대상 주택, 분양권·회원권·주식 등</td><td>제95조②</td></tr>
<tr><td>기본세율</td><td>6~45%(8단계)</td><td>제104조①1호, 제55조</td></tr>
<tr><td>높은 세율</td><td>2년 미만 보유(<a href="/column/79-short-term-transfer-tax-rate.html">칼럼 79</a>), 비사업용 토지 +10%p(<a href="/column/29-non-business-land.html">칼럼 29</a>), 미등기 70% 등</td><td>제104조</td></tr>
</table></div>

<h2>3. 이렇게 점검하세요</h2>
<ul class="check">
<li>☐ 취득 때 <b>계약서·취득세 영수증·중개수수료 영수증</b>을 찾아 두었다(없으면 환산취득가액, <a href="/column/66-converted-acquisition-price.html">칼럼 66</a>).</li>
<li>☐ 리모델링·확장 등 <b>자본적 지출</b> 증빙을 챙겼다.</li>
<li>☐ 같은 해 다른 양도가 있으면 <b>합산</b>되어 세율이 올라갈 수 있음을 확인했다(<a href="/column/50-capital-gains-preliminary-return.html">칼럼 50</a>).</li>
<li>☐ 1세대 1주택 <b>비과세</b> 대상인지 먼저 확인했다(<a href="/column/01-one-house-exemption.html">칼럼 01</a>).</li>
</ul>
<p>양도세는 잔금일 하나, 영수증 한 장으로도 달라집니다. 매도 계약 전에 편하게 상담해 주세요.</p>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>취득·양도 매매계약서</td><td>취득가액·양도가액·잔금일</td></tr>
<tr><td>취득세·중개수수료·법무사 영수증</td><td>필요경비</td></tr>
<tr><td>공사 계약서·세금계산서</td><td>자본적 지출</td></tr>
<tr><td>등기부등본·주민등록등본</td><td>보유·거주기간, 세대 판정</td></tr>
</table></div>
''' + _CTA

BASIS = '2026.12.11 현행 법령 기준'
def HD(): return '<div class="ver">2026 Ver.</div><div class="brand"><img src="mark.png">세무법인 인성</div>'
def FT(n, basis=True, law=''): return (f'<div class="basis">{law + " · " if law else ""}{BASIS}</div>' if basis else '') + f'<div class="pg">{n} / 7</div>'

_S217 = runpy.run_path(os.path.join(_D, 'spec217.py'))

CARDS = [
# 1 표지
f'''<div class="c bg-night">{HD()}
<div class="bokeh" style="left:90px;top:220px;width:120px;height:120px;background:#9fe0ff;opacity:.3"></div>
<div class="bokeh" style="left:860px;top:260px;width:90px;height:90px;background:#ffe3b0;opacity:.35"></div>
<div class="cv-glow"></div>
<img class="ch" src="ch/smile-calc.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">양도소득세 계산 한눈에</div><div class="t">팔고 나면<br>얼마 남을까?</div><div class="series">양도세 절세 series 27편</div></div>
{FT(1, False)}</div>''',
# 2 대화
f'''<div class="c dk bg-sky">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#1b5fa8">고객님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:820px"><div class="who">한○○ 님</div><div class="say">5억에 산 상가<br><span class="mk">9억</span>에 팔면<br>세금이 얼마예요?</div></div>
<div class="bub r" style="right:60px;top:690px;width:660px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">지방세 포함<br><span class="hl">약 9,456만 원</span></div></div>
<img class="ch" src="ch/smile-doc.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#1b5fa8">순서 보기 →</div>
{FT(2, False)}</div>''',
# 3 순서
f'''<div class="c bg-forest">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">이 순서로 계산해요</div><div class="h1" style="margin-top:8px">양도세 계산</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#e0463c">①</div><div class="tx">판 값 − 산 값·경비<br><span style="color:#c0392b">양도차익</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">− 장특공 − 250만<br><span style="color:#1b5fa8">과세표준</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">③</div><div class="tx">× 세율 + 지방세 10%<br><span style="color:#1f8a57">납부세액</span></div></div>
</div>
{FT(3, True, '소득세법 제92조②·제95조·제103조')}</div>''',
# 4 OX
f'''<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:62px;font-weight:900;line-height:1.3;letter-spacing:-2px">살 때 낸 취득세·<br>중개수수료도<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">경비로 빼 준다?</span></div>
<div class="ox o" style="left:60px;top:600px"></div>
<img class="ch" src="ch/wink-thumb.svg" style="left:470px;top:580px;width:480px">
<div class="note" style="top:1000px">정답은 <b class="hl" style="font-weight:900">O</b>! 영수증이 있으면<br><b style="font-weight:900">필요경비로 인정</b>돼요.</div>
{FT(4, True, '소득세법 제97조')}</div>''',
# 5 계산
f'''<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">상가 5억 → 9억 · 경비 3천만 · 12년 보유</div><div class="h1" style="font-size:62px;margin-top:6px">양도세 계산</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>양도차익</small><b style="color:#2fa36b">3.7억</b></div><div class="op">−</div><div class="bx"><small>장특공 24%</small><b style="color:#ff5c8a">8,880만</b></div></div>
<div class="total" style="top:610px"><small>과세표준 2억 7,870만 × 38% 구간</small><b>8,597만 원</b><span>지방소득세 포함 9,456만 원</span></div>
<img class="ch" src="ch/smile-piggy.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e"><b style="color:#e0463c">신고</b><br>· 양도 월말부터 2개월<br>· 지방소득세는 따로 신고</div>
{FT(5, True, '소득세법 제55조·제104조①1호')}</div>''',
# 6 장특공
f'''<div class="c bg-orange">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#fff3c4;font-size:34px">오래 가질수록</div><div class="h1" style="margin-top:8px">장기보유특별공제</div></div>
<div class="rows" style="top:390px">
 <div class="row"><div class="ic" style="background:#e0463c">①</div><div class="tx">일반 토지·건물<br><span style="color:#c0392b">3년 6% ~ 15년 30%</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">1세대 1주택<br><span style="color:#1b5fa8">보유+거주 최대 80%</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">③</div><div class="tx">미등기·중과 주택<br><span style="color:#1f8a57">공제 없음</span></div></div>
</div>
{FT(6, True, '소득세법 제95조②')}</div>''',
# 7 상담 안내
_S217['CARDS'][6].replace('공익 출연 전에', '매도 계약 전에').replace('<span class="hl">기한</span> 확인!', '<span class="hl">세금</span> 미리 계산!').replace('2026.11.27 현행', '2026.12.11 현행'),
]
