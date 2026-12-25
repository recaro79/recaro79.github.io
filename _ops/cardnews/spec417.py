import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]
CTA = runpy.run_path(os.path.join(_D, 'cta.py'))['CTA']

NUM = 417
SERIES = '51'
SLUG = 'non-capital-unsold-new-apartment-house-count-exclusion-2027'
CAT = '양도소득세'
DATE = '2026-12-25'
TITLE = '집 한 채 있는 분이 지방 "준공 후 미분양" 아파트를 사셨다면 — 기존 집 팔 때 주택 수에서 빼 1세대1주택 비과세, 종부세도 1주택자로, 취득 기한 2027년 12월 31일까지 1년 연장(85㎡·7억 원 이하)'
DESC = '조세특례제한법 제98조의9에 따라 1주택을 보유한 1세대가 2024.1.10.부터 2027.12.31.까지(2026.12.22. 개정으로 1년 연장) 수도권 밖의 준공 후 미분양주택을 취득하면, 기존 주택을 양도할 때 그 미분양주택을 소유주택이 아닌 것으로 보아 1세대1주택 비과세(소득세법 제89조제1항제3호)를 적용하고, 종합부동산세에서도 1세대 1주택자로 봅니다(9.16.~9.30. 신청). 요건은 전용 85㎡ 이하, 취득가액 7억 원 이하(2026.2.27. 이후 취득분, 그 전 6억 원), 사업주체·분양사업자 등과 최초로 맺은 계약, 사용검사일까지 분양되지 않아 선착순 공급, 시장·군수·구청장의 확인 날인입니다(시행령 제98조의8). 2026-12-25 현행 법령 기준.'
OGDESC = '조특법 제98조의9(법률 제22152호 2027.1.1. 시행본), 시행령 제98조의8, 시행령 부칙 제36127호 제21조, 소득세법 제89조①3호·제95조'
TAGS = ['준공후미분양', '지방미분양', '1세대1주택', '주택수제외', '양도소득세', '부산세무사']
ALTS = ['지방 준공 후 미분양 주택 특례 (표지)', '지방 준공 후 미분양 주택 특례 (상담 질문)', '지방 준공 후 미분양 주택 특례 (요건)', '지방 준공 후 미분양 주택 특례 (O·X 퀴즈)', '지방 준공 후 미분양 주택 특례 (세금 비교)', '지방 준공 후 미분양 주택 특례 (확인 날인)', '지방 준공 후 미분양 주택 특례 (상담 안내)']

