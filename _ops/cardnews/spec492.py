import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]
CTA = runpy.run_path(os.path.join(_D, 'cta.py'))['CTA']

NUM = 492
SERIES = '37'
SLUG = 'bad-debt-disallowed-then-bankruptcy-later-year-tax-adjustment'
CAT = '법인세'
DATE = '2027-01-01'
TITLE = '예전에 대손 처리했다가 세무상 인정받지 못한 외상값 — 거래처가 나중에 파산했다면, 그해를 놓쳤어도 이후 법인세 신고 때 비용으로 넣을 수 있습니다'
DESC = '결산서에 대손금으로 계상했지만 법인세법상 대손 요건을 갖추지 못해 손금불산입(유보)한 채권은, 그 뒤 채무자의 파산 등 시행령 제19조의2제1항제8호 사유가 생기면 그 사유가 발생한 사업연도 이후의 법인세 확정신고 때 세무조정으로 손금에 산입할 수 있다는 것이 국세청 해석입니다(사전-2024-법규법인-1038, 2025.3.5., 사전-2021-법령해석법인-0218). 2027-01-01 현행 법령 기준.'
OGDESC = '법인세법 제19조의2, 시행령 제19조의2①8호·③, 국세청 사전-2024-법규법인-1038, 사전-2021-법령해석법인-0218'
TAGS = ['법인세', '대손금', '외상매출금', '세무조정', '파산', '부산세무사']
ALTS = ['유보 대손금 손금산입 (표지)', '놓친 대손 문의 (상담 질문)', '사유 발생 연도 놓치면 끝 O·X 퀴즈', '처리 흐름 (목록)', '핵심 포인트 (숫자 타일)', '절세 효과 예시 (계산 예시)', '법인세 상담 (상담 안내)']

