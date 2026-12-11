import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]

NUM = 290
SLUG = 'short-term-rental-6year-comprehensive-tax-exclusion'
CAT = '종합부동산세'
DATE = '2026-12-11'
TITLE = '빌라·다세대를 6년 단기민간임대주택으로 등록하시면 종부세 합산에서 빠집니다 — 2025년 6월 4일 도입, 매입임대 공시가격 수도권 4억·지방 2억 원 이하, 6년 임대·임대료 5% 증액 제한, 9월 16~30일 합산배제 신고'
DESC = '2025년 6월 4일부터 아파트를 제외한 주택을 6년 이상 임대하는 단기민간임대주택으로 등록하면 종합부동산세 합산배제를 받을 수 있습니다. 매입임대는 임대개시일(또는 최초 합산배제 신고 연도 과세기준일) 공시가격이 수도권 4억 원·수도권 밖 2억 원 이하, 건설임대는 2호 이상·149㎡ 이하·6억 원 이하가 요건이고, 6년 이상 임대와 임대료 5% 증액 제한을 지켜야 합니다. 1주택 이상 세대가 조정대상지역에서 새로 취득한 주택은 제외되며, 9월 16일부터 30일까지 합산배제 신고를 해야 합니다. 종합부동산세법 제8조, 시행령 제3조, 민간임대주택법 제2조 기준. 2026-12-11 현행 법령 기준.'
OGDESC = '종합부동산세법 제8조②③, 시행령 제3조①10·11호·⑧⑨'
TAGS = ['종부세합산배제', '단기민간임대', '임대사업자', '빌라', '종합부동산세', '부산세무사']
ALTS = ['6년 단기임대 종부세 합산배제 (표지)', '6년 단기임대 종부세 합산배제 (상담 질문)', '6년 단기임대 종부세 합산배제 (요건)', '6년 단기임대 종부세 합산배제 (O·X 퀴즈)', '6년 단기임대 종부세 합산배제 (가격 기준)', '6년 단기임대 종부세 합산배제 (신고)', '6년 단기임대 종부세 합산배제 (상담 안내)']

