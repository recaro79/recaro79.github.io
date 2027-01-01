import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]
CTA = runpy.run_path(os.path.join(_D, 'cta.py'))['CTA']

NUM = 466
SERIES = '67'
SLUG = 'co-inherited-house-minority-share-sale-temporary-two-house'
CAT = '양도소득세'
DATE = '2027-01-01'
TITLE = '형제와 나눠 상속받은 집의 "작은 지분"을 파실 때 — 소수지분도 그 지분을 팔 때는 주택이라 내 집이 따로 있으면 일시적 2주택 기한 안에 팔아야 비과세, 다주택 중과는 적용되지 않습니다'
DESC = '공동상속주택 소수지분은 다른 주택을 팔 때 주택 수에서 빠지지만(소득세법 시행령 제155조③), 소수지분 자체를 팔 때는 다른 주택과 함께 2주택이 됩니다. 이 경우 요건을 갖추면 일시적 2주택 특례(시행령 제155조①)를 적용받을 수 있으나(국세청 사전-2021-법규재산-1175), 신규 주택 취득일부터 3년이 지나 양도하면 적용되지 않습니다(사전-2026-법규재산-1234). 소수지분 양도에는 다주택 중과세율(소득세법 제104조⑦)이 적용되지 않고, 1세대1주택이 아니면 장기보유특별공제 표1을 적용합니다. 2027-01-01 현행 법령 기준.'
OGDESC = '소득세법 시행령 제155조①③·제156조①·제159조의4, 소득세법 제95조②·제104조⑦, 국세청 사전-2021-법규재산-1175·사전-2026-법규재산-1234'
TAGS = ['양도소득세', '공동상속주택', '소수지분', '일시적2주택', '상속주택', '부산세무사']
ALTS = ['공동상속주택 소수지분 양도 (표지)', '소수지분 양도 문의 (상담 질문)', '소수지분은 늘 주택 수 제외 O·X 퀴즈', '언제 주택 수에 들어가나 (목록)', '소수지분 양도 핵심 숫자 (숫자 타일)', '기한 안·밖 세액 비교 (계산 예시)', '공동상속주택 (상담 안내)']

