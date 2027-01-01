import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]
CTA = runpy.run_path(os.path.join(_D, 'cta.py'))['CTA']

NUM = 460
SLUG = 'three-houses-sale-order-temporary-two-house-exemption'
CAT = '양도소득세'
DATE = '2027-01-01'
TITLE = '집이 세 채라면 파는 순서가 세금을 바꿉니다 — 먼저 한 채를 팔아 정리한 뒤 남은 두 채가 일시적 2주택 요건(새 집을 1년 지나 취득, 정해진 기간 안에 종전 집 양도)을 갖추면 비과세가 가능합니다'
DESC = '1세대가 3주택을 소유한 상태에서 먼저 1주택을 양도한 후에 양도하는 두 번째 주택이 소득세법 시행령 제155조제1항의 일시적 2주택 요건을 충족하면 1세대1주택으로 보아 비과세 규정을 적용합니다(국세청 서면-2020-부동산-2021, 서면-2016-부동산-5402). 일시적 2주택 특례는 양도 당시를 기준으로 판단합니다. 종전 주택 취득일부터 1년 이상 지난 뒤 신규 주택을 취득하고, 신규 주택 취득일부터 3년(조정대상지역 종전 주택이 있는 상태에서 조정대상지역 신규 주택을 취득한 경우 2년) 이내에 종전 주택을 양도해야 합니다. 2027-01-01 현행 법령 기준.'
OGDESC = '소득세법 제89조①3호, 시행령 제154조①⑤·제155조①, 국세청 서면-2020-부동산-2021, 서면-2016-부동산-5402'
TAGS = ['양도소득세', '일시적2주택', '3주택', '비과세', '양도순서', '부산세무사']
ALTS = ['3주택 양도 순서 (표지)', '3주택 양도 순서 (상담 질문)', '비과세 판단 순서 (목록)', '먼저 한 채 양도 O·X 퀴즈', '일시적 2주택 요건 (숫자 타일)', '비과세 효과 예시', '3주택 양도 순서 (상담 안내)']

