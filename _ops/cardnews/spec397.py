import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]
CTA = runpy.run_path(os.path.join(_D, 'cta.py'))['CTA']

NUM = 397
SLUG = 'expropriation-replacement-acquisition-tax-exemption'
CAT = '취득세'
DATE = '2026-12-25'
TITLE = '땅·집·가게가 수용되고 1년 안에 대신할 부동산을 사신다면 — 보상금 범위까지 취득세 면제(농지는 2년), 보상금을 넘는 금액만 과세, 사업지구 밖에 살던 "부재 소유자"는 제외'
DESC = '지방세특례제한법 제73조에 따라 공익사업 등으로 부동산이 매수·수용·철거된 사람이 계약일 또는 사업인정 고시일 이후 대체할 부동산 계약을 하고, 보상금을 마지막으로 받은 날부터 1년(농지는 2년) 안에 정해진 지역에서 대체 부동산을 취득하면 취득세를 면제합니다. 새 부동산 가액이 종전 보상금보다 크면 초과액에만 과세하고, 사치성 재산이나 대통령령으로 정하는 부재부동산 소유자는 제외합니다. 이 면제는 최소납부세제(85% 감면 제한) 적용 대상이 아니고 농어촌특별세도 비과세입니다. 2026-12-25 현행 법령 기준.'
OGDESC = '지방세특례제한법 제73조·제177조의2, 시행령 제34조, 농어촌특별세법 제4조, 시행령 제4조'
TAGS = ['수용', '대체취득', '취득세면제', '보상금', '공익사업', '부산세무사']
ALTS = ['수용 대체취득 취득세 면제 (표지)', '수용 대체취득 취득세 면제 (상담 질문)', '수용 대체취득 취득세 면제 (요건)', '수용 대체취득 취득세 면제 (O·X 퀴즈)', '수용 대체취득 취득세 면제 (계산 예시)', '수용 대체취득 취득세 면제 (지역·제외)', '수용 대체취득 취득세 면제 (상담 안내)']