BODY = """<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
거래처가 어려워져 받지 못한 공사대금·외상값을 <b>결산 때 대손으로 처리</b>했지만, 당시에는 법인세법상 대손 요건이 안 되어 <b>손금불산입(유보)</b>으로 조정해 둔 회사가 많습니다. 그 뒤 거래처가 <b>파산</b>했는데 그해 신고 때 깜빡하고 비용 처리를 안 했다면, 이제는 못 넣는 걸까요? 국세청은 <b>이후 연도 신고 때 넣을 수 있다</b>고 봅니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li>채무자의 <b>파산·강제집행·사업 폐지·사망·행방불명</b> 등으로 회수할 수 없는 채권은 사유가 생겨 <b>손비로 계상한 날</b>이 속하는 사업연도의 손금입니다(결산조정, 시행령 제19조의2①8호·③2호).</li><li>이미 결산서에 대손으로 계상했지만 요건 미비로 <b>유보</b>해 둔 채권이라면, 사유가 생긴 사업연도 <b>이후의 확정신고</b> 때 <b>세무조정으로 손금산입</b>할 수 있습니다.</li><li>그해를 놓쳤어도 <b>다음 해 이후 신고</b>에서 유보 잔액을 정리할 수 있다는 것이 2025년 국세청 회신입니다.</li></ol>
<div class="small" style="margin-top:8px">(법인세법 제19조의2, 시행령 제19조의2 / 2027-01-01 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"2018년에 시행사 부도로 못 받은 공사대금을 대손 처리했는데 세무상 인정이 안 돼 유보로 남겨 두었습니다. 시행사가 2022년에 파산했는데 그때 처리를 못 했어요. 지금이라도 비용으로 넣을 수 있나요?"</div>

<h2>1. 법은 이렇게 정하고 있습니다</h2>
<div class="tbl"><table>
<tr><th>조문</th><th>내용</th></tr>
<tr><td>법인세법 제19조의2①</td><td>채무자의 파산 등 대통령령으로 정하는 사유로 회수할 수 없는 채권(대손금)은 대통령령으로 정하는 사업연도의 손금에 산입</td></tr>
<tr><td>시행령 제19조의2①8호</td><td>채무자의 <b>파산, 강제집행, 형의 집행, 사업의 폐지, 사망, 실종 또는 행방불명</b>으로 회수할 수 없는 채권</td></tr>
<tr><td>시행령 제19조의2③</td><td>소멸시효 완성·회생계획인가·면책결정 등(1~5호·5호의2·6호)은 <b>사유 발생일</b>, 그 밖의 사유(8호 등)는 <b>사유가 발생하여 손비로 계상한 날</b>이 속하는 사업연도</td></tr>
</table></div>

<h2>2. 국세청은 이렇게 봅니다</h2>
<div class="tbl"><table>
<tr><th>해석</th><th>내용</th></tr>
<tr><td>사전-2021-법령해석법인-0218<br>(2021.5.25.)</td><td>결산서상 대손금으로 계상했으나 대손요건 미비로 손금불산입한 채권에 대해, 그 이후 시행령 제19조의2①8호 사유가 발생하면 <b>사유가 발생한 사업연도 이후에 확정신고 시 세무조정으로 손금에 산입</b>할 수 있음</td></tr>
<tr><td>사전-2024-법규법인-1038<br>(2025.3.5.)</td><td>2018 사업연도 결산 때 대손처리·유보 → 2022.1.24. 시행사 파산선고 등기 → 2022~2023 사업연도에 세무조정 안 함 → <b>2024 사업연도 신고 때 세무조정으로 손금산입 가능</b></td></tr>
</table></div>

<h2>3. 절세 효과는 (예시)</h2>
<div class="tbl"><table>
<tr><th>구분</th><th>금액</th></tr>
<tr><td>유보로 남아 있는 대손금</td><td>1억 원</td></tr>
<tr><td>손금산입하는 사업연도의 적용 세율</td><td>20%(과세표준 2억 원 초과~200억 원 이하 구간, 2026.1.1. 이후 개시 사업연도)</td></tr>
<tr><td><b>줄어드는 법인세</b></td><td><b>2,000만 원</b>(지방소득세 별도)</td></tr>
</table></div>
<p class="small">※ 해당 사업연도 과세표준이 그 구간에 있을 때의 단순 예시입니다. 결손이 나면 이월결손금으로 넘어갑니다.</p>

<h2>4. 이런 점을 꼭 확인하세요</h2>
<ul>
<li>이 해석은 <b>이미 결산서에 대손으로 계상</b>하고 유보로 관리해 온 채권에 관한 것입니다. 장부에 계상도 안 한 채권은 따로 검토해야 합니다.</li>
<li>채무자의 <b>파산선고 결정문·등기</b> 등 사유를 증명할 서류를 챙겨 두세요.</li>
<li>신고할 때 <b>대손충당금및대손금조정명세서</b>를 함께 제출합니다(시행령 제19조의2⑧).</li>
<li>대손 요건 전반은 <a href="/column/86-bad-debt-deduction.html">칼럼 86</a>을 참고하세요. 부가가치세 대손세액공제는 <a href="/column/287-vat-bad-debt-tax-credit.html">칼럼 287</a>에 있습니다.</li>
</ul>

<h2>5. 챙겨 두실 것</h2>
<ul class="check">
<li>☐ 자본금과 적립금 조정명세서(을) — 유보 잔액</li>
<li>☐ 채권 발생 증빙(계약서·세금계산서)</li>
<li>☐ 파산선고 결정문·법인등기부</li>
<li>☐ 회수 노력 기록(내용증명 등)</li>
</ul>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>유보 명세</td><td>대손 유보 잔액</td></tr>
<tr><td>파산 서류</td><td>사유 발생일</td></tr>
<tr><td>최근 세무조정계산서</td><td>손금산입 연도</td></tr>
</table></div>
""" + _CTA

BASIS = '2027.01.01 현행 법령 기준'
def HD(): return '<div class="ver">2027 Ver.</div><div class="brand"><img src="mark.png">세무법인 인성</div>'
def FT(n, basis=True, law=''): return (f'<div class="basis">{law + " · " if law else ""}{BASIS}</div>' if basis else '') + f'<div class="pg">{n} / 7</div>'

