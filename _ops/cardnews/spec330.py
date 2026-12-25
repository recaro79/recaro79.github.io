import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]
CTA = runpy.run_path(os.path.join(_D, 'cta.py'))['CTA']

NUM = 330
SLUG = 'second-home-special-extended-2029'
CAT = '양도소득세'
DATE = '2026-12-25'
TITLE = '지방 세컨드홈 1주택 특례, 2029년 12월 31일 취득분까지 연장 확정 — 2027년 취득분부터는 인구감소지역·관심지역 외 "수도권 밖 그 밖의 지역"도 법률에 추가, 구체적인 주택 요건은 시행령에서 정합니다'
DESC = '2026년 12월 22일 공포된 조세특례제한법 개정(법률 제22152호)으로 1주택 1세대가 인구감소지역 등 주택 1채를 더 취득해도 기존 주택 양도 시 1세대1주택 비과세를 판단하고 종합부동산세도 1세대 1주택자로 보는 특례의 취득 기한이 2026년 12월 31일에서 2029년 12월 31일로 연장되고, 대상 지역에 "수도권 밖의 지역으로서 인구감소지역·인구감소관심지역에 해당하지 아니하는 지역"(제3호)이 추가됐습니다(제71조의2①②). 개정 규정은 2027년 1월 1일 이후 취득분부터 적용합니다(부칙 제16조). 주택 소재지·가액 요건은 대통령령에 위임되어 있어 시행령 개정 후 확정됩니다. 2026-12-25 현행·공포 법령 기준.'
OGDESC = '조세특례제한법 제71조의2(2027.1.1. 시행), 법률 제22152호 부칙 제16조'
TAGS = ['세컨드홈', '인구감소지역', '1세대1주택비과세', '2027세법개정', '지방주택', '부산세무사']
ALTS = ['세컨드홈 특례 연장 (표지)', '세컨드홈 특례 연장 (상담 질문)', '세컨드홈 특례 연장 (달라지는 점)', '세컨드홈 특례 연장 (O·X 퀴즈)', '세컨드홈 특례 연장 (적용 시기)', '세컨드홈 특례 연장 (아직 정해지지 않은 것)', '세컨드홈 특례 연장 (상담 안내)']

