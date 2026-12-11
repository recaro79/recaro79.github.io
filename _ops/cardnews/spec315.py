import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]
CTA = runpy.run_path(os.path.join(_D, 'cta.py'))['CTA']

NUM = 315
SLUG = 'population-decline-area-second-home-special'
CAT = '양도소득세'
DATE = '2026-12-11'
TITLE = '지방 인구감소지역에 집을 하나 더 사셔도 1세대1주택 — 기존 집을 팔 때 비과세, 종부세도 1주택자로, 비수도권 기준시가 9억 원(관심지역 4억 원) 이하·광역시 구와 같은 시·군·구 제외, 현행 법률상 2026년 12월 31일까지 취득분'
DESC = '1주택(입주권·분양권 1개 포함)을 가진 1세대가 2024년 1월 4일부터 2026년 12월 31일까지 인구감소지역(또는 수도권 밖 인구감소관심지역) 주택 1채를 취득하면, 기존 주택을 팔 때 그 집을 주택 수에서 빼고 1세대1주택 비과세를 판단하며, 종합부동산세도 1세대1주택자로 봅니다(조세특례제한법 제71조의2, 시행령 제68조의2). 수도권·광역시 구·기존 주택과 같은 시·군·구는 제외되고 기준시가 한도(비수도권 9억 원, 수도권 접경 인구감소지역·관심지역 4억 원)가 있습니다. 2029년 말까지 연장하는 정부안은 확정 전입니다. 2026-12-11 현행 법령 기준.'
OGDESC = '조특법 제71조의2, 시행령 제68조의2, 종부세법 제8조①'
TAGS = ['인구감소지역', '세컨드홈', '1세대1주택비과세', '종합부동산세', '양도소득세', '부산세무사']
ALTS = ['인구감소지역 주택 특례 (표지)', '인구감소지역 주택 특례 (상담 질문)', '인구감소지역 주택 특례 (혜택 두 가지)', '인구감소지역 주택 특례 (O·X 퀴즈)', '인구감소지역 주택 특례 (계산)', '인구감소지역 주택 특례 (요건 정리)', '인구감소지역 주택 특례 (상담 안내)']

