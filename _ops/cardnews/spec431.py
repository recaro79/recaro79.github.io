import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]
CTA = runpy.run_path(os.path.join(_D, 'cta.py'))['CTA']

NUM = 431
SLUG = 'presale-contract-in-adjusted-area-released-before-completion-no-residence'
CAT = '양도소득세'
DATE = '2027-01-01'
TITLE = '조정대상지역일 때 분양 계약, 잔금은 해제 뒤에 치르셨다면 — 취득 당시 조정대상지역이 아니므로 2년 거주 없이 1세대1주택 비과세가 됩니다(국세청 2026.11. 해석)'
DESC = '1세대1주택 비과세의 2년 거주요건은 주택 "취득 당시" 조정대상지역에 있는 주택에 적용됩니다(소득세법 시행령 제154조①). 국세청은 분양권을 취득할 당시에는 조정대상지역이었으나 해제된 후 잔금을 청산하고 주택을 취득한 경우, 취득 당시 조정대상지역에 있지 않은 주택이므로 거주기간의 제한을 받지 않는다고 회신했습니다(사전-2026-법규재산-0898, 2026.11.24.; 사전-2026-법규재산-0047). 부산은 2022.9.26. 모든 구·군이 해제되었습니다. 2027-01-01 현행 법령 기준.'
OGDESC = '소득세법 제89조①3호, 시행령 제154조①·제162조, 국세청 사전-2026-법규재산-0898'
TAGS = ['양도소득세', '1세대1주택', '조정대상지역', '분양권', '거주요건', '부산아파트', '부산세무사']
ALTS = ['분양권 조정대상지역 해제 거주요건 (표지)', '분양권 조정대상지역 해제 거주요건 (상담 질문)', '거주요건 판단 기준 (목록)', '분양권 거주요건 O·X 퀴즈', '비과세 여부 세금 차이 (계산 예시)', '부산 조정대상지역 기간 (숫자 타일)', '분양권 조정대상지역 해제 거주요건 (상담 안내)']

