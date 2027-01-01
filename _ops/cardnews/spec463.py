import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]
CTA = runpy.run_path(os.path.join(_D, 'cta.py'))['CTA']

NUM = 463
SERIES = '65'
SLUG = 'population-decline-area-presale-right-not-second-home-special'
CAT = '양도소득세'
DATE = '2027-01-01'
TITLE = '지방 인구감소지역 아파트 "분양권"을 사셨다면 — 세컨드홈 특례는 주택을 취득한 경우만 적용돼 분양권으로는 기존 집 비과세를 받을 수 없습니다, 대신 일시적 1주택·1분양권 특례 기한을 챙기세요'
DESC = '1주택 1세대가 인구감소지역 등 주택 1채를 취득한 후 종전 주택을 양도하면 그 주택을 소유주택이 아닌 것으로 보는 특례(조세특례제한법 제71조의2①)는 "주택"을 취득한 경우에 적용되므로, 인구감소지역 소재 분양권을 취득한 후 종전 주택을 양도하는 경우에는 적용되지 않습니다(국세청 서면-2025-법규재산-2857, 사전-2026-법규재산-0596). 이때는 종전주택 취득 1년 후 분양권을 취득하고 3년 안에 종전주택을 양도하는 등 일시적 1주택·1분양권 특례(소득세법 시행령 제156조의3②③)를 검토해야 합니다. 2027-01-01 현행 법령 기준.'
OGDESC = '조세특례제한법 제71조의2①, 시행령 제68조의2①, 소득세법 제89조②, 시행령 제156조의3②③, 국세청 서면-2025-법규재산-2857·사전-2026-법규재산-0596'
TAGS = ['양도소득세', '인구감소지역', '세컨드홈', '분양권', '1세대1주택', '부산세무사']
ALTS = ['인구감소지역 분양권 (표지)', '분양권 세컨드홈 문의 (상담 질문)', '분양권은 특례 대상 O·X 퀴즈', '특례 비교 (목록)', '일시적 1주택·1분양권 기한 (숫자 타일)', '비과세 놓치면 세금 (계산 예시)', '인구감소지역 분양권 (상담 안내)']

