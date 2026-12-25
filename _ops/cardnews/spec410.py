import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]
CTA = runpy.run_path(os.path.join(_D, 'cta.py'))['CTA']

NUM = 410
SERIES = '55'
SLUG = 'farm-income-tax-free-crops-sideline-traditional-liquor'
CAT = '종합소득세'
DATE = '2026-12-25'
TITLE = '농사지으시는 분들의 소득세 — 쌀·보리 농사는 과세 대상이 아니고, 채소·과일·화훼는 수입 10억 원 이하 비과세, 소 50마리·돼지 700마리 이하 축산과 민박·특산물 부업은 연 3천만 원까지 비과세'
DESC = '소득세법 제19조제1항제1호에 따라 곡물 및 기타 식량작물 재배업은 사업소득에서 빠집니다. 그 밖의 작물재배업은 해당 과세기간 수입금액 합계액이 10억 원 이하이면 비과세(제12조제2호바목, 시행령 제9조의4), 농·어민이 경영하는 축산·민박·음식물판매·특산물제조 등 농어가부업소득은 별표 1 규모(젖소·소 50마리, 돼지 700마리, 닭·오리 15,000마리 등) 이내 축산 소득과 그 밖의 소득금액 연 3천만 원 이하가 비과세(제12조제2호다목, 시행령 제9조, 시행규칙 제6조)입니다. 수도권 밖 읍·면에서 만든 전통주 소득은 소득금액 연 1,200만 원 이하 비과세(시행령 제9조의2), 논·밭을 작물 생산에 빌려주고 받는 소득도 비과세(제12조제2호가목)입니다. 2026-12-25 현행 법령 기준.'
OGDESC = '소득세법 제12조2호가·다·라·바목, 제19조①1호, 시행령 제9조·제9조의2·제9조의4·별표 1, 시행규칙 제6조'
TAGS = ['농업소득', '작물재배업', '농가부업소득', '비과세', '종합소득세', '부산세무사']
ALTS = ['농업 소득 비과세 (표지)', '농업 소득 비과세 (상담 질문)', '농업 소득 비과세 (숫자로 보기)', '농업 소득 비과세 (O·X 퀴즈)', '농업 소득 비과세 (축산 규모)', '농업 소득 비과세 (확인할 점)', '농업 소득 비과세 (상담 안내)']