BODY = """<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
집이 세 채인 분들은 "어차피 다주택자라 비과세는 안 된다"고 생각하시기 쉽습니다. 그런데 <b>한 채를 먼저 정리</b>하고 나면, 남은 두 채는 <b>일시적 2주택</b>으로 보아 비과세를 받을 수 있는 경우가 있습니다. 국세청은 비과세를 <b>양도하는 그때</b>를 기준으로 판단하기 때문입니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li>3주택 중 <b>1주택을 먼저 판 뒤</b> 두 번째로 파는 주택이 <b>일시적 2주택 요건</b>을 갖추면 1세대1주택 비과세를 적용합니다(서면-2020-부동산-2021).</li><li>일시적 2주택 특례는 <b>양도 당시를 기준</b>으로 판단합니다(서면-2016-부동산-5402).</li><li>요건: 종전 집을 산 날부터 <b>1년 이상 지나</b> 새 집을 사고, 새 집을 산 날부터 <b>3년</b>(조정대상지역 종전 집이 있는 상태에서 조정대상지역 새 집을 산 경우 <b>2년</b>) 안에 종전 집을 팔아야 합니다(시행령 제155조①).</li></ol>
<div class="small" style="margin-top:8px">(소득세법 제89조①3호, 시행령 제154조·제155조① / 2027-01-01 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"2015년에 산 A아파트, 2020년에 산 B오피스텔(주거용), 작년에 산 C아파트가 있습니다. A는 오래 살아서 비과세를 받고 싶은데 방법이 있을까요?"</div>

<h2>1. 국세청은 이렇게 봅니다</h2>
<div class="tbl"><table>
<tr><th>해석</th><th>내용</th></tr>
<tr><td>서면-2016-부동산-5402<br>(2016.11.9.)</td><td>① 일시적 1세대2주택 비과세 특례는 <b>양도 당시를 기준</b>으로 적용. ② 1세대가 3주택을 소유한 상태에서 <b>먼저 1주택을 양도한 후</b>에 양도하는 두 번째 주택이 시행령 제155조①의 요건을 충족하면 1세대1주택으로 보아 비과세 적용</td></tr>
<tr><td>서면-2020-부동산-2021<br>(2020.6.25.)</td><td>위 해석을 참고하도록 회신</td></tr>
</table></div>

<h2>2. 일시적 2주택 요건 (시행령 제155조①)</h2>
<div class="tbl"><table>
<tr><th>요건</th><th>내용</th></tr>
<tr><td>취득 간격</td><td>종전 주택을 취득한 날부터 <b>1년 이상</b> 지난 뒤 신규 주택 취득</td></tr>
<tr><td>처분 기한</td><td>신규 주택 취득일부터 <b>3년</b> 이내 종전 주택 양도. 다만 신규 주택 취득일 현재 종전 주택이 조정대상지역에 있고 조정대상지역 신규 주택을 취득한 경우는 <b>2년</b>(공고일 이전 취득·계약 등은 제외)</td></tr>
<tr><td>종전 주택 요건</td><td>2년 이상 보유(취득 당시 조정대상지역이면 2년 거주 포함) 등 1세대1주택 요건. 보유기간은 그 주택의 <b>취득일부터</b> 계산(시행령 제154조⑤, 법 제95조④)</td></tr>
</table></div>

<h2>3. 가상 사례로 보면</h2>
<p>위 질문처럼 A(2015년 취득, 오래 거주), B(2020년), C(2026년 3월, 비조정대상지역) 세 채가 있는 경우입니다.</p>
<div class="tbl"><table>
<tr><th>순서</th><th>양도</th><th>결과</th></tr>
<tr><td>① 먼저</td><td><b>B</b> 양도</td><td>3주택 상태이므로 <b>과세</b>(조정대상지역이면 중과 여부도 확인)</td></tr>
<tr><td>② 그다음</td><td><b>A</b> 양도(C 취득일부터 3년 안, 2029년 3월 전)</td><td>A와 C가 일시적 2주택 → <b>A 비과세</b>(12억 원 이하분)</td></tr>
</table></div>
<p>A의 양도차익이 <b>4억 원</b>(10년 이상 보유)이라면, 과세될 경우 일반 장기보유특별공제 20%만 적용해도 산출세액이 약 <b>1억 106만 원</b>이지만 비과세가 되면 <b>0원</b>입니다(지방소득세 제외).</p>
<p class="small">※ python으로 계산한 가상 사례입니다. 양도가액이 12억 원을 넘으면 넘는 부분은 과세되고, 1세대1주택 장기보유특별공제(보유·거주) 등 실제 계산은 달라집니다. B를 팔 때의 세금과 A 비과세 효과를 함께 비교해 순서를 정하세요.</p>

<h2>4. 이런 점을 꼭 확인하세요</h2>
<ul>
<li>주거용 오피스텔, 상속주택, 분양권·조합원입주권도 주택 수 판단에 영향을 줄 수 있습니다.</li>
<li>C를 A 취득 후 <b>1년이 지나기 전</b>에 샀다면 일시적 2주택 요건을 갖추지 못합니다.</li>
<li>같은 해에 두 채를 팔면 과세되는 양도소득이 합산되어 세율이 올라갈 수 있습니다(<a href="/column/455-two-property-sales-same-year-aggregated-progressive-rate.html">칼럼 455</a>). 일시적 2주택 기본 내용은 <a href="/column/04-temporary-two-house.html">칼럼 04</a>를 참고하세요.</li>
</ul>

<h2>5. 챙겨 두실 것</h2>
<ul class="check">
<li>☐ 세 채 모두의 <b>취득일(잔금일·등기일)</b></li>
<li>☐ 각 주택의 취득 당시 <b>조정대상지역 여부</b></li>
<li>☐ 종전 주택의 <b>거주 기간</b>(주민등록)</li>
<li>☐ 세대원 전체의 주택·분양권·입주권 보유 현황</li>
</ul>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>등기부등본 3건</td><td>취득일·취득 순서</td></tr>
<tr><td>매매 예정가</td><td>12억 원 초과 여부·세액 비교</td></tr>
<tr><td>주민등록초본</td><td>거주 요건</td></tr>
</table></div>
""" + _CTA

BASIS = '2027.01.01 현행 법령 기준'
def HD(): return '<div class="ver">2027 Ver.</div><div class="brand"><img src="mark.png">세무법인 인성</div>'
def FT(n, basis=True, law=''): return (f'<div class="basis">{law + " · " if law else ""}{BASIS}</div>' if basis else '') + f'<div class="pg">{n} / 7</div>'