BODY = """<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
도로·공원·택지개발 같은 공익사업으로 땅이나 가게가 수용되면, 받은 보상금으로 <b>새 부동산을 사서 다시 자리를 잡으셔야</b> 합니다. 이때 새로 사는 부동산에 취득세까지 내면 부담이 크겠지요. 그래서 지방세특례제한법은 <b>보상금 범위 안에서 대체 부동산의 취득세를 면제</b>해 줍니다. 다만 <b>기한·지역·대상</b> 요건이 있으니 꼭 확인하세요. (수용 양도세 감면은 <a href="/column/83-expropriation-land-tax-reduction.html">칼럼 83</a>, 연장 소식은 <a href="/column/384-expropriation-diligent-business-relief-extended-2027.html">칼럼 384</a>)</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li>부동산이 매수·수용·철거된 분이 <b>보상금을 마지막으로 받은 날부터 1년(농지는 2년) 안</b>에 정해진 지역에서 대체 부동산을 취득하면 <b>취득세를 면제</b>합니다.</li><li>새 부동산 가액이 <b>보상금보다 크면 넘는 금액에만</b> 취득세를 냅니다. 사치성 재산(골프장·고급주택 등)이나 <b>부재부동산 소유자</b>는 면제되지 않습니다.</li><li>이 면제는 <b>최소납부세제(85% 제한)</b>가 적용되지 않아 전액 면제되고, <b>농어촌특별세도 비과세</b>입니다.</li></ol>
<div class="small" style="margin-top:8px">(지방세특례제한법 제73조·제177조의2①2호, 시행령 제34조, 농어촌특별세법 제4조, 같은 법 시행령 제4조 / 2026-12-25 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"연제구에서 20년 운영한 가게 건물이 도로 공사로 수용되어 보상금 5억 원을 받았습니다. 해운대에 6억 원짜리 상가를 사서 가게를 옮기려는데, 취득세를 다 내야 하나요?"</div>

<h2>1. 면제 요건</h2>
<div class="tbl"><table>
<tr><th>요건</th><th>내용</th><th>근거</th></tr>
<tr><td>대상자</td><td>사업인정을 받은 자 등에게 부동산이 <b>매수·수용·철거된 자</b>(공익사업 시행자에게 매도한 자, 이주대책 대상자 포함)</td><td>지특법 제73조①</td></tr>
<tr><td>계약 시점</td><td>계약일 또는 <b>사업인정 고시일 이후</b>에 대체 부동산 계약 체결(또는 건축허가)</td><td>같은 항</td></tr>
<tr><td>취득 기한</td><td>보상금을 <b>마지막으로 받은 날부터 1년</b>(농지 <b>2년</b>) 안. 토지 보상은 취득 가능일, 채권 보상은 채권상환기간 만료일부터</td><td>같은 항</td></tr>
<tr><td>면제 범위</td><td>새 부동산 가액이 종전 보상금보다 크면 <b>초과액에는 과세</b></td><td>같은 항 단서, 시행령 제34조①</td></tr>
</table></div>

<h2>2. 계산 예시 (가상 사례)</h2>
<p>사연처럼 보상금 <b>5억 원</b>을 받고, 1년 안에 같은 부산광역시 안에서 <b>6억 원</b> 상가를 산다고 가정합니다(부재부동산 소유자 아님).</p>
<div class="tbl"><table>
<tr><th>구분</th><th>금액</th></tr>
<tr><td>면제되는 부분(보상금 범위)</td><td>5억 원 → 취득세 본세 <b>2,000만 원 면제</b>(상가 유상취득 4% 기준)</td></tr>
<tr><td>과세되는 초과액</td><td>6억 − 5억 = <b>1억 원</b></td></tr>
<tr><td>초과액 취득세 본세(4%)</td><td><b>400만 원</b>(지방교육세 등 별도, 합계 세율은 <a href="/column/322-commercial-land-acquisition-tax-4-6.html">칼럼 322</a>)</td></tr>
</table></div>
<p class="small">※ python으로 계산·검산한 가상 사례입니다. 초과액은 신고가액 등 객관적 증빙이 있으면 "실제 취득가격 − 보상금액"으로 계산합니다(시행령 제34조①).</p>

<h2>3. 어디서 사야 하나요? 누가 제외되나요?</h2>
<div class="tbl"><table>
<tr><th>구분</th><th>면제되는 지역</th></tr>
<tr><td>농지 외 부동산</td><td>① 수용된 부동산이 있는 <b>시·도 안</b> ② 그 밖에 수용 부동산이 있는 시·군·구와 <b>잇닿은 시·군·구</b> ③ 수용 부동산이 있는 시·도와 <b>잇닿은 시·도</b>(투기지역 제외)</td></tr>
<tr><td>농지</td><td>위 지역, 또는 그 밖의 지역 중 투기지역(지정지역)을 제외한 지역</td></tr>
</table></div>
<ul>
<li><b>부재부동산 소유자 제외</b>: 계약일(고시일 전 계약) 또는 사업인정 고시일 현재 <b>1년 전부터 계속</b> 그 지역(농지는 소재지·잇닿은 시군구·30km 이내, 그 밖은 소재지 구·시·읍·면과 잇닿은 지역)에 주민등록·사업자등록을 하고 <b>실제로 거주·사업</b>하지 않은 소유자는 면제되지 않습니다(시행령 제34조②). 상속받은 부동산은 피상속인 거주기간을 합산합니다.</li>
<li>골프장·고급주택 등 <b>사치성 재산</b>(지방세법 제13조⑤)을 취득하면 면제되지 않습니다(지특법 제73조②).</li>
<li>수용된 땅을 <b>환매권</b>으로 다시 사는 경우에도 취득세를 면제합니다(같은 조 ③).</li>
</ul>

<h2>4. 챙겨 두실 것</h2>
<ul class="check">
<li>☐ <b>보상금 마지막 수령일</b>을 확인하고 1년(농지 2년) 기한을 달력에 적어 두세요.</li>
<li>☐ 대체 부동산 계약이 <b>사업인정 고시일 이후</b>인지 확인하세요.</li>
<li>☐ 사업지구 안 부동산 소재지에 <b>1년 이상 주민등록·사업자등록과 실제 거주·영업</b>을 했는지 확인하세요.</li>
<li>☐ 취득세 신고 때 <b>보상금 지급 확인서·수용 재결서·손실보상 계약서</b>를 함께 내세요.</li>
</ul>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>손실보상 계약서·재결서·보상금 지급 내역</td><td>보상금액·마지막 수령일</td></tr>
<tr><td>사업인정 고시문</td><td>고시일</td></tr>
<tr><td>주민등록초본·사업자등록증</td><td>부재부동산 소유자 여부</td></tr>
<tr><td>대체 부동산 매매계약서</td><td>계약일·취득가액·소재지</td></tr>
</table></div>
""" + _CTA