BODY = '''<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
12월에 종부세 고지서를 받고 "세 놓고 있는 빌라 때문에 종부세가 나온다"고 걱정하시는 분들이 계십니다. 2025년 6월 4일부터 <b>6년 단기민간임대주택</b> 제도가 생기면서, 요건을 갖춘 빌라·다세대 등은 <b>종부세 합산에서 빼는 길</b>이 다시 열렸습니다. 내년 종부세를 위해 미리 정리해 드리겠습니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li><b>아파트를 제외한 주택</b>을 <b>6년 이상 임대</b>하는 단기민간임대주택으로 등록하면 종부세 <b>합산배제</b>를 받을 수 있습니다(2025.6.4. 이후 납세의무 성립분).</li><li>매입임대는 임대개시일(또는 최초 신고 연도 과세기준일) <b>공시가격 수도권 4억 원·수도권 밖 2억 원 이하</b>, 임대료 증액 <b>5% 이하</b>가 요건입니다.</li><li>구청 임대사업자 등록 + 세무서 사업자등록 후 <b>9월 16일~30일</b>에 합산배제 신고를 해야 합니다.</li></ol>
<div class="small" style="margin-top:8px">(종합부동산세법 제8조②③, 시행령 제3조①10호·11호·⑧⑨, 대통령령 제35352호 부칙 / 2026-12-11 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"부산에 세 놓은 빌라 두 채 때문에 종부세 대상이 됐어요. 빼는 방법이 있나요?"</div>

<h2>1. 6년 단기민간임대주택이란?</h2>
<p>민간임대주택법이 개정되어 임대사업자가 <b>6년 이상 임대할 목적</b>으로 취득해 임대하는 <b>단기민간임대주택</b>이 생겼습니다. 다만 <b>아파트</b>(도시형 생활주택이 아닌 것)는 대상이 아닙니다(민간임대주택법 제2조제6호의2). 종부세법 시행령도 이에 맞춰 2025년 6월 4일부터 단기민간임대주택을 합산배제 대상에 넣었습니다(시행령 제3조①10호·11호).</p>

<h2>2. 합산배제 요건</h2>
<div class="tbl"><table>
<tr><th>구분</th><th>매입임대(11호)</th><th>건설임대(10호)</th></tr>
<tr><td>호수</td><td>1호도 가능</td><td>같은 시·도 안 <b>2호 이상</b></td></tr>
<tr><td>규모</td><td>-</td><td>전용 149㎡ 이하</td></tr>
<tr><td>공시가격</td><td>임대개시일(또는 최초 합산배제 신고 연도 과세기준일) 기준 <b>수도권 4억 원·수도권 밖 2억 원 이하</b></td><td>6억 원 이하</td></tr>
<tr><td>임대기간</td><td colspan="2"><b>6년 이상</b> 계속 임대</td></tr>
<tr><td>임대료</td><td colspan="2">증가율 <b>5% 이하</b>, 증액 후 1년 안에는 다시 증액 청구 불가</td></tr>
</table></div>
<p class="small">※ 매입임대는 ① 1세대가 1주택 이상을 가진 상태에서 세대원이 <b>조정대상지역</b>에서 새로 취득한 주택(공고일 이전 취득·계약분 제외), ② 법인 등이 조정대상지역 공고 후 등록 신청한 주택은 제외됩니다(11호 나목). 과세기준일 현재 임대사업자 등록과 세무서 사업자등록이 되어 있어야 합니다.</p>

<h2>3. 기존 10년 장기일반민간임대와 비교</h2>
<div class="tbl"><table>
<tr><th>구분</th><th>6년 단기(매입)</th><th>10년 장기일반(매입)</th></tr>
<tr><td>임대기간</td><td>6년 이상</td><td>10년 이상</td></tr>
<tr><td>공시가격 기준(30호 미만)</td><td>수도권 4억·그 밖 2억 원</td><td>수도권 6억·그 밖 3억 원</td></tr>
<tr><td>아파트</td><td>대상 아님</td><td>2020.7.11. 이후 등록 신청한 아파트 매입임대 제외</td></tr>
</table></div>
<p class="small">※ 시행령 제3조①8호·11호 기준입니다.</p>

<h2>4. 신고와 사후관리</h2>
<ul class="check">
<li>☐ 합산배제를 받으려는 해 <b>9월 16일부터 30일까지</b> 임대주택 합산배제 신고서를 냅니다(종부세법 제8조③). 최초 신고 후 신고 내용에 변동이 없으면 다음 해부터 생략할 수 있습니다(시행령 제3조⑨).</li>
<li>☐ 과세기준일(6월 1일) 현재 임대를 시작했다면 신고기간 종료일까지 사업자등록을 해도 과세기준일 현재 등록한 것으로 봅니다(시행령 제3조① 각 호 외의 부분 후단).</li>
<li>☐ 임대료 5% 증액 제한을 어기면 <b>그 과세연도를 포함해 연속 2개 과세연도</b> 동안 합산배제에서 빠집니다(시행령 제3조⑧).</li>
<li>☐ 임차인이 나간 뒤 다음 임차인이 들어오기까지 <b>2년 이내</b>면 계속 임대한 것으로 봅니다(시행령 제3조⑦4호).</li>
</ul>
<p>합산배제가 되면 그 주택은 종부세 과세표준 합산에서 빠지고, 남은 주택만으로 종부세를 계산합니다. 다만 양도세·재산세·취득세 등 다른 세금의 혜택과 요건은 따로 확인하셔야 합니다.</p>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>등기부등본·건축물대장</td><td>주택 유형(아파트 여부), 면적, 취득일</td></tr>
<tr><td>공동주택·개별주택 공시가격</td><td>4억·2억 원 기준</td></tr>
<tr><td>임대차계약서(직전·현재)</td><td>임대료 5% 증액 제한</td></tr>
<tr><td>세대 보유 주택 현황</td><td>조정대상지역 신규 취득 제외 여부</td></tr>
</table></div>
<p>임대 등록은 6년 동안의 의무가 따르므로, 종부세 절세 효과와 의무를 함께 따져 보고 결정하시는 것이 좋습니다. 종부세 기본은 <a href="/column/154-comprehensive-real-estate-tax-one-house.html">칼럼 154</a>, 임대주택 사업자등록은 <a href="/column/239-housing-rental-business-registration-penalty.html">칼럼 239</a>를 참고해 주세요.</p>
''' + _CTA