BODY = """<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
"농사지어 번 돈도 종합소득세를 내야 하나요?" 농촌에 계신 부모님이나 귀농하신 분들께 자주 듣는 질문입니다. 농업 소득은 세법이 크게 배려하는 분야라 <b>대부분은 세금이 없습니다</b>. 다만 무엇을 기르시는지, 부업 규모가 어느 정도인지에 따라 기준이 다르니 한 번에 정리해 드립니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li><b>쌀·보리 등 곡물·식량작물</b> 재배는 처음부터 사업소득이 아니라 소득세가 없습니다. <b>채소·과일·화훼 등</b> 다른 작물재배업은 한 해 <b>수입금액 10억 원 이하</b>면 비과세입니다.</li><li>농·어민의 <b>축산</b>은 소 50마리·돼지 700마리·닭 15,000마리 등 <b>정해진 규모 이내</b>면 비과세, 넘는 부분과 민박·특산물 같은 <b>다른 부업 소득</b>은 합쳐서 <b>연 3천만 원</b>(소득금액)까지 비과세입니다.</li><li><b>수도권 밖 읍·면</b>에서 만든 <b>전통주</b> 소득은 연 1,200만 원까지, <b>논·밭을 농사용으로 빌려주고</b> 받는 임대료도 비과세입니다.</li></ol>
<div class="small" style="margin-top:8px">(소득세법 제12조제2호, 제19조제1항제1호, 시행령 제9조·제9조의2·제9조의4·별표 1 / 2026-12-25 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"고향에서 딸기 하우스를 하면서 소도 몇 마리 키우고, 주말엔 농어촌민박도 합니다. 매출이 꽤 되는데 종합소득세를 신고해야 하나요?"</div>

<h2>1. 농업 소득, 이렇게 나뉩니다</h2>
<div class="tbl"><table>
<tr><th>소득</th><th>세금</th><th>기준</th><th>근거</th></tr>
<tr><td>쌀·보리 등 <b>곡물 및 기타 식량작물</b> 재배</td><td><b>과세 대상 아님</b></td><td>금액 제한 없음</td><td>소득세법 제19조①1호</td></tr>
<tr><td>채소·과일·화훼·특용작물 등 <b>그 밖의 작물재배업</b></td><td><b>비과세</b></td><td>해당 과세기간 <b>수입금액 합계 10억 원 이하</b></td><td>제12조2호바목, 시행령 제9조의4</td></tr>
<tr><td>농·어민의 <b>축산</b>(규모 이내)</td><td><b>비과세</b></td><td>별표 1 농가부업규모 이내(아래 표)</td><td>제12조2호다목, 시행령 제9조①1호</td></tr>
<tr><td>규모를 넘는 축산 + <b>민박·음식물판매·특산물제조·전통차제조</b> 등 부업</td><td><b>비과세</b></td><td>합친 <b>소득금액 연 3천만 원 이하</b></td><td>시행령 제9조①2호, 시행규칙 제6조</td></tr>
<tr><td><b>전통주</b> 제조(수도권 밖 읍·면)</td><td><b>비과세</b></td><td>소득금액 <b>연 1,200만 원 이하</b></td><td>제12조2호라목, 시행령 제9조의2</td></tr>
<tr><td><b>논·밭</b>을 작물 생산에 이용하게 하고 받는 임대료</td><td><b>비과세</b></td><td>금액 제한 없음</td><td>제12조2호가목</td></tr>
</table></div>
<p class="small">※ 민박은 「농어촌정비법」에 따른 농어촌민박사업, 특산물은 전통식품·수산전통식품·수산특산물, 전통차는 농림축산식품부장관이 인증한 차를 말합니다(시행령 제9조②~④). 작물재배업 수입금액이 10억 원을 넘는 경우의 과세 범위는 따로 검토가 필요하니 상담해 주세요.</p>

<h2>2. 축산 비과세 규모 (시행령 별표 1)</h2>
<div class="tbl"><table>
<tr><th>가축</th><th>규모</th><th>가축</th><th>규모</th></tr>
<tr><td>젖소</td><td>50마리</td><td>토끼</td><td>5,000마리</td></tr>
<tr><td>소</td><td>50마리</td><td>닭</td><td>15,000마리</td></tr>
<tr><td>돼지</td><td>700마리</td><td>오리</td><td>15,000마리</td></tr>
<tr><td>산양</td><td>300마리</td><td>양봉</td><td>100군</td></tr>
<tr><td>면양</td><td>300마리</td><td>개</td><td>500마리(2027년 말 발생 소득까지)</td></tr>
</table></div>
<p class="small">※ 성축 기준(육성우는 2마리를 1마리로 봄), 사육두수는 매월 말 현황의 평균입니다. 가축별로 따로 판단하고, 공동 축산은 지분 기준입니다(별표 1 비고, 시행규칙 제6조).</p>

<h2>3. 사례로 보기 (가상 사례)</h2>
<div class="tbl"><table>
<tr><th>소득</th><th>규모</th><th>판단</th></tr>
<tr><td>딸기 시설재배</td><td>한 해 수입금액 8억 원</td><td>10억 원 이하 → <b>비과세</b></td></tr>
<tr><td>한우</td><td>월말 평균 60마리(성축)</td><td>50마리까지 소득 <b>비과세</b>, 넘는 10마리 소득은 부업 소득에 합산</td></tr>
<tr><td>넘는 한우 10마리 소득 + 농어촌민박</td><td>소득금액 600만 원 + 1,800만 원 = 2,400만 원</td><td>3천만 원 이하 → <b>비과세</b></td></tr>
</table></div>
<p class="small">※ 금액은 설명을 위한 가상 사례이며, 합계는 python으로 검산했습니다.</p>

<h2>4. 확인하실 점</h2>
<ul>
<li>농가부업소득 비과세는 <b>농·어민이 경영하는</b> 부업에 적용됩니다. 농사를 짓지 않으면서 펜션·식당을 운영하시면 일반 사업소득입니다.</li>
<li>같은 농촌 민박이라도 「농어촌정비법」에 따른 <b>농어촌민박사업</b>이어야 부업 소득에 들어갑니다.</li>
<li>농산물을 <b>가공해 판매</b>하거나 농업 외 사업을 함께 하시면 그 부분은 별도로 따져야 합니다.</li>
<li>산에 심은 나무를 베어 파시는 소득은 <a href="/column/406-forest-timber-income-tax-free-30m.html">칼럼 406</a>, 직접 농사지은 땅을 파실 때의 양도세 감면은 <a href="/column/26-farmland-8year-exemption.html">칼럼 26</a>, 농어민 감면 상시화는 <a href="/column/383-farm-fishery-tax-relief-permanent-2027.html">칼럼 383</a>을 보세요.</li>
</ul>

<h2>5. 챙겨 두실 것</h2>
<ul class="check">
<li>☐ 작물별 <b>판매 내역</b>(공판장·농협 정산서, 직거래 입금 내역)으로 한 해 수입금액 확인</li>
<li>☐ 축산은 <b>월말 사육두수</b> 기록(축산업 등록·이력제 자료)</li>
<li>☐ 민박·특산물 등 부업은 <b>수입·경비 장부</b>로 소득금액 관리</li>
<li>☐ 기준을 넘을 것 같으면 다음 해 5월 <b>종합소득세 신고</b> 준비</li>
</ul>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>작물별 판매 정산서</td><td>곡물 여부·수입금액 10억 원</td></tr>
<tr><td>사육두수 기록</td><td>축산 비과세 규모</td></tr>
<tr><td>민박·특산물 장부</td><td>부업 소득금액 3천만 원</td></tr>
</table></div>
""" + _CTA