BODY = """<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
집이 한 채 있는 분이 집을 더 사면 2주택이 되어, 나중에 기존 집을 팔 때 <b>1세대1주택 비과세</b>를 받기 어렵습니다. 그런데 <b>수도권 밖</b>에서 다 짓고도 팔리지 않은 <b>"준공 후 미분양" 아파트</b>를 사시면, 그 집은 <b>없는 것으로 보고</b> 기존 집 비과세를 판단해 줍니다. 원래 2026년 말까지 산 집에만 적용되던 이 특례가 <b>2027년 12월 31일 취득분까지 1년 연장</b>되었습니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li>1주택자가 <b>2024.1.10.~2027.12.31.</b>에 수도권 밖 준공 후 미분양주택을 사면, 기존 집을 팔 때 그 집을 <b>주택 수에서 빼고</b> 1세대1주택 비과세를 판단합니다.</li><li>종합부동산세에서도 <b>1세대 1주택자</b>로 봅니다(해마다 9월 16일~30일 신청).</li><li>요건은 <b>전용 85㎡ 이하·취득가액 7억 원 이하</b>(2026.2.27. 전 취득분은 6억 원), 분양회사와 <b>최초로</b> 맺은 계약, 그리고 계약서에 받는 <b>시·군·구청장의 확인 날인</b>입니다.</li></ol>
<div class="small" style="margin-top:8px">(조세특례제한법 제98조의9, 시행령 제98조의8, 시행령 부칙 제36127호 제21조 / 2026-12-25 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"부산에 사는 집이 한 채 있는데, 경남에 다 지어 놓고 안 팔린 새 아파트를 싸게 준다고 합니다. 이걸 사면 나중에 지금 집 팔 때 세금이 나오나요?"</div>

<h2>1. 특례 요건 한눈에</h2>
<div class="tbl"><table>
<tr><th>항목</th><th>요건</th><th>근거</th></tr>
<tr><td>누가</td><td><b>1주택을 보유한 1세대</b></td><td>조특법 제98조의9①</td></tr>
<tr><td>언제 취득</td><td><b>2024.1.10.~2027.12.31.</b>(2026.12.22. 개정으로 2026년 말 → 2027년 말)</td><td>같은 조 ①·②, 법률 제22152호</td></tr>
<tr><td>어디</td><td><b>수도권 밖</b></td><td>같은 조 ①1호</td></tr>
<tr><td>규모·가격</td><td>전용 <b>85㎡ 이하</b>, 취득가액 <b>7억 원 이하</b>(2026.2.27. 전 취득분은 6억 원 이하)</td><td>시행령 제98조의8①1·2호, 부칙 제21조</td></tr>
<tr><td>누구에게서</td><td>주택법상 <b>사업주체</b>, 건축물분양법상 <b>분양사업자</b>, 공사대금으로 주택을 받은 <b>시공자</b></td><td>시행령 제98조의8①3호</td></tr>
<tr><td>어떤 계약</td><td>그 주택의 매매(공급·분양)계약을 <b>최초로</b> 체결, 사용검사(사용승인)일까지 분양되지 않아 <b>선착순</b>으로 공급된 주택</td><td>같은 항 4·5호</td></tr>
</table></div>

<h2>2. 무엇이 달라지나요</h2>
<div class="tbl"><table>
<tr><th>세금</th><th>특례 내용</th><th>신청</th></tr>
<tr><td>양도소득세</td><td>미분양주택을 사기 <b>전부터 갖고 있던 집</b>을 팔 때, 미분양주택을 소유주택이 아닌 것으로 보아 <b>1세대1주택 비과세</b> 판단</td><td>양도세 신고 때 과세특례신고서 + 확인 날인 계약서 사본</td></tr>
<tr><td>종합부동산세</td><td>미분양주택을 사도 <b>1세대 1주택자</b>로 봄</td><td>해당 연도 <b>9월 16일~30일</b> 신청(변동 없으면 다음 해부터 생략 가능)</td></tr>
</table></div>
<p class="small">※ 기존 집이 비과세를 받으려면 기존 집 자체의 <b>2년 보유</b>(취득 당시 조정대상지역이면 2년 거주) 요건은 따로 갖춰야 합니다(소득세법 제89조①3호). 양도가액 12억 원 초과분은 과세됩니다.</p>

<h2>3. 세금 비교 (가상 사례)</h2>
<p>부산 아파트(취득 당시 조정대상지역이 아니었다고 가정)를 8년 보유·거주하고 2027년에 <b>10억 원</b>에 판다고 가정합니다(취득가액·필요경비 5억 원). 그 전에 경남의 준공 후 미분양 아파트(84㎡, 5억 원)를 요건대로 샀습니다.</p>
<div class="tbl"><table>
<tr><th>구분</th><th>특례 적용(1주택으로 봄)</th><th>특례 없이 2주택</th></tr>
<tr><td>양도차익</td><td>5억 원</td><td>5억 원</td></tr>
<tr><td>장기보유특별공제</td><td>—</td><td>8,000만 원(8년 16%)</td></tr>
<tr><td>과세표준</td><td>—</td><td>4억 1,750만 원(기본공제 250만 원 차감)</td></tr>
<tr><td>양도소득세(지방소득세 포함)</td><td><b>0원(비과세)</b></td><td><b>약 1억 5,517만 원</b></td></tr>
</table></div>
<p class="small">※ python으로 계산·검산한 가상 사례입니다(소득세법 제55조·제95조·제103조, 현행 장기보유특별공제 기준). 실제 세액은 보유·거주기간과 양도 시기에 따라 달라집니다.</p>

<h2>4. 확인하실 점</h2>
<ul>
<li>계약하실 때 분양회사가 시·군·구청에서 <b>"준공후미분양주택 확인 날인"</b>을 받은 계약서를 주는지 꼭 확인하세요. 이 날인이 없으면 특례를 받기 어렵습니다(시행령 제98조의8②③).</li>
<li>분양권을 산 경우나 다른 사람이 분양받았다가 되파는 집은 <b>최초 계약</b>이 아니라 대상이 아닙니다.</li>
<li>취득가액 기준은 <b>2026.2.27. 이후</b> 취득분부터 7억 원이고, 그 전에 산 집은 6억 원입니다.</li>
<li>취득세는 별도 법(지방세법)이라 요건이 다를 수 있습니다(<a href="/column/255-multi-home-acquisition-tax-surcharge.html">칼럼 255</a>). 일시적 2주택 특례와 비교는 <a href="/column/04-temporary-two-house.html">칼럼 04</a>, 지방 세컨드홈 특례는 <a href="/column/330-second-home-special-extended-2029.html">칼럼 330</a>을 보세요.</li>
</ul>

<h2>5. 챙겨 두실 것</h2>
<ul class="check">
<li>☐ <b>확인 날인</b>을 받은 매매(공급)계약서 원본 보관</li>
<li>☐ 전용면적·취득가액(85㎡·7억 원) 확인</li>
<li>☐ 기존 집의 보유·거주 기간 확인</li>
<li>☐ 종부세는 <b>9월 16일~30일</b> 신청, 양도세는 신고 때 과세특례신고서 제출</li>
</ul>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>미분양주택 계약서(확인 날인)</td><td>특례 요건</td></tr>
<tr><td>기존 주택 등기·주민등록초본</td><td>보유·거주 기간</td></tr>
<tr><td>양도 예정 계약 조건</td><td>비과세·12억 원 초과 여부</td></tr>
</table></div>
""" + _CTA