BODY = '''<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
지난 칼럼(<a href="/column/315-population-decline-area-second-home-special.html">칼럼 315</a>)에서 "지방 인구감소지역 주택을 하나 더 사도 1세대1주택" 특례의 기한이 <b>2026년 12월 31일</b>이고, 연장안은 공포 전이라 확정이 아니라고 말씀드렸습니다. <b>2026년 12월 22일 개정 조세특례제한법이 공포</b>되어 기한이 <b>2029년 12월 31일</b>까지로 <b>확정</b>됐고, 대상 지역도 넓어졌습니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li>1주택(또는 입주권·분양권 1개) 1세대가 대상 주택 1채를 더 취득해도 기존 집 양도 시 <b>1세대1주택 비과세</b> 판단, 종부세도 <b>1세대 1주택자</b> — 취득 기한이 <b>2029년 12월 31일</b>까지로 연장됐습니다.</li><li>대상 지역에 ① 인구감소지역 ② 수도권 밖 인구감소관심지역에 더해 <b>③ 수도권 밖의 그 밖의 지역</b>이 법률에 추가됐습니다(2027년 1월 1일 이후 취득분부터).</li><li>어느 지역의 어떤 가격대 주택이 대상인지(광역시 구 포함 여부·기준시가 한도 등)는 <b>시행령이 개정돼야 확정</b>됩니다.</li></ol>
<div class="small" style="margin-top:8px">(조세특례제한법 제71조의2①~④, 법률 제22152호(2026. 12. 22. 공포) 부칙 제1조·제16조 / 2026-12-25 현행·공포 법령 기준 · 주택 요건은 대통령령 위임으로 미확정)</div>
</div>

{{CARDNEWS}}
<div class="quote">"올해 안에 잔금을 못 치르면 혜택이 끝나는 줄 알고 서둘렀는데, 연장됐다고요?"</div>

<h2>1. 무엇이 달라졌나요</h2>
<div class="tbl"><table>
<tr><th>구분</th><th>개정 전</th><th>개정 후(2026.12.22. 공포)</th></tr>
<tr><td>취득 기한</td><td>2024.1.4.~2026.12.31.</td><td><b>2024.1.4.~2029.12.31.</b></td></tr>
<tr><td>대상 지역(법률)</td><td>① 인구감소지역<br>② 수도권 밖 인구감소관심지역</td><td>①·② 그대로 + <b>③ 수도권 밖의 지역으로서 ①·②에 해당하지 않는 지역</b></td></tr>
<tr><td>주택 요건(소재지·가액 등)</td><td colspan="2">대통령령으로 정함 — 현행 시행령: 광역시 구·기존 주택과 같은 시군구 제외, 기준시가 9억 원(관심지역 등 4억 원) 이하</td></tr>
<tr><td>종합부동산세</td><td>2026.12.31.까지 취득 시 1세대 1주택자</td><td><b>2029.12.31.까지</b> 취득 시 1세대 1주택자(9월 16~30일 신청)</td></tr>
</table></div>
<p class="small">※ 근거: 조세특례제한법 제71조의2(개정), 부칙 제16조("제71조의2의 개정규정은 이 법 시행 이후 인구감소지역등주택을 취득하는 경우부터 적용한다"). 2026년 12월 31일까지 취득하신 분은 종전 규정(현행 시행령 요건)으로 판단합니다. 2027년 종부세 1세대 1주택 공제금액(실거주 14억·비거주 12억 원)은 <a href="/column/328-comprehensive-real-estate-tax-2027-residence.html">칼럼 328</a>을 참고하세요.</p>

<h2>2. 부산에 사시는 분께</h2>
<p>현행 시행령은 광역시의 <b>구</b> 지역 주택을 대상에서 빼고 있어, 부산 구 지역 주택은 지금까지 해당되지 않았습니다. 새로 추가된 ③ "수도권 밖의 그 밖의 지역"에 부산 등 광역시 구가 들어가는지, 기준시가 한도는 얼마인지는 <b>시행령이 나와야 알 수 있습니다</b>. 법률 문언만으로 "부산 집도 된다"고 단정하시면 안 됩니다.</p>

<h2>3. 확인해 두실 점</h2>
<ul class="check">
<li>☐ 2026년에 이미 취득하셨다면: <b>종전 요건</b>(인구감소지역·관심지역, 광역시 구 제외, 기준시가 한도)을 충족했는지 확인하세요.</li>
<li>☐ 2027년 이후 취득 계획이라면: <b>시행령 개정</b>으로 지역·가격 요건이 확정된 뒤 계약하시는 것이 안전합니다.</li>
<li>☐ 특례는 <b>먼저 갖고 있던 집</b>을 팔 때 적용됩니다. 기존 집이 2년 보유(취득 당시 조정대상지역이면 2년 거주) 등 비과세 요건을 갖춰야 합니다.</li>
<li>☐ 종부세 특례는 해당 연도 <b>9월 16~30일</b>에 신청해야 합니다.</li>
</ul>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>기존 주택 등기사항증명서·매매계약서</td><td>취득일·보유·거주기간</td></tr>
<tr><td>추가 취득(예정) 주택 정보</td><td>소재지·기준시가·취득(잔금)일</td></tr>
<tr><td>주민등록등본</td><td>1세대 구성·주택 수</td></tr>
</table></div>
''' + _CTA

BASIS = '2026.12.25 현행·공포 법령 기준'
def HD(): return '<div class="ver">2026 Ver.</div><div class="brand"><img src="mark.png">세무법인 인성</div>'
def FT(n, basis=True, law=''): return (f'<div class="basis">{law + " · " if law else ""}{BASIS}</div>' if basis else '') + f'<div class="pg">{n} / 7</div>'