BODY = """<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
부모님 집을 형제가 지분으로 나눠 상속받으면, 지분이 가장 크지 않은 분(소수지분자)은 <b>내 집을 팔 때</b> 그 상속 지분을 주택 수에서 빼 줍니다. 그런데 반대로 <b>그 상속 지분을 파실 때</b>는 이야기가 달라집니다. 2026년 11월에 나온 국세청 사전답변까지 반영해 정리해 드립니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li>공동상속주택 소수지분이 주택 수에서 빠지는 것은 <b>"다른 주택"을 팔 때</b>뿐입니다(소득세법 시행령 제155조③). 소수지분 <b>자체를 팔 때</b>는 내 집과 함께 2주택이 됩니다.</li><li>이때도 요건을 갖추면 <b>일시적 2주택 특례</b>로 비과세를 받을 수 있지만(국세청 사전-2021-법규재산-1175), 내 집을 산 날부터 <b>3년</b>이 지나 팔면 적용되지 않습니다(사전-2026-법규재산-1234).</li><li>소수지분 양도에는 <b>다주택 중과세율이 적용되지 않으며</b>, 1세대1주택이 아니면 장기보유특별공제는 <b>표1(최대 30%)</b>을 적용합니다.</li></ol>
<div class="small" style="margin-top:8px">(소득세법 제95조·제104조, 시행령 제155조·제156조·제159조의4 / 2027-01-01 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"아버지 집을 형이 6, 제가 4 지분으로 상속받았습니다. 제 집은 2024년에 따로 샀고요. 소수지분은 주택 수에 안 들어간다던데, 상속 지분을 지금 팔아도 세금이 없겠죠?"</div>

<h2>1. 법은 이렇게 정하고 있습니다</h2>
<div class="tbl"><table>
<tr><th>조문</th><th>내용</th></tr>
<tr><td>소득세법 시행령 제155조③</td><td>공동상속주택 <b>외의 다른 주택을 양도할 때</b> 공동상속주택은 그 거주자의 주택으로 보지 않음. 다만 <b>상속지분이 가장 큰 상속인</b>은 제외(가장 큰 사람이 2명 이상이면 ① 그 주택에 거주하는 사람 ② 최연장자 순)</td></tr>
<tr><td>소득세법 시행령 제155조①</td><td>종전 주택 취득 후 <b>1년 이상 지나</b> 신규 주택을 취득하고, 신규 주택 취득일부터 <b>3년</b>(종전·신규 주택 모두 조정대상지역이면 <b>2년</b>) 안에 종전 주택을 양도하면 1세대1주택으로 봄</td></tr>
<tr><td>소득세법 시행령 제156조①</td><td>주택의 일부가 다른 사람 소유이면 <b>주택 전체 실지거래가액</b>을 기준으로 12억 원 초과(고가주택) 여부 판단</td></tr>
<tr><td>소득세법 시행령 제159조의4</td><td>장기보유특별공제 표2(최대 80%)는 양도일 현재 1세대1주택(특례 포함)이고 거주 2년 이상인 경우. 공동상속주택의 거주기간은 <b>그 집에 거주한 공동상속인 중 가장 오래 거주한 사람</b>의 기간으로 판단(2024.2.29. 이후 양도분)</td></tr>
</table></div>
<p class="small">※ 조정대상지역 2년 기한은 2026.8.4. 이후 조정대상지역 신규 주택을 취득하고 2026.10.1. 이후 종전 주택을 양도하는 경우부터 적용됩니다(대통령령 제36737호 부칙 제2조).</p>

<h2>2. 국세청은 이렇게 봅니다</h2>
<div class="tbl"><table>
<tr><th>해석</th><th>내용</th></tr>
<tr><td>사전-2021-법규재산-1175<br>(2023.2.20.)</td><td>공동상속주택 소수지분을 양도하는 경우에도 일시적 2주택 특례 요건을 갖추어 양도하면 <b>특례를 적용받을 수 있음</b>. 소수지분 양도에는 소득세법 제104조⑦의 <b>중과세율이 적용되지 않음</b></td></tr>
<tr><td>사전-2026-법규재산-1234<br>(2026.11.16.)</td><td>2017년에 다른 주택(B)을 취득한 소수지분자가 2026년에 공동상속주택 소수지분을 양도한 사안 — B주택 취득일부터 <b>3년이 지나</b> 양도하면 일시적 2주택 특례를 <b>적용받을 수 없음</b>. 중과세율은 적용되지 않으며, 1세대1주택이 아니면 장기보유특별공제 <b>표1</b> 적용</td></tr>
</table></div>

<h2>3. 가상 사례로 보면</h2>
<p>2014년 3월 아버지 사망으로 A주택(현재 시세 10억 원)을 형 6/10, 본인 4/10으로 상속. 본인 지분의 상속 당시 평가액 1억 2천만 원, 양도가액 4억 원. 본인은 2024년 6월 비조정대상지역에 B주택을 취득했습니다.</p>
<div class="tbl"><table>
<tr><th>구분</th><th>2027년 5월 양도<br>(B 취득 후 3년 안)</th><th>2027년 8월 양도<br>(3년 지남)</th></tr>
<tr><td>적용</td><td>일시적 2주택 특례 → 비과세<br>(주택 전체 10억 원 ≤ 12억 원)</td><td>특례 X → 과세(중과는 없음)</td></tr>
<tr><td>양도차익</td><td rowspan="5" style="vertical-align:middle;text-align:center"><b>0원</b></td><td>2억 8,000만 원</td></tr>
<tr><td>장기보유특별공제(표1, 13년 26%)</td><td>7,280만 원</td></tr>
<tr><td>과세표준(기본공제 250만 원 차감)</td><td>2억 470만 원</td></tr>
<tr><td>양도소득세</td><td>5,784만 6천 원</td></tr>
<tr><td><b>지방소득세 포함</b></td><td><b>6,363만 600원</b></td></tr>
</table></div>
<p>석 달 차이로 <b>약 6,363만 원</b>이 갈립니다.</p>
<p class="small">※ 가상 사례입니다. 1세대1주택 보유기간·거주요건, 조정대상지역 여부, 다른 주택 보유 현황에 따라 결과가 달라집니다(세율: 소득세법 제55조①·제104조①, 장기보유특별공제: 제95조② 표1).</p>

<h2>4. 이런 점을 꼭 확인하세요</h2>
<ul>
<li>소수지분이 빠지는 것은 <b>내 집(일반주택)을 팔 때</b>입니다. 내 집을 먼저 팔면 상속 지분과 무관하게 1주택 비과세를 검토할 수 있습니다(<a href="/column/08-inherited-house-exemption.html">칼럼 08</a>).</li>
<li>상속 지분을 먼저 파실 계획이라면 <b>내 집 취득일부터 3년</b>(조정대상지역끼리는 2년) 안에 잔금까지 끝내야 합니다.</li>
<li>내가 <b>최대지분자</b>이거나, 지분이 같아 거주자·최연장자 순서로 소유자로 보는 경우에는 그 상속주택이 내 주택으로 계산됩니다.</li>
<li>12억 원 기준은 <b>내 지분 가격이 아니라 주택 전체 가격</b>입니다.</li>
</ul>

<h2>5. 챙겨 두실 것</h2>
<ul class="check">
<li>☐ 상속 등기(지분 비율), 상속개시일, 상속세 신고서의 평가액</li>
<li>☐ 내 집(B)의 취득일(잔금일·등기접수일 중 빠른 날)</li>
<li>☐ 공동상속인별 그 집 거주 기간(주민등록초본)</li>
<li>☐ 두 주택의 조정대상지역 여부</li>
</ul>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>등기사항증명서(두 주택)</td><td>지분 비율, 취득일</td></tr>
<tr><td>상속세 신고서·상속재산 평가서</td><td>취득가액(상속 당시 평가액)</td></tr>
<tr><td>매매계약서(예정)</td><td>양도 예정일, 전체 거래가액</td></tr>
</table></div>
""" + _CTA