BASIS = '2026.12.25 현행 법령 기준'
def HD(): return '<div class="ver">2026 Ver.</div><div class="brand"><img src="mark.png">세무법인 인성</div>'
def FT(n, basis=True, law=''): return (f'<div class="basis">{law + " · " if law else ""}{BASIS}</div>' if basis else '') + f'<div class="pg">{n} / 7</div>'

CARDS = [
f"""<div class="c bg-forest">{HD()}
<div class="bokeh" style="left:90px;top:220px;width:120px;height:120px;background:#d4f5c4;opacity:.25"></div>
<div class="bokeh" style="left:860px;top:260px;width:90px;height:90px;background:#ffe08a;opacity:.3"></div>
<div class="cv-glow"></div>
<img class="ch" src="ch/smile-thumb.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">농사지어 번 돈, 세금은?</div><div class="t">대부분<br>비과세입니다</div><div class="series">종합소득세 절세 series {SERIES}편</div></div>
{FT(1, False)}</div>""",
f"""<div class="c dk bg-cream">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#a0522d">고객님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:840px"><div class="who">김○○ 고객님</div><div class="say">딸기 하우스, 한우,<br>농어촌민박까지 해요.<br><span class="mk">소득세 신고하나요?</span></div></div>
<div class="bub r" style="right:60px;top:690px;width:680px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">규모 안이면<br><span class="hl">모두 비과세</span>예요</div></div>
<img class="ch" src="ch/wink-none.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#a0522d">기준 보기 →</div>
{FT(2, False)}</div>""",
f"""<div class="c bg-navy">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">숫자로 보는 기준</div><div class="h1" style="margin-top:8px">농업 소득 비과세</div></div>
<div class="tiles" style="top:380px">
 <div class="tile t-green"><div class="who">쌀·보리 농사</div><div class="amt" style="font-size:54px">과세 X</div></div>
 <div class="tile t-blue"><div class="who">채소·과일 수입</div><div class="amt">10억<small>원</small></div></div>
 <div class="tile t-red"><div class="who">부업 소득금액</div><div class="amt" style="font-size:60px">3천만<small>원</small></div></div>
 <div class="tile t-blue"><div class="who">전통주 소득금액</div><div class="amt" style="font-size:56px">1,200만<small>원</small></div></div>
</div>
{FT(3, True, '소득세법 제12조2호·제19조①1호, 시행령 제9조 등')}</div>""",
f"""<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:60px;font-weight:900;line-height:1.3;letter-spacing:-2px">논을 이웃 농가에<br>빌려주고 받은 임대료도<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">비과세다?</span></div>
<div class="ox o" style="left:60px;top:640px"></div>
<img class="ch" src="ch/wow-none.svg" style="left:470px;top:620px;width:460px">
<div class="note" style="top:1020px">정답은 <b class="hl" style="font-weight:900">O</b>! 논·밭을 <b style="font-weight:900">작물 생산</b>에<br>이용하게 하고 받는 소득은 비과세</div>
{FT(4, True, '소득세법 제12조2호가목')}</div>""",
f"""<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">농·어민의 축산</div><div class="h1" style="font-size:62px;margin-top:6px">비과세 규모</div></div>
<div class="rows" style="top:380px">
 <div class="row"><div class="ic" style="background:#2fa36b">소</div><div class="tx">소·젖소<br><span style="color:#1f8a57">50마리</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">돈</div><div class="tx">돼지<br><span style="color:#1b5fa8">700마리</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">닭</div><div class="tx">닭·오리<br><span style="color:#c0392b">15,000마리</span></div></div>
</div>
<div class="abs small" style="left:60px;right:60px;top:1060px;color:#16213e;font-size:32px;font-weight:800">넘는 부분은 <b style="color:#e0463c">다른 부업과 합쳐 3천만 원</b>까지</div>
{FT(5, True, '소득세법 시행령 제9조①, 별표 1, 시행규칙 제6조')}</div>""",
f"""<div class="c bg-sunset">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:34px">알아 두세요</div><div class="h1" style="margin-top:8px">확인할 점</div></div>
<div class="rows" style="top:390px">
 <div class="row"><div class="ic" style="background:#3d8bff">①</div><div class="tx">부업 비과세는<br><span style="color:#1b5fa8">농·어민이 경영할 때</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">②</div><div class="tx">민박은<br><span style="color:#1f8a57">농어촌민박사업만</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">전통주는<br><span style="color:#c0392b">수도권 밖 읍·면</span></div></div>
</div>
<div class="abs" style="left:60px;right:60px;top:1060px;font-size:34px;font-weight:800;color:#fff">판매 정산서·사육두수 기록을 보관하세요!</div>
{FT(6, True, '소득세법 시행령 제9조·제9조의2')}</div>""",
CTA('농사·축산·민박 소득이 있으시다면,', '<span class="hl">비과세 기준</span> 확인!', '2026.12.25'),
]