CARDS = [
f'''<div class="c bg-forest">{HD()}
<div class="bokeh" style="left:90px;top:220px;width:120px;height:120px;background:#d6ffd9;opacity:.3"></div>
<div class="bokeh" style="left:860px;top:260px;width:90px;height:90px;background:#ffe3b0;opacity:.35"></div>
<div class="cv-glow"></div>
<img class="ch" src="ch/wow-thumb.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">지방 세컨드홈 1주택 특례</div><div class="t">2029년까지<br>연장 확정</div><div class="series">양도세 절세 series 39편</div></div>
{FT(1, False)}</div>''',
f'''<div class="c dk bg-cream">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#a0522d">고객님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:840px"><div class="who">강○○ 고객님</div><div class="say">올해 안에 잔금 못 하면<br>혜택이 <span class="mk">끝나는</span> 줄<br>알았어요</div></div>
<div class="bub r" style="right:60px;top:690px;width:680px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px"><span class="hl">2029년 말</span>까지<br>연장됐어요</div></div>
<img class="ch" src="ch/smile-doc.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#a0522d">달라진 점 →</div>
{FT(2, False)}</div>''',
f'''<div class="c bg-night">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">2026.12.22. 공포</div><div class="h1" style="margin-top:8px">달라진 점</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#2fa36b">①</div><div class="tx">취득 기한<br><span style="color:#1f8a57">2026 → 2029년 말</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">대상 지역 추가<br><span style="color:#1b5fa8">수도권 밖 그 밖의 지역</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">종부세 1주택 특례<br><span style="color:#c0392b">같이 2029년까지</span></div></div>
</div>
{FT(3, True, '조특법 제71조의2①②')}</div>''',
f'''<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:60px;font-weight:900;line-height:1.3;letter-spacing:-2px">이제 부산 구 지역<br>주택도 확실히<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">대상이 된다?</span></div>
<div class="ox x" style="left:60px;top:640px"></div>
<img class="ch" src="ch/wow-none.svg" style="left:470px;top:620px;width:460px">
<div class="note" style="top:1020px">정답은 <b class="hl" style="font-weight:900">X</b>(아직 미정)! 지역·가격 요건은<br><b style="font-weight:900">시행령</b>이 나와야 확정돼요.</div>
{FT(4, True, '조특법 제71조의2①·④')}</div>''',
f'''<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">언제 산 집에 어떤 규정?</div><div class="h1" style="font-size:62px;margin-top:6px">적용 시기</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>2026.12.31.까지</small><b style="color:#ff5c8a;font-size:50px">종전 규정</b></div><div class="op">·</div><div class="bx"><small>2027.1.1. 이후</small><b style="color:#2fa36b;font-size:50px">개정 규정</b></div></div>
<div class="total" style="top:610px"><small>취득일은 보통</small><b>잔금일</b><span>잔금 전 등기하면 등기접수일</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e"><b style="color:#e0463c">부칙 제16조</b><br>취득일 기준이에요</div>
{FT(5, True, '법률 제22152호 부칙 제16조')}</div>''',
f'''<div class="c bg-sunset">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:34px">시행령에서 정할 것</div><div class="h1" style="margin-top:8px">아직 미정</div></div>
<div class="rows" style="top:390px">
 <div class="row"><div class="ic" style="background:#2fa36b">①</div><div class="tx">③지역 범위<br><span style="color:#1f8a57">광역시 구 포함 여부</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">주택 가격 한도<br><span style="color:#1b5fa8">기준시가 얼마까지</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">계약은<br><span style="color:#c0392b">시행령 확인 후</span></div></div>
</div>
{FT(6, True, '조특법 제71조의2①·④')}</div>''',
CTA('지방 주택 하나 더 사신다면', '<span class="hl">시행령</span> 확인 후 계약!', '2026.12.25'),
]