BASIS = '2026.12.11 현행 법령 기준'
def HD(): return '<div class="ver">2026 Ver.</div><div class="brand"><img src="mark.png">세무법인 인성</div>'
def FT(n, basis=True, law=''): return (f'<div class="basis">{law + " · " if law else ""}{BASIS}</div>' if basis else '') + f'<div class="pg">{n} / 7</div>'

_S217 = runpy.run_path(os.path.join(_D, 'spec217.py'))

CARDS = [
f'''<div class="c bg-sunset">{HD()}
<div class="bokeh" style="left:90px;top:220px;width:120px;height:120px;background:#ffe3b0;opacity:.3"></div>
<div class="cv-glow"></div>
<img class="ch" src="ch/wink-thumb.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">세 놓은 빌라 때문에 종부세?</div><div class="t">6년 단기임대<br>합산배제</div><div class="series">부가세·기타 series 21편</div></div>
{FT(1, False)}</div>''',
f'''<div class="c dk bg-cream">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#a0522d">임대인의 질문</div>
<div class="bub" style="left:60px;top:240px;width:820px"><div class="who">강○○ 님</div><div class="say">세 놓은 <span class="mk">빌라 두 채</span>,<br>종부세에서<br>뺄 수 있나요?</div></div>
<div class="bub r" style="right:60px;top:690px;width:660px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">6년 단기임대로<br><span class="hl">합산배제 가능</span></div></div>
<img class="ch" src="ch/smile-doc.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#a0522d">요건 보기 →</div>
{FT(2, False)}</div>''',
f'''<div class="c bg-forest">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">매입임대 기준</div><div class="h1" style="margin-top:8px">합산배제 요건</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#e0463c">①</div><div class="tx">아파트 제외 주택<br><span style="color:#c0392b">6년 이상 임대</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">공시가격 수도권 4억<br><span style="color:#1b5fa8">수도권 밖 2억 이하</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">③</div><div class="tx">임대료 증액 5% 이하<br><span style="color:#1f8a57">임대·사업자 등록</span></div></div>
</div>
{FT(3, True, '종부세법 시행령 제3조①11호')}</div>''',
f'''<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:62px;font-weight:900;line-height:1.3;letter-spacing:-2px">아파트도 6년<br>단기임대로 등록하면<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">합산배제?</span></div>
<div class="ox x" style="left:60px;top:600px"></div>
<img class="ch" src="ch/wow-none.svg" style="left:470px;top:580px;width:480px">
<div class="note" style="top:1000px">정답은 <b class="hl" style="font-weight:900">X</b>! 단기민간임대주택은<br><b style="font-weight:900">아파트를 제외</b>한 주택이에요.</div>
{FT(4, True, '민간임대주택법 제2조제6호의2')}</div>''',
f'''<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">매입임대 공시가격 기준 (30호 미만)</div><div class="h1" style="font-size:62px;margin-top:6px">6년 vs 10년</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>6년 단기 · 지방</small><b style="color:#2fa36b">2억</b></div><div class="op">vs</div><div class="bx"><small>10년 장기 · 지방</small><b style="color:#ff5c8a">3억</b></div></div>
<div class="total" style="top:610px"><small>수도권은</small><b>4억 vs 6억</b><span>임대개시일 등 기준 공시가격</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e"><b style="color:#e0463c">제외</b><br>· 1주택 세대의 조정지역<br>&nbsp;&nbsp;신규 취득 주택</div>
{FT(5, True, '종부세법 시행령 제3조①8호·11호')}</div>''',
f'''<div class="c bg-night">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:34px">꼭 챙기세요</div><div class="h1" style="margin-top:8px">신고·사후관리</div></div>
<div class="rows" style="top:390px">
 <div class="row"><div class="ic" style="background:#2fa36b">①</div><div class="tx">9월 16~30일<br><span style="color:#1f8a57">합산배제 신고</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">임대료 5% 위반<br><span style="color:#1b5fa8">2개 연도 배제 제외</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">공실 2년 이내<br><span style="color:#c0392b">계속 임대로 인정</span></div></div>
</div>
{FT(6, True, '종부세법 제8조③, 시행령 제3조⑦⑧⑨')}</div>''',
_S217['CARDS'][6].replace('공익 출연 전에', '임대 등록 전에').replace('<span class="hl">기한</span> 확인!', '<span class="hl">요건</span> 점검!').replace('2026.11.27 현행', '2026.12.11 현행'),
]