CARDS = [
f"""<div class="c bg-forest">{HD()}
<div class="bokeh" style="left:90px;top:220px;width:120px;height:120px;background:#ffe3b0;opacity:.25"></div>
<div class="bokeh" style="left:860px;top:260px;width:90px;height:90px;background:#d9f2c4;opacity:.3"></div>
<div class="cv-glow"></div>
<img class="ch" src="ch/smile-doc.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">집이 세 채라면</div><div class="t">파는 순서가<br>세금을 바꿔요</div><div class="series">양도세 절세 series 64편</div></div>
{FT(1, False)}</div>""",
f"""<div class="c dk bg-cream">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#a0522d">고객님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:840px"><div class="who">문○○ 고객님</div><div class="say">집이 세 채인데<br>오래 산 A는 비과세로<br><span class="mk">팔 수 없을까요?</span></div></div>
<div class="bub r" style="right:60px;top:690px;width:680px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">한 채 먼저 정리하면<br><span class="hl">가능할 수 있어요</span></div></div>
<img class="ch" src="ch/smile-thumb.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#a0522d">순서 보기 →</div>
{FT(2, False)}</div>""",
f"""<div class="c bg-navy">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">3주택 비과세 전략</div><div class="h1" style="margin-top:8px">이 순서로</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#e0463c">①</div><div class="tx">한 채 먼저 양도<br><span style="color:#c0392b">이 집은 과세</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">남은 두 채<br><span style="color:#1b5fa8">일시적 2주택 확인</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">③</div><div class="tx">기한 안에 종전 집 양도<br><span style="color:#1f8a57">비과세 가능</span></div></div>
</div>
{FT(3, True, '국세청 서면-2016-부동산-5402')}</div>""",
f"""<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:58px;font-weight:900;line-height:1.3;letter-spacing:-2px">3주택자였다면<br>나중에 두 채가 돼도<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">비과세는 불가?</span></div>
<div class="ox x" style="left:60px;top:640px"></div>
<img class="ch" src="ch/wow-none.svg" style="left:470px;top:620px;width:460px">
<div class="note" style="top:1020px">정답은 <b class="hl" style="font-weight:900">X</b>! 비과세는<br><b style="font-weight:900">양도 당시 기준</b>으로 판단해요</div>
{FT(4, True, '국세청 서면-2020-부동산-2021')}</div>""",
f"""<div class="c bg-sunset">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:34px">일시적 2주택 요건</div><div class="h1" style="margin-top:8px">숫자로 확인</div></div>
<div class="tiles" style="top:390px">
 <div class="tile t-blue"><div class="who">새 집 취득 간격</div><div class="amt" style="font-size:54px">1년 이상</div></div>
 <div class="tile t-green"><div class="who">종전 집 양도 기한</div><div class="amt" style="font-size:54px">3년</div></div>
 <div class="tile t-red"><div class="who">조정→조정</div><div class="amt" style="font-size:54px">2년</div></div>
 <div class="tile t-blue"><div class="who">비과세 한도</div><div class="amt" style="font-size:54px">12억</div></div>
</div>
<div class="abs" style="left:60px;right:60px;top:1060px;font-size:32px;font-weight:800;color:#fff">기한은 새 집 취득일부터 계산</div>
{FT(5, True, '소득세법 시행령 제155조①')}</div>""",
f"""<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">A 양도차익 4억, 10년 보유 (가상)</div><div class="h1" style="font-size:62px;margin-top:6px">순서만 바꾸면</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>과세될 때</small><b style="font-size:50px">1억 106만</b></div><div class="op">→</div><div class="bx"><small>비과세</small><b style="font-size:54px">0원</b></div></div>
<div class="total" style="top:610px"><small>A 양도세 차이(예시)</small><b>약 1억 원</b><span>먼저 판 B의 세금과 함께 비교</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e">팔기 전에<br><b style="color:#e0463c">순서부터 상담</b></div>
{FT(6, True, '소득세법 제55조①, 제95조②')}</div>""",
CTA('집이 여러 채라면,', '<span class="hl">파는 순서</span>부터 상담하세요!', '2027.01.01').replace('2026 Ver.', '2027 Ver.'),
]
