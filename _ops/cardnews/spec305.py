import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]

NUM = 305
SLUG = 'inherited-rental-business-registration-income'
CAT = '상속세·종합소득세'
DATE = '2026-12-11'
TITLE = '부모님의 상가 임대·가게를 이어받으셨다면 — 사업자등록은 새로 내지 않고 "상속" 정정신고, 공동상속이면 공동사업자, 사망일까지 소득은 부모님 몫(6개월 안 준확정신고)·그 뒤는 상속인 소득으로 나눠 계산'
DESC = '상속으로 사업자의 명의가 바뀌면 사업자등록을 새로 하지 않고 사업자등록 정정신고를 합니다(부가가치세법 시행령 제14조①5호). 피상속인의 소득과 상속인의 소득은 구분해 계산하므로(소득세법 제44조), 사망일까지의 소득은 상속개시일이 속하는 달의 말일부터 6개월 안에 상속인이 준확정신고하고, 그 뒤의 임대소득은 상속인이 다음 해 5월에 신고합니다. 여러 명이 상속받으면 공동사업자로 지분대로 나눕니다. 2026-12-11 현행 법령 기준.'
OGDESC = '부가세법 시행령 제14조, 소득세법 제43조·제44조·제74조'
TAGS = ['상가상속', '사업자등록정정', '공동사업자', '준확정신고', '임대소득', '부산세무사']
ALTS = ['상속받은 임대사업 (표지)', '상속받은 임대사업 (상담 질문)', '상속받은 임대사업 (사업자등록)', '상속받은 임대사업 (O·X 퀴즈)', '상속받은 임대사업 (소득 나누기)', '상속받은 임대사업 (일정)', '상속받은 임대사업 (상담 안내)']