CARDS = [
f"""<div class="c bg-night">{HD()}
<div class="bokeh" style="left:90px;top:220px;width:120px;height:120px;background:#d9f2c4;opacity:.3"></div>
<div class="bokeh" style="left:860px;top:260px;width:90px;height:90px;background:#ffe3b0;opacity:.25"></div>
<div class="cv-glow"></div>
<img class="ch" src="ch/wow-magnify.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">유보로 남은 대손금</div><div class="t">파산 뒤 놓쳤어도<br>비용 처리 가능</div><div class="series">법인세 절세 series {SERIES}편</div></div>
{FT(1, False)}</div>""",
f"""<div class="c dk bg-mint">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#11684a">대표님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:840px"><div class="who">조○○ 대표님</div><div class="say">거래처 파산한 해에<br>비용 처리를 놓쳤어요.<br><span class="mk">이제 못 넣나요?</span></div></div>
<div class="bub r" style="right:60px;top:690px;width:680px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">이후 신고 때<br><span class="hl">넣을 수 있어요</span></div></div>
<img class="ch" src="ch/smile-thumb.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#11684a">퀴즈로 확인 →</div>
{FT(2, False)}</div>""",
f"""<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:56px;font-weight:900;line-height:1.3;letter-spacing:-2px">파산한 그해에<br>못 넣으면 <span style="background:linear-gradient(transparent 60%,#fff 60%)">영영</span><br>비용이 안 된다?</div>
<div class="ox x" style="left:60px;top:640px"></div>
<img class="ch" src="ch/wink-none.svg" style="left:470px;top:620px;width:460px">
<div class="note" style="top:1020px">정답은 <b class="hl" style="font-weight:900">X</b>! 유보 채권은<br><b style="font-weight:900">이후 신고 때 가능해요</b></div>
{FT(3, True, '사전-2024-법규법인-1038')}</div>""",
f"""<div class="c bg-navy">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">이렇게 흘러가요</div><div class="h1" style="margin-top:8px">대손 유보 정리</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#e08a1e">①</div><div class="tx">결산 때 대손 계상<br>요건 미비 → 유보</div></div>
 <div class="row"><div class="ic" style="background:#e0463c">②</div><div class="tx">거래처 파산 등<br>대손 사유 발생</div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">③</div><div class="tx">그해 이후 확정신고<br><span style="color:#1f8a57">세무조정 손금산입</span></div></div>
</div>
{FT(4, True, '법인령 제19조의2')}</div>""",
f"""<div class="c bg-forest">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="font-size:34px;color:#fff3b0">대손 사유(8호)</div><div class="h1" style="margin-top:8px">이런 경우예요</div></div>
<div class="tiles" style="top:390px">
 <div class="tile t-blue"><div class="who">채무자</div><div class="amt" style="font-size:50px">파산</div></div>
 <div class="tile t-green"><div class="who">재산</div><div class="amt" style="font-size:50px">강제집행</div></div>
 <div class="tile t-orange"><div class="who">사업</div><div class="amt" style="font-size:50px">폐지</div></div>
 <div class="tile t-violet"><div class="who">채무자</div><div class="amt" style="font-size:46px">사망·행방불명</div></div>
</div>
<div class="abs" style="left:60px;right:60px;top:1060px;font-size:32px;font-weight:800;color:#fff">사유를 증명할 서류가 꼭 필요해요</div>
{FT(5, True, '법인령 제19조의2①8호')}</div>""",
f"""<div class="c dk bg-sky">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#1b5fa8">유보 대손금 1억 원 예시</div><div class="h1" style="font-size:62px;margin-top:6px">절세 효과는?</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>손금산입</small><b style="font-size:50px">1억</b></div><div class="op">×</div><div class="bx"><small>세율 구간</small><b style="font-size:50px">20%</b></div></div>
<div class="total" style="top:610px"><small>줄어드는 법인세</small><b>2,000만 원</b><span>지방소득세 별도 · 단순 예시</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e">유보 잔액부터<br><b style="color:#e0463c">점검하세요!</b></div>
{FT(6, True, '법인세법 제55조')}</div>""",
CTA('못 받은 외상값이 있으시다면,', '<span class="hl">유보 잔액</span>부터 확인해요!', '2027.01.01').replace('2026 Ver.', '2027 Ver.'),
]