BODY = """<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
부산은 2020년 말 많은 구가 조정대상지역으로 지정되었다가 <b>2022년 9월 26일</b> 모든 구·군이 해제되었습니다. 그 사이에 아파트 <b>분양 계약</b>을 하시고 해제 뒤에 <b>잔금</b>을 치르신 분들이 "계약할 때 조정대상지역이었으니 2년을 살아야 하느냐"고 많이 물으십니다. 국세청은 2026년 11월에도 <b>잔금(취득) 당시 조정대상지역이 아니면 거주요건이 없다</b>고 다시 확인했습니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li>1세대1주택 비과세의 <b>2년 거주요건</b>은 주택 <b>"취득 당시"</b> 조정대상지역에 있던 주택에만 적용됩니다(소득세법 시행령 제154조①).</li><li>분양권 <b>계약 때는 조정대상지역</b>이었더라도, <b>해제된 뒤 잔금을 치르고 주택을 취득</b>했다면 거주기간의 제한을 받지 않는다고 국세청은 회신했습니다(사전-2026-법규재산-0898).</li><li>반대로 <b>해제 전에 잔금</b>까지 마쳤다면 지금 해제되었어도 <b>2년 거주</b>가 필요합니다. 보유 2년·양도가액 12억 원 기준은 그대로입니다.</li></ol>
<div class="small" style="margin-top:8px">(소득세법 제89조①3호, 시행령 제154조①·제162조① / 2027-01-01 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"2021년 봄에 해운대구 새 아파트 분양 계약을 했고, 2023년에 잔금을 치르고 입주 대신 전세를 줬습니다. 한 번도 살지 않았는데 지금 팔면 비과세가 되나요?"</div>

<h2>1. 국세청은 이렇게 답했습니다</h2>
<div class="tbl"><table>
<tr><th>해석</th><th>사실관계와 회신</th></tr>
<tr><td>사전-2026-법규재산-0898<br>(법규과-3238, 2026.11.24.)</td><td>2020.4. 조정대상지역에서 분양권 계약 → 2022.11.14. 조정대상지역 해제 → 2023.1. 잔금 청산해 주택 취득 → 양도. 기존 해석(사전-2026-법규재산-0047)을 참고하라고 회신</td></tr>
<tr><td>사전-2026-법규재산-0047<br>(법규과-876, 2026.4.)</td><td>1세대가 취득 당시 조정대상지역에 있지 않은 주택을 취득한 경우, 그 주택은 시행령 제154조① 적용 시 <b>거주기간의 제한을 받지 않음</b></td></tr>
</table></div>
<p class="small">※ 분양 아파트의 취득시기는 잔금 청산일이고, 잔금을 먼저 치렀으면 완공일입니다(시행령 제162조①, <a href="/column/296-presale-apartment-holding-period.html">칼럼 296</a>). 해석은 각 질의의 사실관계를 전제로 합니다.</p>

<h2>2. 이렇게 판단하세요</h2>
<div class="tbl"><table>
<tr><th>분양 계약 시점</th><th>잔금(취득) 시점</th><th>2년 거주요건</th></tr>
<tr><td>조정대상지역</td><td><b>해제 후</b></td><td><b>없음</b>(보유 2년만)</td></tr>
<tr><td>조정대상지역</td><td>해제 전(지정 중)</td><td><b>있음</b>(지금 해제되었어도)</td></tr>
<tr><td>조정대상지역 공고일 이전에 계약·계약금 지급(계약금 지급일 현재 무주택 세대)</td><td>지정 중</td><td>예외적으로 없음(시행령 제154조①5호)</td></tr>
</table></div>
<p class="small">※ 부산의 지정 기간: 해운대·수영·동래·연제·남구 2020.11.20.~, 부산진·서·동·영도·북·강서·사상·사하·금정구 2020.12.18.~, 2022.9.26. 모든 구·군 해제(자세한 내용은 <a href="/column/186-busan-adjusted-area-residence-requirement.html">칼럼 186</a>).</p>

<h2>3. 비과세 여부에 따른 세금 차이 (가상 사례)</h2>
<p>사연처럼 잔금 때 <b>6억 원</b>에 취득한 아파트를 3년 보유하고 <b>9억 원</b>에 판 경우입니다(필요경비 없음, 거주 안 함).</p>
<div class="tbl"><table>
<tr><th>구분</th><th>취득 당시 해제(거주요건 없음)</th><th>만약 거주요건이 있었다면</th></tr>
<tr><td>양도차익</td><td>3억 원</td><td>3억 원</td></tr>
<tr><td>장기보유 특별공제</td><td>-</td><td>6%(3년, 표1) 1,800만 원</td></tr>
<tr><td>과세표준</td><td>-</td><td>2억 7,950만 원</td></tr>
<tr><td>양도소득세</td><td><b>0원</b>(1세대1주택 비과세)</td><td><b>8,627만 원</b>(지방소득세 별도)</td></tr>
</table></div>
<p class="small">※ python으로 계산·검산한 가상 사례입니다. 1세대1주택, 양도가액 12억 원 이하 가정. 기본세율(소득세법 제55조①) 1억 5천만 원 초과 구간 3,706만 원 + 초과분 38%, 기본공제 250만 원 반영.</p>

<h2>4. 이런 점을 꼭 확인하세요</h2>
<ul>
<li><b>잔금 청산일(입금 내역)</b>과 <b>사용승인일</b>을 확인하세요. 둘 중 늦은 날이 취득일이 되는 경우가 많습니다.</li>
<li>보유기간 <b>2년</b>은 잔금(취득)일부터 셉니다. 분양 계약일이 아닙니다.</li>
<li>다른 주택·분양권·입주권이 있다면 일시적 2주택 등 별도 요건을 확인해야 합니다(<a href="/column/04-temporary-two-house.html">칼럼 04</a>).</li>
<li>양도가액이 <b>12억 원</b>을 넘으면 넘는 부분은 과세됩니다.</li>
</ul>

<h2>5. 챙겨 두실 것</h2>
<ul class="check">
<li>☐ <b>분양계약서</b>(계약일)와 <b>잔금 영수증·입금 내역</b></li>
<li>☐ 아파트 <b>사용승인일</b>(건축물대장), 등기부등본</li>
<li>☐ 세대원 전체의 주택·분양권 보유 현황</li>
<li>☐ 양도 예정가액(12억 원 기준 확인)</li>
</ul>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>분양계약서·잔금 영수증</td><td>취득시기와 그때의 조정대상지역 여부</td></tr>
<tr><td>건축물대장</td><td>사용승인일</td></tr>
<tr><td>세대 주택 현황</td><td>1세대1주택 여부</td></tr>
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
<img class="ch" src="ch/wink-doc.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">계약은 조정지역, 잔금은 해제 후</div><div class="t">2년 안 살아도<br>비과세 됩니다</div><div class="series">양도세 절세 series 56편</div></div>
{FT(1, False)}</div>""",
f"""<div class="c dk bg-cream">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#a0522d">고객님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:840px"><div class="who">윤○○ 고객님</div><div class="say">2021년 해운대 분양 계약,<br>2023년 잔금 후 전세 줬어요.<br><span class="mk">안 살아도 비과세?</span></div></div>
<div class="bub r" style="right:60px;top:690px;width:680px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">잔금 때 해제였으니<br><span class="hl">거주요건 없어요</span></div></div>
<img class="ch" src="ch/smile-thumb.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#a0522d">판단 기준 →</div>
{FT(2, False)}</div>""",
f"""<div class="c bg-navy">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">거주요건 판단은</div><div class="h1" style="margin-top:8px">잔금일 기준</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#2fa36b">①</div><div class="tx">잔금 때 해제<br><span style="color:#1f8a57">거주요건 없음</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">②</div><div class="tx">잔금 때 지정 중<br><span style="color:#c0392b">2년 거주 필요</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">③</div><div class="tx">보유 2년은<br><span style="color:#1b5fa8">잔금일부터 계산</span></div></div>
</div>
{FT(3, True, '소득세법 시행령 제154조①·제162조①')}</div>""",
f"""<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:60px;font-weight:900;line-height:1.3;letter-spacing:-2px">분양 계약 때<br>조정대상지역이면<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">무조건 2년 거주?</span></div>
<div class="ox x" style="left:60px;top:640px"></div>
<img class="ch" src="ch/wow-none.svg" style="left:470px;top:620px;width:460px">
<div class="note" style="top:1020px">정답은 <b class="hl" style="font-weight:900">X</b>! 잔금 전에 해제됐다면<br><b style="font-weight:900">거주기간 제한이 없어요</b></div>
{FT(4, True, '국세청 사전-2026-법규재산-0898')}</div>""",
f"""<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">6억에 취득, 3년 뒤 9억에 판다면 (가상)</div><div class="h1" style="font-size:62px;margin-top:6px">세금 차이</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>비과세</small><b style="font-size:54px">0원</b></div><div class="op">vs</div><div class="bx"><small>과세라면</small><b style="font-size:54px">8,627만</b></div></div>
<div class="total" style="top:610px"><small>비과세로 아끼는 세금</small><b>약 8,627만 원</b><span>장특공 6%·기본공제 반영, 지방세 별도</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e">양도가액 12억 이하<br><b style="color:#e0463c">1세대1주택 기준</b></div>
{FT(5, True, '소득세법 제55조·제95조')}</div>""",
f"""<div class="c bg-sunset">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:34px">부산 조정대상지역</div><div class="h1" style="margin-top:8px">날짜로 확인</div></div>
<div class="tiles" style="top:390px">
 <div class="tile t-blue"><div class="who">해운대·수영·동래·연제·남구</div><div class="amt" style="font-size:46px">2020.11.20.~</div></div>
 <div class="tile t-blue"><div class="who">부산진·서·동 등 9개 구</div><div class="amt" style="font-size:46px">2020.12.18.~</div></div>
 <div class="tile t-green"><div class="who">모든 구·군 해제</div><div class="amt" style="font-size:46px">2022.9.26.</div></div>
 <div class="tile t-red"><div class="who">기준이 되는 날</div><div class="amt" style="font-size:46px">잔금일</div></div>
</div>
<div class="abs" style="left:60px;right:60px;top:1060px;font-size:32px;font-weight:800;color:#fff">분양계약서·잔금 영수증을 꼭 보관하세요</div>
{FT(6, True, '국토교통부 조정대상지역 공고')}</div>""",
CTA('분양받은 아파트를 파신다면,', '<span class="hl">잔금일</span>부터 확인!', '2027.01.01').replace('2026 Ver.', '2027 Ver.'),
]