BODY = '''<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
"고향이나 바닷가 쪽에 작은 집을 하나 더 사고 싶은데, 2주택이 되면 지금 사는 집 팔 때 세금이 걱정입니다." 이런 분들을 위한 제도가 <b>인구감소지역 주택 취득자 과세특례</b>, 흔히 말하는 <b>'세컨드홈' 특례</b>입니다. 요건에 맞는 지방 주택 1채는 <b>집 수에서 빼 주어</b>, 기존 집을 팔 때 1세대1주택 비과세를 받을 수 있고 종합부동산세도 1주택자로 계산합니다. 현행 법률상 <b>2026년 12월 31일까지 취득</b>해야 하므로, 올해 안에 잔금을 생각하고 계신 분은 꼭 읽어 보세요.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li>1주택(또는 입주권·분양권 1개) 1세대가 <b>인구감소지역 주택 1채</b>를 더 사면, 기존 집을 팔 때 그 집은 <b>주택 수에서 빠져</b> 1세대1주택 비과세를 판단합니다.</li><li>종합부동산세도 <b>1세대1주택자</b>로 보아 공제금액 <b>12억 원</b>을 적용합니다(9월 16~30일 신청).</li><li><b>수도권·광역시의 구·기존 집과 같은 시·군·구</b>는 제외, <b>기준시가 9억 원</b>(수도권 접경 인구감소지역과 인구감소관심지역은 4억 원) 이하, 현행 법률상 <b>2026년 12월 31일까지 취득</b>분입니다.</li></ol>
<div class="small" style="margin-top:8px">(조세특례제한법 제71조의2, 같은 법 시행령 제68조의2, 종합부동산세법 제8조① / 2026-12-11 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"부산 아파트 한 채에 살고 있습니다. 경남 군 지역에 주말용 주택을 하나 사면, 나중에 부산 아파트 팔 때 비과세가 안 되나요?"</div>

<h2>1. 어떤 혜택이 있나요</h2>
<div class="tbl"><table>
<tr><th>세목</th><th>혜택</th><th>근거</th></tr>
<tr><td>양도소득세</td><td>인구감소지역주택을 취득하기 <b>전부터 보유한 주택</b>(입주권·분양권 포함)을 양도할 때, 인구감소지역주택을 <b>그 세대의 소유주택이 아닌 것으로 보아</b> 1세대1주택 비과세를 적용</td><td>조특법 제71조의2①</td></tr>
<tr><td>종합부동산세</td><td>1주택 1세대가 인구감소지역주택 1채를 취득하면 <b>1세대1주택자</b>로 봄 → 공제금액 12억 원(일반 9억 원)</td><td>조특법 제71조의2②, 종부세법 제8조①</td></tr>
<tr><td>신청</td><td>양도세: 양도소득세 신고 때 과세특례신고서 제출 / 종부세: 그해 <b>9월 16일~30일</b> 신청(다음 해부터는 변동 없으면 생략 가능)</td><td>조특법 제71조의2③, 시행령 제68조의2②④</td></tr>
</table></div>
<p class="small">※ 양도세 특례는 <b>먼저 갖고 있던 집을 팔 때</b> 적용됩니다. 기존 집이 1세대1주택 비과세 요건(2년 보유, 취득 당시 조정대상지역이면 2년 거주 등)을 갖추어야 하고, 양도가액 12억 원을 넘는 고가주택은 넘는 부분만큼 과세됩니다(<a href="/column/01-one-house-exemption.html">칼럼 01</a>).</p>

<h2>2. 어떤 집이 해당되나요 (인구감소지역주택)</h2>
<div class="tbl"><table>
<tr><th>구분</th><th>지역</th><th>제외 지역</th><th>가액(기준시가) 한도</th></tr>
<tr><td>① 인구감소지역</td><td>행정안전부 고시 인구감소지역</td><td>수도권(단, 접경지역은 대상), 광역시(군은 가능), 기존 주택과 같은 시·군·구</td><td>수도권 밖: <b>9억 원</b> 이하<br>수도권(접경지역): <b>4억 원</b> 이하</td></tr>
<tr><td>② 인구감소관심지역</td><td>수도권 밖의 인구감소관심지역</td><td>광역시(군은 가능), 기존 주택과 같은 시·군·구</td><td><b>4억 원</b> 이하</td></tr>
</table></div>
<p class="small">※ 가액은 주택과 딸린 토지의 <b>기준시가 합계</b>로, 취득일 현재(종부세는 취득일과 매년 6월 1일 과세기준일 현재) 판단합니다(시행령 제68조의2①). 비수도권 9억 원 한도는 2025년 8월 14일 이후 취득분부터, 인구감소관심지역은 2025년 11월 28일 이후 취득분부터 적용됩니다(각 부칙). 해당 시·군 목록은 행정안전부 「인구감소지역 및 인구감소관심지역 지정 고시」(2026년 10월 20일 시행)에서 확인하실 수 있습니다.</p>
<p><b>부산에 계신 분이라면</b> — 부산은 광역시이므로 <b>구 지역의 주택은 대상이 아닙니다.</b> 주로 경남·경북 등 다른 도의 인구감소지역 시·군에 있는 주택이 대상이 되며, 지금 사는 집과 <b>같은 시·군·구</b>에 사는 것도 제외됩니다.</p>

<h2>3. 얼마나 차이가 날까요 — 계산 예시</h2>
<p>박○○ 님(가칭)이 조정대상지역이 아닌 부산의 아파트를 5억 원에 사서 6년 보유·거주한 뒤 9억 원에 판다고 가정합니다. 그 사이 2026년에 경남의 인구감소지역 군에 기준시가 1억 원짜리 주택을 1채 샀습니다(필요경비는 없다고 가정).</p>
<div class="tbl"><table>
<tr><th>구분</th><th>특례 없이 2주택</th><th>특례 적용</th></tr>
<tr><td>양도차익</td><td>400,000,000</td><td rowspan="6" style="vertical-align:middle"><b>1세대1주택 비과세</b><br>(양도가액 12억 원 이하)<br><b>0원</b></td></tr>
<tr><td>장기보유특별공제(6년 12%)</td><td>48,000,000</td></tr>
<tr><td>양도소득금액</td><td>352,000,000</td></tr>
<tr><td>과세표준(기본공제 250만 원)</td><td>349,500,000</td></tr>
<tr><td>양도소득세(40%, 누진 9,406만 원 방식)</td><td>113,860,000</td></tr>
<tr><td>지방소득세 포함</td><td><b>125,246,000</b></td></tr>
</table></div>
<p class="small">※ 이해를 돕기 위해 구성한 가상 사례이며 python으로 계산·검산했습니다(소득세법 제55조·제95조·제103조·제104조). 실제 세액은 필요경비·보유기간·지역에 따라 달라집니다.</p>

<h2>4. 적용 기한 — 올해 안 취득이 확실합니다</h2>
<ul>
<li>현행 법률은 <b>2024년 1월 4일부터 2026년 12월 31일까지</b> 취득한 인구감소지역주택에 적용합니다(조특법 제71조의2①②).</li>
<li>정부는 2026년 8월 3일 세제개편안에서 이 기한을 <b>2029년 12월 31일까지 3년 연장</b>하고 수도권 접경 인구감소지역 한도를 6억 원으로 올리는 안을 냈습니다(2027년 1월 1일 이후 취득분부터). 12월 2일 국회를 통과한 조세특례제한법 개정안에 이 내용이 그대로 들어갔는지는 <b>법률 공포 전이라 아직 확인되지 않았습니다(확정 아님).</b></li>
<li>세법상 취득일은 보통 <b>잔금일</b>(잔금 전 등기하면 등기접수일)이므로, 올해 안에 확실히 적용받으시려면 <b>12월 31일 전에 잔금</b>을 마치셔야 합니다.</li>
</ul>

<h2>5. 확인해 두실 점</h2>
<ul class="check">
<li>☐ 지금 우리 세대가 가진 집(입주권·분양권 포함)이 <b>1개</b>뿐이다.</li>
<li>☐ 살 집의 시·군이 <b>인구감소지역(관심지역) 고시</b>에 있고, 광역시의 구·수도권(접경 제외)이 아니다.</li>
<li>☐ 지금 집과 <b>같은 시·군·구가 아니다.</b></li>
<li>☐ 집과 딸린 땅의 <b>기준시가 합계</b>가 한도(9억·4억 원) 이하다.</li>
<li>☐ 기존 집을 팔 때 <b>과세특례신고서</b>를, 종부세는 <b>9월 16~30일 신청서</b>를 내야 한다.</li>
</ul>
<p>함께 보시면 좋은 글: 농어촌주택·고향주택 특례(<a href="/column/103-rural-house-one-house-exemption.html">칼럼 103</a>), 종부세 지방 저가주택·일시적 2주택(<a href="/column/310-comprehensive-tax-one-house-special-cases-2026.html">칼럼 310</a>).</p>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>주민등록등본(세대원)·세대 전체 주택 목록</td><td>1주택 여부, 입주권·분양권 보유</td></tr>
<tr><td>기존 주택 매매계약서·등기부등본</td><td>보유·거주기간, 비과세 요건</td></tr>
<tr><td>살 주택의 주소·공동주택(개별주택)가격</td><td>지역 해당 여부, 기준시가 한도</td></tr>
</table></div>
''' + _CTA