BASIS = '2026.12.25 현행 법령 기준'
def HD(): return '<div class="ver">2026 Ver.</div><div class="brand"><img src="mark.png">세무법인 인성</div>'
def FT(n, basis=True, law=''): return (f'<div class="basis">{law + " · " if law else ""}{BASIS}</div>' if basis else '') + f'<div class="pg">{n} / 7</div>'

CARDS = [
f"""<div class="c bg-night">{HD()}
<div class="bokeh" style="left:90px;top:220px;width:120px;height:120px;background:#ffe3b0;opacity:.25"></div>
<div class="bokeh" style="left:860px;top:260px;width:90px;height:90px;background:#bfe3ff;opacity:.3"></div>
<div class="cv-glow"></div>
<img class="ch" src="ch/smile-piggy.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">수용 후 대신할 부동산을 사면</div><div class="t">보상금만큼<br>취득세 면제</div><div class="series">부가세·기타 series 32편</div></div>
{FT(1, False)}</div>""",
f"""<div class="c dk bg-cream">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#a0522d">사장님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:840px"><div class="who">남○○ 사장님</div><div class="say">가게가 수용돼 보상금<br>5억 원을 받았어요.<br><span class="mk">새 상가 취득세는요?</span></div></div>
<div class="bub r" style="right:60px;top:690px;width:680px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">1년 안에 사시면<br><span class="hl">5억까지 면제</span></div></div>
<img class="ch" src="ch/smile-thumb.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#a0522d">요건 보기 →</div>
{FT(2, False)}</div>""",
f"""<div class="c bg-navy">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">수용 대체취득</div><div class="h1" style="margin-top:8px">면제 요건</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#3d8bff">①</div><div class="tx">사업인정 고시일 이후<br><span style="color:#1b5fa8">대체 부동산 계약</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">②</div><div class="tx">보상금 마지막 수령일부터<br><span style="color:#c0392b">1년 안(농지 2년)</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">③</div><div class="tx">같은 시·도 또는<br><span style="color:#1f8a57">잇닿은 지역</span></div></div>
</div>
{FT(3, True, '지방세특례제한법 제73조①')}</div>""",
f"""<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:60px;font-weight:900;line-height:1.3;letter-spacing:-2px">보상금보다 비싼<br>부동산을 사면<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">면제가 통째로 없다?</span></div>
<div class="ox x" style="left:60px;top:640px"></div>
<img class="ch" src="ch/wow-none.svg" style="left:470px;top:620px;width:460px">
<div class="note" style="top:1020px">정답은 <b class="hl" style="font-weight:900">X</b>! 보상금까지는 면제,<br><b style="font-weight:900">넘는 금액에만 과세</b>해요.</div>
{FT(4, True, '지특법 제73조① 단서')}</div>""",
f"""<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">보상금 5억 → 6억 상가 취득 (가상)</div><div class="h1" style="font-size:62px;margin-top:6px">계산 예시</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>면제(보상금 범위)</small><b style="color:#2fa36b;font-size:50px">2,000만</b></div><div class="op">+</div><div class="bx"><small>초과 1억 × 4%</small><b style="color:#e0463c;font-size:50px">400만</b></div></div>
<div class="total" style="top:610px"><small>최소납부세제 적용 제외</small><b>보상금 범위 100%</b><span>85% 제한 없음 · 농어촌특별세도 비과세</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e">지방교육세 등은<br><b style="color:#e0463c">초과분에 별도</b></div>
{FT(5, True, '지특법 제177조의2①2호, 시행령 제34조①')}</div>""",
f"""<div class="c bg-sunset">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:34px">이런 경우는</div><div class="h1" style="margin-top:8px">면제 안 돼요</div></div>
<div class="rows" style="top:390px">
 <div class="row"><div class="ic" style="background:#3d8bff">①</div><div class="tx">1년 이상 실제 거주·영업<br><span style="color:#1b5fa8">안 한 부재 소유자</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">②</div><div class="tx">골프장·고급주택 등<br><span style="color:#1f8a57">사치성 재산</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">기한 넘기거나<br><span style="color:#c0392b">정해진 지역 밖</span></div></div>
</div>
<div class="abs" style="left:60px;right:60px;top:1060px;font-size:34px;font-weight:800;color:#fff">보상금 수령일부터 1년, 꼭 기억!</div>
{FT(6, True, '지특법 제73조②, 시행령 제34조②')}</div>""",
CTA('수용 보상금을 받으셨다면,', '<span class="hl">1년 안</span> 대체취득!', '2026.12.25'),
]