BASIS = '2027.01.01 현행 법령 기준'
def HD(): return '<div class="ver">2027 Ver.</div><div class="brand"><img src="mark.png">세무법인 인성</div>'
def FT(n, basis=True, law=''): return (f'<div class="basis">{law + " · " if law else ""}{BASIS}</div>' if basis else '') + f'<div class="pg">{n} / 7</div>'

CARDS = [
f"""<div class="c bg-night">{HD()}
<div class="bokeh" style="left:90px;top:220px;width:120px;height:120px;background:#ffe3b0;opacity:.25"></div>
<div class="bokeh" style="left:860px;top:260px;width:90px;height:90px;background:#f2c4d9;opacity:.3"></div>
<div class="cv-glow"></div>
<img class="ch" src="ch/wow-doc.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">형제와 나눠 받은 상속 집</div><div class="t">작은 지분 팔 땐<br>3년 기한 챙기세요</div><div class="series">양도세 절세 series {SERIES}편</div></div>
{FT(1, False)}</div>""",
f"""<div class="c dk bg-mint">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#11684a">고객님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:840px"><div class="who">최○○ 고객님</div><div class="say">상속 지분 4/10은<br>주택 수에 안 들어가니<br><span class="mk">팔아도 비과세죠?</span></div></div>
<div class="bub r" style="right:60px;top:690px;width:680px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">지분을 팔 땐<br><span class="hl">주택 수에 들어가요</span></div></div>
<img class="ch" src="ch/smile-thumb.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#11684a">퀴즈로 확인 →</div>
{FT(2, False)}</div>""",
f"""<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:58px;font-weight:900;line-height:1.3;letter-spacing:-2px">상속 소수지분은<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">언제나</span> 주택 수에서<br>빠진다?</div>
<div class="ox x" style="left:60px;top:640px"></div>
<img class="ch" src="ch/wink-none.svg" style="left:470px;top:620px;width:460px">
<div class="note" style="top:1020px">정답은 <b class="hl" style="font-weight:900">X</b>! 빠지는 건<br><b style="font-weight:900">다른 집을 팔 때</b>뿐이에요</div>
{FT(3, True, '소득세법 시행령 제155조③')}</div>""",
f"""<div class="c bg-navy">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">무엇을 파시나요?</div><div class="h1" style="margin-top:8px">답이 달라요</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#2fa36b">①</div><div class="tx">내 집을 판다<br><span style="color:#1f8a57">소수지분 주택 수 제외</span></div></div>
 <div class="row"><div class="ic" style="background:#e08a1e">②</div><div class="tx">상속 지분을 판다<br><span style="color:#b36b12">2주택 → 일시적 2주택</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">최대지분자라면<br><span style="color:#c0392b">늘 내 주택으로 계산</span></div></div>
</div>
{FT(4, True, '사전-2021-법규재산-1175')}</div>""",
f"""<div class="c bg-sunset">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="font-size:34px;color:#fff3b0">소수지분 양도 핵심</div><div class="h1" style="margin-top:8px">숫자로 기억하세요</div></div>
<div class="tiles" style="top:390px">
 <div class="tile t-blue"><div class="who">내 집 산 뒤</div><div class="amt" style="font-size:50px">3년 안</div></div>
 <div class="tile t-green"><div class="who">조정지역끼리</div><div class="amt" style="font-size:50px">2년 안</div></div>
 <div class="tile t-orange"><div class="who">다주택 중과</div><div class="amt" style="font-size:50px">적용 X</div></div>
 <div class="tile t-violet"><div class="who">12억 판단</div><div class="amt" style="font-size:50px">집 전체</div></div>
</div>
<div class="abs" style="left:60px;right:60px;top:1060px;font-size:32px;font-weight:800;color:#fff">3년 지나면 특례 X (2026.11. 국세청)</div>
{FT(5, True, '사전-2026-법규재산-1234, 시행령 제155조①·제156조①')}</div>""",
f"""<div class="c dk bg-sky">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#1b5fa8">지분 4억에 팔면 (가상·13년 보유)</div><div class="h1" style="font-size:62px;margin-top:6px">석 달 차이</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>3년 안</small><b style="font-size:54px">0원</b></div><div class="op">vs</div><div class="bx"><small>3년 지나</small><b style="font-size:50px">6,363만</b></div></div>
<div class="total" style="top:610px"><small>기한 넘기면 내는 세금</small><b>약 6,363만 원</b><span>지방소득세 포함 · 장특공제 표1 26%</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e">내 집 취득일부터<br><b style="color:#e0463c">3년 달력에 표시!</b></div>
{FT(6, True, '소득세법 제55조①·제95조②·제104조①')}</div>""",
CTA('상속 지분을 파신다면,', '<span class="hl">내 집 취득일</span>부터 확인해요!', '2027.01.01').replace('2026 Ver.', '2027 Ver.'),
]