BODY = """<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
지방 인구감소지역에 집을 한 채 더 사도 기존 집을 팔 때 1세대1주택 비과세를 받을 수 있는 이른바 <b>"세컨드홈 특례"</b>가 있습니다. 그런데 이 특례는 <b>주택을 산 경우</b>에 적용되고, 인구감소지역의 <b>아파트 분양권</b>을 산 경우에는 적용되지 않는다는 국세청 해석이 2026년에 잇따라 나왔습니다. 분양권을 사신 분이 챙기셔야 할 점을 정리해 드립니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li>세컨드홈 특례는 1주택 세대가 인구감소지역 등의 <b>"주택" 1채를 취득</b>한 뒤 기존 집을 팔 때 그 주택을 없는 것으로 봐 주는 제도입니다(조세특례제한법 제71조의2①).</li><li>인구감소지역의 <b>분양권</b>을 취득한 뒤 기존 집을 파는 경우에는 이 특례를 <b>적용하지 않습니다</b>(국세청 서면-2025-법규재산-2857, 사전-2026-법규재산-0596).</li><li>이때는 <b>일시적 1주택·1분양권 특례</b>로 비과세를 받아야 합니다. 기존 집을 산 지 <b>1년 지나</b> 분양권을 사고, 분양권 취득일부터 <b>3년 안</b>에 기존 집을 파는 것이 기본입니다(소득세법 시행령 제156조의3②).</li></ol>
<div class="small" style="margin-top:8px">(조세특례제한법 제71조의2, 시행령 제68조의2, 소득세법 제89조②, 시행령 제156조의3 / 2027-01-01 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"살던 집 한 채가 있고, 작년에 고향 군 지역(인구감소지역)에 새 아파트 분양권을 샀습니다. 세컨드홈 특례가 있으니 지금 사는 집을 팔아도 비과세 되는 거죠?"</div>

<h2>1. 법은 이렇게 정하고 있습니다</h2>
<div class="tbl"><table>
<tr><th>조문</th><th>내용</th></tr>
<tr><td>조세특례제한법 제71조의2①</td><td>주택·조합원입주권·분양권 중 1개를 가진 1세대가 <b>2024.1.4.~2029.12.31.</b>에 인구감소지역 등에 있는 <b>주택 1채를 취득</b>한 후 그 전부터 가진 주택 등을 양도하면, 그 인구감소지역등주택을 <b>소유주택이 아닌 것으로 보아</b> 1세대1주택 비과세 판정</td></tr>
<tr><td>조세특례제한법 시행령 제68조의2①</td><td>대상 주택: 취득 당시 인구감소지역(수도권은 접경지역만, 광역시는 군 지역만 해당, 기존 주택과 같은 시·군·구는 제외) 또는 수도권 밖 인구감소관심지역에 있고, 기준시가가 <b>9억 원</b>(수도권 인구감소지역·인구감소관심지역은 <b>4억 원</b>) 이하</td></tr>
<tr><td>소득세법 제89조②</td><td>주택과 <b>분양권을 함께 보유</b>하다가 주택을 양도하면 원칙적으로 1세대1주택 비과세를 적용하지 않음(대통령령으로 정하는 경우 제외)</td></tr>
<tr><td>소득세법 시행령 제156조의3②</td><td>종전주택을 취득하고 <b>1년 이상 지난 후</b> 분양권을 취득하고, 분양권 취득일부터 <b>3년 이내</b>에 종전주택을 양도하면 1세대1주택으로 봄</td></tr>
<tr><td>소득세법 시행령 제156조의3③</td><td>3년이 지났더라도 ① 분양주택 완성 후 <b>3년 이내</b>에 세대 전원이 이사해 <b>1년 이상 계속 거주</b>하고 ② 완성 전 또는 완성 후 3년 이내에 종전주택을 양도하면 1세대1주택으로 봄</td></tr>
</table></div>

<h2>2. 국세청은 이렇게 봅니다</h2>
<div class="tbl"><table>
<tr><th>해석</th><th>내용</th></tr>
<tr><td>서면-2025-법규재산-2857<br>(2026.6.18.)</td><td>1주택(A)을 보유한 1세대가 2024.1.4.~2026.12.31. 중 인구감소지역 소재 <b>분양권(B) 1개를 취득</b>한 후 B분양권 취득 전부터 보유한 <b>A주택을 양도</b>하는 경우 조특법 제71조의2① 특례를 <b>적용하지 않음</b></td></tr>
<tr><td>사전-2026-법규재산-0596<br>(2026.6.25.)</td><td>같은 사실관계의 사전답변 신청에 대해 위 해석을 참조하도록 회신</td></tr>
</table></div>

<h2>3. 가상 사례로 보면</h2>
<div class="tbl"><table>
<tr><th>상황</th><th>결과</th></tr>
<tr><td>기존 집(2019년 취득)을 가진 채 2025.3.에 인구감소지역 분양권 취득 → <b>2028.2.</b>에 기존 집 양도</td><td>세컨드홈 특례 X, <b>일시적 1주택·1분양권 특례 O</b>(분양권 취득 후 3년 안) → 비과세(12억 원 이하)</td></tr>
<tr><td>같은 상황에서 <b>2028.5.</b>에 양도, 분양주택으로 이사 계획 없음</td><td>3년 경과, ③ 요건도 못 갖추면 <b>과세</b></td></tr>
</table></div>
<p>두 번째 경우 장기보유특별공제를 뺀 양도소득금액이 1억 원이라면 양도소득세는 (1억 − 기본공제 250만) × 누진세율 = <b>1,868만 5천 원</b>, 지방소득세를 더하면 <b>약 2,055만 원</b>입니다. 기한 하나 차이로 비과세가 과세로 바뀝니다.</p>
<p class="small">※ 가상 사례입니다. 분양권이 완공되어 주택이 된 뒤의 적용 여부, 조정대상지역 거주요건 등은 사실관계에 따라 따로 검토해야 합니다.</p>

<h2>4. 이런 점을 꼭 확인하세요</h2>
<ul>
<li>분양권은 <b>2021.1.1. 이후 취득분부터</b> 주택 수에 포함되어 기존 집 비과세에 영향을 줍니다.</li>
<li>일시적 1주택·1분양권 특례는 <b>종전주택 취득 후 1년이 지나</b> 분양권을 사야 합니다. 집을 사고 1년 안에 분양권을 사셨다면 먼저 상담받으세요.</li>
<li>세컨드홈 특례를 받으시려면 인구감소지역의 <b>"주택"</b>을 사야 하고 가격(기준시가)·지역 요건을 갖추어야 합니다(<a href="/column/315-population-decline-area-second-home-special.html">칼럼 315</a>, 기한 연장은 <a href="/column/330-second-home-special-extended-2029.html">칼럼 330</a>).</li>
<li>분양권과 주택 관련 일반 규정은 <a href="/column/106-presale-right-one-house-exemption.html">칼럼 106</a>을 참고하세요.</li>
</ul>

<h2>5. 챙겨 두실 것</h2>
<ul class="check">
<li>☐ 기존 집 취득일(등기), 분양권 <b>취득일</b>(계약일 또는 전매 취득일)</li>
<li>☐ 분양 아파트 <b>완공 예정일</b>(3년 기한 계산)</li>
<li>☐ 분양 주택 소재지가 인구감소지역인지 여부</li>
<li>☐ 양도 예정일과 잔금일</li>
</ul>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>분양 공급계약서</td><td>분양권 취득일, 완공 예정일</td></tr>
<tr><td>기존 주택 등기사항증명서</td><td>취득일, 1년 경과 여부</td></tr>
<tr><td>세대원 주택 보유 현황</td><td>1세대 주택·분양권 수</td></tr>
</table></div>
""" + _CTA