BASIS = '2026.12.11 현행 법령 기준'
def HD(): return '<div class="ver">2026 Ver.</div><div class="brand"><img src="mark.png">세무법인 인성</div>'
def FT(n, basis=True, law=''): return (f'<div class="basis">{law + " · " if law else ""}{BASIS}</div>' if basis else '') + f'<div class="pg">{n} / 7</div>'

CARDS = [
f'''<div class="c bg-forest">{HD()}
<div class="bokeh" style="left:90px;top:220px;width:120px;height:120px;background:#c8f0d0;opacity:.3"></div>
<div class="bokeh" style="left:860px;top:260px;width:90px;height:90px;background:#ffe3b0;opacity:.35"></div>
<div class="cv-glow"></div>
<img class="ch" src="ch/wink-thumb.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">지방 세컨드홈 특례</div><div class="t">집을 하나 더 사도<br>1세대1주택</div><div class="series">양도세 절세 series 37편</div></div>
{FT(1, False)}</div>''',
f'''<div class="c dk bg-cream">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#a0522d">고객님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:840px"><div class="who">박○○ 님</div><div class="say">시골에 집 하나 더 사면<br>지금 집 팔 때<br><span class="mk">비과세</span> 안 되죠?</div></div>
<div class="bub r" style="right:60px;top:690px;width:680px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">인구감소지역 집이면<br><span class="hl">집 수에서 빠져요</span></div></div>
<img class="ch" src="ch/smile-doc.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#a0522d">혜택 보기 →</div>
{FT(2, False)}</div>''',
f'''<div class="c dk bg-sky">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="font-size:36px;color:#1b5fa8">혜택은 두 가지</div><div class="h1" style="margin-top:8px">양도세 + 종부세</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#2fa36b">①</div><div class="tx">기존 집 팔 때<br><span style="color:#1f8a57">1세대1주택 비과세</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">종부세도 1주택자<br><span style="color:#1b5fa8">공제 12억 원</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">현행 법률상<br><span style="color:#c0392b">2026.12.31.까지 취득</span></div></div>
</div>
{FT(3, True, '조특법 제71조의2①②')}</div>''',
f'''<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:62px;font-weight:900;line-height:1.3;letter-spacing:-2px">부산·대구 같은<br>광역시의 구에 있는 집도<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">특례가 된다?</span></div>
<div class="ox x" style="left:60px;top:640px"></div>
<img class="ch" src="ch/wow-none.svg" style="left:470px;top:620px;width:460px">
<div class="note" style="top:1020px">정답은 <b class="hl" style="font-weight:900">X</b>! 광역시는 <b style="font-weight:900">군 지역만</b> 가능하고<br>지금 집과 같은 시·군·구도 안 돼요.</div>
{FT(4, True, '조특법 시행령 제68조의2①')}</div>''',
f'''<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">5억 산 집 6년 살고 9억에 양도 (가상)</div><div class="h1" style="font-size:62px;margin-top:6px">세금 차이</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>특례 없이 2주택</small><b style="color:#ff5c8a;font-size:56px">1억 2,525만</b></div><div class="op">→</div><div class="bx"><small>특례 적용</small><b style="color:#2fa36b;font-size:60px">0원</b></div></div>
<div class="total" style="top:610px"><small>양도차익 4억 원</small><b>1세대1주택 비과세</b><span>지방소득세 포함 비교</span></div>
<img class="ch" src="ch/smile-piggy.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e"><b style="color:#e0463c">특례 없으면</b><br>장기보유공제 12%<br>일반세율로 과세</div>
{FT(5, True, '소득세법 제55조·제95조·제104조')}</div>''',
f'''<div class="c bg-night">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:34px">사기 전에 확인</div><div class="h1" style="margin-top:8px">대상 주택 요건</div></div>
<div class="rows" style="top:390px">
 <div class="row"><div class="ic" style="background:#2fa36b">①</div><div class="tx">인구감소지역 고시<br><span style="color:#1f8a57">수도권·광역시 구 제외</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">기준시가<br><span style="color:#1b5fa8">9억 원(관심지역 4억)</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">지금 집과<br><span style="color:#c0392b">다른 시·군·구</span></div></div>
</div>
{FT(6, True, '조특법 시행령 제68조의2①')}</div>''',
CTA('세컨드홈 사기 전에', '<span class="hl">요건</span> 확인!'),
]
