import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]
CTA = runpy.run_path(os.path.join(_D, 'cta.py'))['CTA']

NUM = 486
SERIES = '35'
SLUG = 'one-heir-living-abroad-inheritance-tax-filing-9-months'
CAT = '상속세'
DATE = '2027-01-01'
TITLE = '상속인 중 한 명만 해외에 살아도 상속세 신고기한은 9개월입니다 — 주민등록이 국내에 있어도 실제 생활 근거로 판단합니다'
DESC = '상속세 신고기한은 상속개시일이 속하는 달의 말일부터 6개월이지만, 피상속인이나 상속인이 외국에 주소를 둔 경우에는 9개월입니다(상증법 제67조④). 국세청은 외국에 주소를 둔 상속인이 한 명이라도 있으면 적용되고, 주민등록상 주소가 국내라도 외국에 생활근거를 두었다면 생활관계의 객관적 사실로 판단한다고 봅니다(사전-2026-법규재산-1555·0134, 사전-2025-법규재산-0230). 배우자상속재산분할기한도 신고기한 다음 날부터 9개월이라 함께 늦어집니다. 2027-01-01 현행 법령 기준.'
OGDESC = '상속세 및 증여세법 제67조④·제19조②, 기본통칙 67-0…1, 국세청 사전-2026-법규재산-1555·0134, 사전-2025-법규재산-0230'
TAGS = ['상속세', '신고기한', '해외거주', '비거주자', '배우자상속공제', '부산세무사']
ALTS = ['해외 상속인 신고기한 (표지)', '해외 사는 자녀 문의 (상담 질문)', '전원 해외여야 9개월 O·X 퀴즈', '판단 기준 (목록)', '핵심 기간 (숫자 타일)', '날짜 계산 예시 (계산 예시)', '상속세 상담 (상담 안내)']