BASIS = '2027.01.01 현행 법령 기준'
def HD(): return '<div class="ver">2027 Ver.</div><div class="brand"><img src="mark.png">세무법인 인성</div>'
def FT(n, basis=True, law=''): return (f'<div class="basis">{law + " · " if law else ""}{BASIS}</div>' if basis else '') + f'<div class="pg">{n} / 7</div>'

CARDS = [
f"""<div class="c bg-night">{HD()}
<div class="bokeh" style="left:90px;top:220px;width:120px;height:120px;background:#ffe3b0;opacity:.25"></div>
<div class="bokeh" style="left:860px;top:260px;width:90px;height:90px;background:#d9f2c4;opacity:.3"></div>
<div class="cv-glow"></div>
<img class="ch" src="ch/wow-doc.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">인구감소지역 분양권</div><div class="t">세컨드홈 특례,<br>분양권은 안 돼요</div><div class="series">양도세 절세 series {SERIES}편</div></div>
{FT(1, False)}</div>""",
f"""<div class="c dk bg-mint">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#11684a">고객님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:840px"><div class="who">조○○ 고객님</div><div class="say">고향 군에 분양권을 샀어요.<br>세컨드홈 특례로<br><span class="mk">집 팔면 비과세죠?</span></div></div>
<div class="bub r" style="right:60px;top:690px;width:680px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">분양권은 특례 X!<br><span class="hl">3년 기한</span>을 챙기세요</div></div>
<img class="ch" src="ch/smile-thumb.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#11684a">퀴즈로 확인 →</div>
{FT(2, False)}</div>""",
f"""<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:58px;font-weight:900;line-height:1.3;letter-spacing:-2px">인구감소지역 분양권도<br>세컨드홈 특례로<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">없는 셈 쳐 준다?</span></div>
<div class="ox x" style="left:60px;top:640px"></div>
<img class="ch" src="ch/wink-none.svg" style="left:470px;top:620px;width:460px">
<div class="note" style="top:1020px">정답은 <b class="hl" style="font-weight:900">X</b>! 특례는<br><b style="font-weight:900">주택을 취득한 경우만</b>이에요</div>
{FT(3, True, '국세청 서면-2025-법규재산-2857')}</div>""",
f"""<div class="c bg-navy">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">무엇을 사셨나요?</div><div class="h1" style="margin-top:8px">적용 특례가 달라요</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#2fa36b">①</div><div class="tx">인구감소지역 주택<br><span style="color:#1f8a57">세컨드홈 특례 검토</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">②</div><div class="tx">인구감소지역 분양권<br><span style="color:#c0392b">세컨드홈 특례 X</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">③</div><div class="tx">분양권이라면<br><span style="color:#1b5fa8">일시적 1주택·1분양권</span></div></div>
</div>
{FT(4, True, '조특법 제71조의2①, 소득세법 시행령 제156조의3')}</div>""",
f"""<div class="c bg-pink">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="font-size:34px;color:#fff3b0">일시적 1주택·1분양권 특례</div><div class="h1" style="margin-top:8px">기한을 지키세요</div></div>
<div class="tiles" style="top:390px">
 <div class="tile t-blue"><div class="who">기존 집 산 뒤</div><div class="amt" style="font-size:50px">1년 지나</div></div>
 <div class="tile t-green"><div class="who">분양권 취득 후</div><div class="amt" style="font-size:50px">3년 안 양도</div></div>
 <div class="tile t-orange"><div class="who">3년 지났다면</div><div class="amt" style="font-size:50px">완공 후 3년</div></div>
 <div class="tile t-violet"><div class="who">새 집 거주</div><div class="amt" style="font-size:50px">1년 이상</div></div>
</div>
<div class="abs" style="left:60px;right:60px;top:1060px;font-size:32px;font-weight:800;color:#fff">완공 후 3년 안 이사 + 그 안에 기존 집 양도</div>
{FT(5, True, '소득세법 시행령 제156조의3②③')}</div>""",
f"""<div class="c dk bg-sky">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#1b5fa8">기한을 놓쳐 과세되면 (가상)</div><div class="h1" style="font-size:62px;margin-top:6px">세금은?</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>양도소득금액</small><b style="font-size:54px">1억</b></div><div class="op">→</div><div class="bx"><small>지방세 포함</small><b style="font-size:50px">2,055만</b></div></div>
<div class="total" style="top:610px"><small>기한 안에 팔았다면</small><b>비과세 0원</b><span>12억 원 이하 1세대1주택 기준</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e">분양권 취득일부터<br><b style="color:#e0463c">3년 달력에 표시!</b></div>
{FT(6, True, '소득세법 제55조①·제104조①')}</div>""",
CTA('지방 분양권을 사셨다면,', '<span class="hl">매도 기한</span>부터 확인해요!', '2027.01.01').replace('2026 Ver.', '2027 Ver.'),
]