BODY = '''<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
아버님이 운영하시던 <b>상가 임대사업이나 가게</b>를 자녀분들이 이어받는 경우가 많습니다. 상속세만 챙기다 보면 <b>"사업자등록은 어떻게 하나요? 올해 임대료 소득세는 누가 신고하나요?"</b>라는 부분을 놓치기 쉽습니다. 오늘은 상속받은 사업의 등록과 소득세 신고를 정리해 드리겠습니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li>상속으로 사업자의 명의가 바뀌면 새로 등록하지 않고 <b>사업자등록 정정신고</b>를 합니다.</li><li>사망일까지의 소득은 <b>부모님 몫</b>으로, 상속인이 상속개시일이 속하는 달의 말일부터 <b>6개월 안에 준확정신고</b>합니다. 그 뒤 소득은 <b>상속인 소득</b>입니다.</li><li>여러 자녀가 함께 상속받으면 <b>공동사업자</b>가 되어 지분(손익분배비율)대로 소득을 나눠 각자 신고합니다.</li></ol>
<div class="small" style="margin-top:8px">(부가가치세법 시행령 제14조①5호, 소득세법 제43조·제44조·제74조 / 2026-12-11 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"아버지가 9월에 돌아가셨고 상가는 저와 동생이 반씩 받기로 했습니다. 월세 소득세는 누가, 언제 신고하나요?"</div>

<h2>1. 사업자등록 — 새 등록이 아니라 "정정"</h2>
<div class="tbl"><table>
<tr><th>상황</th><th>할 일</th><th>근거</th></tr>
<tr><td>상속으로 사업자 명의가 바뀜</td><td>지체 없이 <b>사업자등록 정정신고서</b> 제출(사업자등록증 첨부), 세무서는 2일 안에 정정 재발급</td><td>부가세법 시행령 제14조①5호·②·③</td></tr>
<tr><td>공동사업자 구성원·지분이 바뀜</td><td>정정신고 사유</td><td>같은 항 6호</td></tr>
<tr><td>임차인과의 계약</td><td>임대인 지위를 상속인이 이어받으므로, 세금계산서 발급 명의도 상속인으로 바뀝니다</td><td>—</td></tr>
</table></div>

<h2>2. 소득세 — 사망일을 기준으로 나눕니다</h2>
<p>소득세법 제44조①은 <b>피상속인의 소득에 대한 소득세</b>와 <b>상속인의 소득에 대한 소득세</b>를 구분해 계산하도록 정하고 있습니다. 아래는 가상 사례입니다.</p>
<div class="tbl"><table>
<tr><th>기간</th><th>누구의 소득</th><th>신고</th></tr>
<tr><td>2026.1.1.~9.15.(사망일)</td><td>아버님(피상속인)</td><td>상속인이 <b>2027.3.31.까지 준확정신고</b>(상속개시일이 속하는 달의 말일부터 6개월)</td></tr>
<tr><td>2026.9.16.~12.31.</td><td>자녀 2명(지분 1/2씩, 공동사업자)</td><td>각자 다른 소득과 합쳐 <b>2027년 5월</b> 종합소득세 신고</td></tr>
</table></div>
<p class="small">※ 소득세법 제74조①, 제43조. 이해를 돕기 위해 구성한 가상 사례입니다. 1월 1일~5월 31일 사이에 돌아가셨고 직전 연도 신고도 하지 않으셨다면 직전 연도분도 같은 기한에 신고합니다(제74조②). 준확정신고 세액은 상속세 계산 때 공과금으로 빼 드립니다(<a href="/column/98-deceased-income-tax-return.html">칼럼 98</a>).</p>

<h2>3. 공동상속이면 공동사업자</h2>
<ul class="check">
<li>☐ 상속재산 <b>협의분할</b>로 누가 몇 %를 받는지 먼저 정했다(<a href="/column/28-inheritance-division-gift-tax.html">칼럼 28</a>).</li>
<li>☐ 공동사업자 <b>손익분배비율</b>을 지분대로 정해 정정신고에 반영했다(<a href="/column/70-joint-business-income-split.html">칼럼 70</a>).</li>
<li>☐ 상속받은 상가의 상속세 평가에서 <b>임대료 환산가액</b>을 확인했다(<a href="/column/116-rental-property-valuation.html">칼럼 116</a>).</li>
<li>☐ 사업을 이어가지 않고 정리한다면 <b>폐업 시 부가세</b>도 검토했다(<a href="/column/224-vat-on-remaining-assets-at-closure.html">칼럼 224</a>).</li>
</ul>

<h2>4. 일정 한눈에(9월 15일 사망 가정)</h2>
<div class="tbl"><table>
<tr><th>할 일</th><th>기한</th></tr>
<tr><td>사업자등록 정정신고</td><td>지체 없이</td></tr>
<tr><td>상속세 신고·납부, 아버님 종합소득세 준확정신고</td><td>2027년 3월 31일</td></tr>
<tr><td>상속인 몫 임대소득 종합소득세</td><td>2027년 5월</td></tr>
</table></div>
<p>상속 직후에는 챙길 일이 한꺼번에 몰립니다. 상속세와 사업 관련 신고를 함께 정리해 드리겠습니다.</p>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>사망진단서·가족관계증명서</td><td>상속개시일·상속인</td></tr>
<tr><td>사업자등록증·임대차계약서</td><td>정정신고·임대 현황</td></tr>
<tr><td>상속재산 분할협의서</td><td>지분·손익분배비율</td></tr>
<tr><td>사망일까지 임대료·경비 자료</td><td>준확정신고</td></tr>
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
<img class="ch" src="ch/smile-doc.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">상속받은 상가 임대사업</div><div class="t">사업자등록과<br>월세 소득세는?</div><div class="series">상속세 절세 series 14편</div></div>
{FT(1, False)}</div>''',
# 2 대화
f'''<div class="c dk bg-cream">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#a0522d">고객님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:820px"><div class="who">서○○ 님</div><div class="say">아버지 상가를<br>동생과 <span class="mk">반씩</span> 받았어요.<br>월세 신고는요?</div></div>
<div class="bub r" style="right:60px;top:690px;width:660px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">사망일 기준으로<br><span class="hl">나눠서</span> 신고해요</div></div>
<img class="ch" src="ch/wink-doc.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#a0522d">자세히 보기 →</div>
{FT(2, False)}</div>''',
# 3 사업자등록
f'''<div class="c bg-forest">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">새로 내지 않아요</div><div class="h1" style="margin-top:8px">사업자등록 정정</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#2fa36b">①</div><div class="tx">상속으로 명의 변경<br><span style="color:#1f8a57">정정신고 사유</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">지체 없이 제출<br><span style="color:#1b5fa8">사업자등록증 첨부</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">세무서<br><span style="color:#c0392b">2일 안 정정 재발급</span></div></div>
</div>
{FT(3, True, '부가가치세법 시행령 제14조①5호·②·③')}</div>''',
# 4 OX
f'''<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:62px;font-weight:900;line-height:1.3;letter-spacing:-2px">올해 월세는<br>전부 상속인이<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">신고한다?</span></div>
<div class="ox x" style="left:60px;top:600px"></div>
<img class="ch" src="ch/wow-none.svg" style="left:470px;top:580px;width:480px">
<div class="note" style="top:1000px">정답은 <b class="hl" style="font-weight:900">X</b>! 사망일까지는 <b style="font-weight:900">부모님 소득</b>,<br>그 뒤는 상속인 소득이에요.</div>
{FT(4, True, '소득세법 제44조①')}</div>''',
# 5 소득 나누기
f'''<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">2026.9.15. 사망 · 자녀 2명 1/2씩 (가상)</div><div class="h1" style="font-size:62px;margin-top:6px">소득 나누기</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>1.1.~9.15.</small><b style="color:#2fa36b;font-size:60px">아버님</b></div><div class="op">|</div><div class="bx"><small>9.16.~12.31.</small><b style="color:#ff5c8a;font-size:60px">자녀 2명</b></div></div>
<div class="total" style="top:610px"><small>아버님 몫 준확정신고</small><b>2027.3.31.</b><span>상속개시일이 속한 달 말일부터 6개월</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e"><b style="color:#e0463c">자녀 몫</b>은<br>공동사업자로 1/2씩<br>2027년 5월 신고</div>
{FT(5, True, '소득세법 제43조·제44조·제74조①')}</div>''',
# 6 일정
f'''<div class="c bg-night">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:34px">9월 15일 사망 가정</div><div class="h1" style="margin-top:8px">할 일 일정</div></div>
<div class="rows" style="top:390px">
 <div class="row"><div class="ic" style="background:#2fa36b">①</div><div class="tx">사업자등록 정정<br><span style="color:#1f8a57">지체 없이</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">상속세·준확정신고<br><span style="color:#1b5fa8">2027년 3월 31일</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">상속인 임대소득<br><span style="color:#c0392b">2027년 5월</span></div></div>
</div>
{FT(6, True, '부가세법 시행령 제14조, 소득세법 제74조, 상증법 제67조')}</div>''',
# 7 상담 안내
_S217['CARDS'][6].replace('공익 출연 전에', '상속 직후').replace('<span class="hl">기한</span> 확인!', '<span class="hl">신고</span> 한 번에!').replace('2026.11.27 현행', '2026.12.11 현행'),
]
