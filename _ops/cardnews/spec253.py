import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]

NUM = 253
SLUG = 'reverse-mortgage-interest-deduction'
CAT = '종합소득세'
DATE = '2026-12-04'
TITLE = '국민연금 받으면서 주택연금도 받으신다면 — 주택연금 이자 상당액을 연금소득에서 연 200만 원까지 공제, 가입 당시 기준시가 12억 원 이하(배우자 명의 포함), 5월 신고 때 증명서 제출'
DESC = '국민연금 등 연금소득이 있는 거주자가 가입 당시 기준시가 12억 원 이하 주택(배우자 명의 포함)을 담보로 한국주택금융공사 보증 등 주택담보노후연금(주택연금)을 받으면, 그해 발생한 이자 상당액을 연 200만 원 한도로 연금소득금액에서 공제합니다. 공제는 신청해야 적용되므로 종합소득세 확정신고서에 주택담보노후연금이자비용증명서를 첨부해야 합니다. 소득세법 제47조의2·제51조의4, 같은 법 시행령 제108조의3 기준. 2026-12-04 현행 법령 기준.'
OGDESC = '소득세법 제51조의4, 같은 법 시행령 제108조의3'
TAGS = ['주택연금', '주택담보노후연금', '연금소득', '이자비용공제', '은퇴', '부산세무사']
ALTS = ['주택연금 이자비용공제 (표지)', '주택연금 이자비용공제 (상담 질문)', '주택연금 이자비용공제 (요건)', '주택연금 이자비용공제 (O·X 퀴즈)', '주택연금 이자비용공제 (세금 계산)', '주택연금 이자비용공제 (신청 방법)', '주택연금 이자비용공제 (상담 안내)']