BODY = """<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
아버님이 돌아가셨는데 형제 중 한 명이 해외에서 일하고 있다면, 상속세 신고기한은 얼마일까요? 보통은 <b>6개월</b>이지만, 해외에 사는 상속인이 <b>한 명이라도</b> 있으면 <b>9개월</b>로 늘어납니다. 주민등록을 국내에 둔 채 해외에서 사는 경우도 따져 볼 수 있습니다. 2026년 국세청 회신을 바탕으로 정리해 드립니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li>피상속인이나 상속인이 <b>외국에 주소</b>를 두면 신고기한은 상속개시일이 속하는 달의 말일부터 <b>9개월</b>입니다(상증법 제67조④).</li><li>외국에 주소를 둔 상속인이 <b>한 명만 있어도</b> 적용되고, 주소는 주민등록만이 아니라 <b>가족·자산 등 생활관계</b>로 판단합니다.</li><li><b>배우자상속재산분할기한</b>도 신고기한 다음 날부터 9개월이라 함께 늦어집니다(제19조②).</li></ol>
<div class="small" style="margin-top:8px">(상속세 및 증여세법 제67조·제19조, 국세청 사전-2026-법규재산-1555 / 2027-01-01 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"아버지가 8월에 돌아가셨습니다. 저는 한국에 살고, 동생은 주민등록은 한국에 있지만 몇 년째 중국에서 일하며 삽니다. 신고를 6개월 안에 꼭 해야 하나요?"</div>

<h2>1. 법은 이렇게 정하고 있습니다</h2>
<div class="tbl"><table>
<tr><th>조문</th><th>내용</th></tr>
<tr><td>상증법 제67조①</td><td>상속개시일이 속하는 달의 말일부터 <b>6개월 이내</b> 신고</td></tr>
<tr><td>상증법 제67조④</td><td><b>피상속인이나 상속인이 외국에 주소를 둔 경우</b>에는 그 기간을 <b>9개월</b>로 함</td></tr>
<tr><td>기본통칙 67-0…1</td><td>"상속인이 외국에 주소를 둔 경우"란 <b>외국에 주소를 둔 상속인이 있는 경우</b>를 말함</td></tr>
<tr><td>상증법 제19조②</td><td>배우자상속공제는 <b>신고기한의 다음 날부터 9개월</b>이 되는 날(배우자상속재산분할기한)까지 분할(등기 등)해야 적용</td></tr>
</table></div>

<h2>2. 국세청은 이렇게 봅니다</h2>
<div class="tbl"><table>
<tr><th>해석</th><th>내용</th></tr>
<tr><td>사전-2026-법규재산-0134<br>(2026.3.3.)</td><td>상속개시일 당시 외국에 주소를 둔 상속인이 있으면 제67조④에 따라 신고기한이 <b>9개월로 연장</b></td></tr>
<tr><td>사전-2026-법규재산-1555<br>(2026.11.18.)</td><td>상속인 중 1인이 <b>주민등록은 국내</b>에 두었으나 <b>중국에 생활근거</b>를 둔 사안 → 외국에 주소를 둔 경우인지는 <b>주민등록 여부뿐 아니라 생계를 같이하는 가족·자산의 유무 등 생활관계의 객관적 사실</b>로 판단(사전-2025-법규재산-0230 참조)</td></tr>
</table></div>

<h2>3. 날짜로 보면 (2026년 8월 사망 예시)</h2>
<div class="tbl"><table>
<tr><th>구분</th><th>국내 상속인만 있을 때</th><th>해외 상속인이 있을 때</th></tr>
<tr><td>상속세 신고기한</td><td>2027.2.28.(일요일이고 3.1.은 공휴일이라 실제로는 3.2.)</td><td><b>2027.5.31.</b></td></tr>
<tr><td>배우자상속재산분할기한</td><td>2027.11.30.</td><td><b>2028.2.29.</b></td></tr>
</table></div>
<p class="small">※ 신고기한: 사망한 달의 말일(8.31.)부터 6개월·9개월. 분할기한: 신고기한 다음 날부터 9개월이 되는 날. 기한이 공휴일·토요일이면 다음 날로 늦춰집니다.</p>

<h2>4. 이런 점을 꼭 확인하세요</h2>
<ul>
<li>해외 거주 상속인이 있다면 <b>출입국 기록, 해외 재직·거주 증빙</b>을 미리 모아 두세요. 생활 근거가 국내로 판단되면 6개월이 적용됩니다.</li>
<li>기한이 늘어나도 <b>신고세액공제(3%)</b>는 기한 안에 신고해야 받습니다. 늦으면 가산세가 붙습니다(<a href="/column/53-inheritance-tax-late-filing.html">칼럼 53</a>).</li>
<li>돌아가신 분이 비거주자였다면 공제 범위가 크게 다릅니다(<a href="/column/89-nonresident-inheritance-tax.html">칼럼 89</a>).</li>
<li>기한이 애매하면 <b>6개월 안에 신고</b>해 두는 것이 가장 안전합니다.</li>
</ul>

<h2>5. 챙겨 두실 것</h2>
<ul class="check">
<li>☐ 가족관계증명서, 상속인별 주민등록표</li>
<li>☐ 해외 상속인의 출입국사실증명</li>
<li>☐ 해외 재직증명·거주(비자) 서류</li>
<li>☐ 배우자 분할 협의서·등기 일정</li>
</ul>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>출입국사실증명</td><td>국내 체류 일수</td></tr>
<tr><td>해외 거주 증빙</td><td>생활 근거</td></tr>
<tr><td>상속재산 목록</td><td>분할·배우자공제</td></tr>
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
<div class="cv-txt"><div class="kick">해외 사는 상속인이 있다면</div><div class="t">신고기한<br>9개월이에요</div><div class="series">상속세 절세 series {SERIES}편</div></div>
{FT(1, False)}</div>""",
f"""<div class="c dk bg-mint">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#11684a">고객님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:840px"><div class="who">최○○ 님</div><div class="say">동생만 중국에서<br>일하며 살아요.<br><span class="mk">6개월 안에 신고?</span></div></div>
<div class="bub r" style="right:60px;top:690px;width:680px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">한 명만 해외여도<br><span class="hl">9개월이에요</span></div></div>
<img class="ch" src="ch/smile-thumb.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#11684a">퀴즈로 확인 →</div>
{FT(2, False)}</div>""",
f"""<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:56px;font-weight:900;line-height:1.3;letter-spacing:-2px">상속인 <span style="background:linear-gradient(transparent 60%,#fff 60%)">전원</span>이<br>해외에 살아야<br>9개월이다?</div>
<div class="ox x" style="left:60px;top:640px"></div>
<img class="ch" src="ch/wink-none.svg" style="left:470px;top:620px;width:460px">
<div class="note" style="top:1020px">정답은 <b class="hl" style="font-weight:900">X</b>! 해외 상속인이<br><b style="font-weight:900">한 명만 있어도 돼요</b></div>
{FT(3, True, '기본통칙 67-0…1, 사전-2026-법규재산-0134')}</div>""",
f"""<div class="c bg-navy">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">외국 주소, 이렇게 봐요</div><div class="h1" style="margin-top:8px">주민등록만 보지 않아요</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#2fa36b">①</div><div class="tx">생계를 같이하는<br>가족이 어디에?</div></div>
 <div class="row"><div class="ic" style="background:#e08a1e">②</div><div class="tx">직업·자산은<br>어디에?</div></div>
 <div class="row"><div class="ic" style="background:#3a6fd8">③</div><div class="tx">생활관계의<br>객관적 사실로 판단</div></div>
</div>
{FT(4, True, '사전-2026-법규재산-1555')}</div>""",
f"""<div class="c bg-forest">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="font-size:34px;color:#fff3b0">상속세 기한</div><div class="h1" style="margin-top:8px">숫자로 기억</div></div>
<div class="tiles" style="top:390px">
 <div class="tile t-blue"><div class="who">국내만</div><div class="amt">6개월</div></div>
 <div class="tile t-green"><div class="who">해외 상속인</div><div class="amt">9개월</div></div>
 <div class="tile t-orange"><div class="who">배우자 분할</div><div class="amt" style="font-size:46px">+9개월</div></div>
 <div class="tile t-violet"><div class="who">신고세액공제</div><div class="amt">3%</div></div>
</div>
<div class="abs" style="left:60px;right:60px;top:1060px;font-size:32px;font-weight:800;color:#fff">사망한 달의 말일부터 세요</div>
{FT(5, True, '상증법 제67조·제19조')}</div>""",
f"""<div class="c dk bg-sky">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#1b5fa8">2026년 8월 사망 예시</div><div class="h1" style="font-size:62px;margin-top:6px">신고기한은?</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>국내만(실제 3.2.)</small><b style="font-size:50px">2027.2.28.</b></div><div class="op">→</div><div class="bx"><small>해외 상속인</small><b style="font-size:50px">2027.5.31.</b></div></div>
<div class="total" style="top:610px"><small>배우자상속재산분할기한</small><b>2028.2.29.</b><span>신고기한 다음 날부터 9개월</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e">해외 거주 증빙<br><b style="color:#e0463c">미리 챙기세요!</b></div>
{FT(6, True, '상증법 제67조④·제19조②')}</div>""",
CTA('해외 사는 가족이 있으시다면,', '<span class="hl">신고기한</span>부터 확인해요!', '2027.01.01').replace('2026 Ver.', '2027 Ver.'),
]