BASIS = '2026.12.25 현행 법령 기준'
def HD(): return '<div class="ver">2026 Ver.</div><div class="brand"><img src="mark.png">세무법인 인성</div>'
def FT(n, basis=True, law=''): return (f'<div class="basis">{law + " · " if law else ""}{BASIS}</div>' if basis else '') + f'<div class="pg">{n} / 7</div>'

CARDS = [
f"""<div class="c bg-night">{HD()}
<div class="bokeh" style="left:90px;top:220px;width:120px;height:120px;background:#ffe08a;opacity:.25"></div>
<div class="bokeh" style="left:860px;top:260px;width:90px;height:90px;background:#bfe3ff;opacity:.3"></div>
<div class="cv-glow"></div>
<img class="ch" src="ch/wow-doc.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">지방 준공 후 미분양 아파트</div><div class="t">사도 1주택!<br>2027년 말까지</div><div class="series">양도세 절세 series {SERIES}편</div></div>
{FT(1, False)}</div>""",
f"""<div class="c dk bg-cream">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#a0522d">고객님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:840px"><div class="who">한○○ 고객님</div><div class="say">집 한 채 있는데<br>지방 미분양 새 아파트를<br><span class="mk">사도 비과세 되나요?</span></div></div>
<div class="bub r" style="right:60px;top:690px;width:680px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">요건 맞으면<br><span class="hl">주택 수에서 빠져요</span></div></div>
<img class="ch" src="ch/smile-thumb.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#a0522d">요건 보기 →</div>
{FT(2, False)}</div>""",
f"""<div class="c bg-forest">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">숫자로 보는 요건</div><div class="h1" style="margin-top:8px">준공 후 미분양</div></div>
<div class="tiles" style="top:380px">
 <div class="tile t-green"><div class="who">전용면적</div><div class="amt">85<small>㎡ 이하</small></div></div>
 <div class="tile t-blue"><div class="who">취득가액</div><div class="amt">7억<small>원 이하</small></div></div>
 <div class="tile t-red"><div class="who">취득 기한</div><div class="amt" style="font-size:54px">27.12.31</div></div>
 <div class="tile t-blue"><div class="who">지역</div><div class="amt" style="font-size:54px">수도권 밖</div></div>
</div>
<div class="abs" style="left:60px;right:60px;top:1060px;font-size:30px;font-weight:700;color:#fff">2026.2.27. 전 취득분은 6억 원 이하</div>
{FT(3, True, '조특법 제98조의9, 시행령 제98조의8')}</div>""",
f"""<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:60px;font-weight:900;line-height:1.3;letter-spacing:-2px">다른 사람이 분양받은<br>미분양 아파트를 되사도<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">특례가 된다?</span></div>
<div class="ox x" style="left:60px;top:640px"></div>
<img class="ch" src="ch/wow-none.svg" style="left:470px;top:620px;width:460px">
<div class="note" style="top:1020px">정답은 <b class="hl" style="font-weight:900">X</b>! 분양회사와 <b style="font-weight:900">최초로</b><br>계약한 사람만 됩니다</div>
{FT(4, True, '조특법 시행령 제98조의8①3·4호')}</div>""",
f"""<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">기존 집 차익 5억 원·8년 보유 (가상)</div><div class="h1" style="font-size:62px;margin-top:6px">양도세 비교</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>특례 적용</small><b style="color:#2fa36b;font-size:54px">0원</b></div><div class="op">vs</div><div class="bx"><small>2주택 과세</small><b style="font-size:50px">1.55억</b></div></div>
<div class="total" style="top:610px"><small>지방소득세 포함</small><b>약 1억 5,517만 원</b><span>특례 없을 때 낼 세금</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e">기존 집 2년 보유 요건은<br><b style="color:#e0463c">따로 갖춰야 해요</b></div>
{FT(5, True, '소득세법 제89조①3호·제95조')}</div>""",
f"""<div class="c bg-sunset">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:34px">이것 없으면 안 돼요</div><div class="h1" style="margin-top:8px">확인 날인</div></div>
<div class="rows" style="top:390px">
 <div class="row"><div class="ic" style="background:#3d8bff">①</div><div class="tx">분양회사가 시·군·구청에<br><span style="color:#1b5fa8">미분양 확인 요청</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">②</div><div class="tx">계약서에<br><span style="color:#1f8a57">확인 날인 받아 교부</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">양도세 신고·종부세 신청 때<br><span style="color:#c0392b">계약서 사본 제출</span></div></div>
</div>
<div class="abs" style="left:60px;right:60px;top:1060px;font-size:34px;font-weight:800;color:#fff">계약 전에 날인 여부부터 확인하세요!</div>
{FT(6, True, '조특법 시행령 제98조의8②~④')}</div>""",
CTA('지방 미분양 아파트를 고민 중이시라면,', '<span class="hl">주택 수 특례</span> 확인!', '2026.12.25'),
]