BODY = '''<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
은퇴 후 <b>국민연금</b>과 함께 집을 담보로 매달 생활비를 받는 <b>주택연금</b>을 이용하시는 부모님이 많아졌습니다. 주택연금은 대출의 성격이 있어 그 자체로 세금을 내지는 않지만, 그 대가로 쌓이는 <b>이자 상당액</b>을 다른 연금소득에서 빼 주는 공제가 있다는 사실은 잘 모르십니다. 오늘은 이 공제를 쉽게 정리해 드리겠습니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li><b>연금소득이 있는 분</b>이 주택연금을 받으면, 그해 주택연금에서 생긴 <b>이자 상당액</b>을 <b>연 200만 원</b>까지 연금소득금액에서 공제합니다(연금소득금액 한도).</li><li>주택연금 가입 당시 담보 주택(배우자 명의 포함)의 <b>기준시가가 12억 원 이하</b>여야 합니다.</li><li>신청해야 적용되므로 5월 <b>종합소득세 확정신고서</b>에 <b>주택담보노후연금이자비용증명서</b>를 첨부합니다.</li></ol>
<div class="small" style="margin-top:8px">(소득세법 제47조의2·제51조의4, 시행령 제108조의3 / 2026-12-04 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"어머니가 국민연금과 주택연금을 같이 받으시는데, 주택연금 이자도 세금에서 빠진다던데 정말인가요?"</div>

<h2>사례로 먼저 보겠습니다</h2>
<p>부산에 사시는 유○○ 님(가칭, 70세)은 국민연금을 연 <b>1,200만 원</b>(과세 대상으로 가정) 받으시고, 기준시가 4억 원 아파트로 주택연금에 가입해 매달 생활비를 받고 계십니다. 주택금융공사가 발급한 증명서에 올해 이자 상당액은 <b>300만 원</b>으로 나와 있습니다.</p>
<p class="small">※ 이해를 돕기 위해 구성한 가상 사례입니다.</p>

<h2>1. 공제 요건</h2>
<div class="tbl"><table>
<tr><th>요건</th><th>내용</th><th>근거</th></tr>
<tr><td>대상자</td><td><b>연금소득이 있는</b> 거주자</td><td>소득세법 제51조의4제1항</td></tr>
<tr><td>대상 연금</td><td>한국주택금융공사 주택담보노후연금보증을 받아 받는 연금 또는 금융기관의 주택담보노후연금</td><td>시행령 제108조의3제1항제1호</td></tr>
<tr><td>주택 가격</td><td>가입 당시 담보 주택(배우자 명의 포함) <b>기준시가 12억 원 이하</b></td><td>같은 항 제3호</td></tr>
<tr><td>공제액</td><td>그해 이자 상당액, <b>연 200만 원 한도</b>, 연금소득금액을 넘는 부분은 없는 것으로 봄</td><td>법 제51조의4제1항</td></tr>
<tr><td>신청</td><td>확정신고서에 <b>주택담보노후연금이자비용증명서</b> 첨부</td><td>시행령 제108조의3제2항·제3항</td></tr>
</table></div>

<h2>2. 유○○ 님 사례</h2>
<div class="tbl"><table>
<tr><th>구분</th><th>금액(원)</th></tr>
<tr><td>총연금액(국민연금, 과세 대상 가정)</td><td>12,000,000</td></tr>
<tr><td>연금소득공제(490만 + 500만 × 20%)</td><td>△5,900,000</td></tr>
<tr><td>연금소득금액</td><td>6,100,000</td></tr>
<tr><td>주택연금 이자비용공제(300만 원 중 한도 200만 원)</td><td>△2,000,000</td></tr>
<tr><td>공제 후 연금소득금액</td><td><b>4,100,000</b></td></tr>
</table></div>
<p>연금소득금액이 200만 원 줄어 과세표준도 그만큼 줄어듭니다. 세율 6% 구간이라면 소득세가 <b>12만 원</b>(지방소득세 포함 13만 2천 원) 줄어듭니다. 다만 인적공제 등으로 이미 낼 세금이 없다면 실제 절세 효과는 없을 수 있습니다.</p>
<p class="small">※ python으로 계산·검산했습니다. 국민연금 중 과세 대상 금액은 납입 시기 등에 따라 달라지며, 국민연금공단의 연말정산 자료로 확인해야 합니다.</p>

<h2>3. 이렇게 신청하세요</h2>
<ul class="check">
<li>✔ 국민연금 등 공적연금만 있으면 연말정산으로 끝나 확정신고 의무는 없지만(소득세법 제73조), 이 공제를 받으려면 <b>5월 확정신고</b>를 하면서 증명서를 첨부합니다.</li>
<li>✔ 증명서는 주택연금을 지급한 <b>한국주택금융공사 또는 금융기관</b>에서 발급받습니다.</li>
<li>✔ 지난 연도에 공제를 빠뜨렸다면 <b>5년 안에 경정청구</b>로 돌려받을 수 있습니다(<a href="/column/109-income-tax-refund-claim.html">칼럼 109</a>).</li>
</ul>

<h2>4. 이렇게 점검하세요</h2>
<ul class="check">
<li>☐ 부모님께 국민연금·공무원연금 등 <b>과세되는 연금소득</b>이 있는지 확인했다.</li>
<li>☐ 주택연금 가입 당시 기준시가가 <b>12억 원 이하</b>인지 확인했다.</li>
<li>☐ 주택금융공사에서 <b>이자비용증명서</b>를 발급받았다.</li>
<li>☐ 5월 종합소득세 신고 일정을 챙겼다.</li>
</ul>
<p>부모님 연금 신고, 자녀분께서 대신 챙겨 드리기 좋은 공제입니다. 편하게 상담해 주세요. 사적연금 과세는 <a href="/column/56-private-pension-tax.html">칼럼 56</a>에서 다뤘습니다.</p>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>연금소득 원천징수영수증(국민연금공단 등)</td><td>총연금액</td></tr>
<tr><td>주택담보노후연금이자비용증명서</td><td>이자 상당액</td></tr>
<tr><td>주택연금 보증서·약정서</td><td>가입일·담보 주택</td></tr>
<tr><td>가족관계증명서</td><td>배우자·부양가족 공제</td></tr>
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
<img class="ch" src="ch/wow-doc.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">국민연금 + 주택연금 받으신다면</div><div class="t">주택연금 이자<br>200만 원 공제</div><div class="series">종합소득세 절세 series 20편</div></div>
{FT(1, False)}</div>''',
# 2 대화
f'''<div class="c dk bg-sky">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#1b5fa8">자녀분의 질문</div>
<div class="bub" style="left:60px;top:240px;width:820px"><div class="who">유○○ 님 자녀</div><div class="say">주택연금 이자도<br><span class="mk">세금</span>에서<br>빠지나요?</div></div>
<div class="bub r" style="right:60px;top:690px;width:660px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">연금소득에서<br><span class="hl">200만 원</span>까지!</div></div>
<img class="ch" src="ch/smile-thumb.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#1b5fa8">요건 보기 →</div>
{FT(2, False)}</div>''',
# 3 목록
f'''<div class="c bg-forest">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">이자비용공제 요건</div><div class="h1" style="margin-top:8px">세 가지</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#3d8bff">①</div><div class="tx">연금소득이 있는 분<br><span style="color:#1b5fa8">국민연금 등</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">②</div><div class="tx">주택금융공사 등<br><span style="color:#1f8a57">주택담보노후연금</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">가입 당시<br><span style="color:#c0392b">기준시가 12억 이하</span></div></div>
</div>
{FT(3, True, '소득세법 제51조의4, 시행령 제108조의3')}</div>''',
# 4 OX
f'''<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:62px;font-weight:900;line-height:1.3;letter-spacing:-2px">주택연금 이자공제는<br>신청 안 해도<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">자동 적용된다?</span></div>
<div class="ox x" style="left:60px;top:600px"></div>
<img class="ch" src="ch/wow-none.svg" style="left:470px;top:580px;width:480px">
<div class="note" style="top:1000px">정답은 <b class="hl" style="font-weight:900">X</b>! 5월 신고 때<br><b style="font-weight:900">이자비용증명서</b>를 내야 해요.</div>
{FT(4, True, '소득세법 제51조의4②, 시행령 제108조의3③')}</div>''',
# 5 계산
f'''<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">국민연금 1,200만 · 이자 300만 (가상 사례)</div><div class="h1" style="font-size:62px;margin-top:6px">공제 계산</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>연금소득금액</small><b style="color:#16213e">610만</b></div><div class="op">−</div><div class="bx"><small>이자공제</small><b style="color:#2fa36b">200만</b></div></div>
<div class="total" style="top:610px"><small>공제 후 연금소득금액</small><b>410만 원</b><span>6% 구간이면 세금 12만 원↓</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e"><b style="color:#e0463c">참고</b><br>· 한도 연 200만 원<br>· 연금소득금액 넘으면 없음</div>
{FT(5, True, '소득세법 제47조의2·제51조의4')}</div>''',
# 6 확인
f'''<div class="c bg-orange">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#fff3c4;font-size:34px">이렇게 신청해요</div><div class="h1" style="margin-top:8px">신청 방법</div></div>
<div class="rows" style="top:390px">
 <div class="row"><div class="ic" style="background:#2fa36b">①</div><div class="tx">이자비용증명서<br><span style="color:#1f8a57">주택금융공사 발급</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">5월 확정신고<br><span style="color:#1b5fa8">증명서 첨부</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">놓쳤다면<br><span style="color:#c0392b">5년 안 경정청구</span></div></div>
</div>
{FT(6, True, '소득세법 시행령 제108조의3③')}</div>''',
# 7 상담 안내
_S217['CARDS'][6].replace('공익 출연 전에', '부모님 연금 신고 전에').replace('<span class="hl">기한</span> 확인!', '<span class="hl">공제</span> 확인!').replace('2026.11.27 현행', '2026.12.04 현행'),
]
