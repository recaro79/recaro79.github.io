import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]
CTA = runpy.run_path(os.path.join(_D, 'cta.py'))['CTA']

NUM = 328
SLUG = 'comprehensive-real-estate-tax-2027-residence'
CAT = '종합부동산세'
DATE = '2026-12-25'
TITLE = '2027년 종부세, 이렇게 바뀝니다 — 1세대 1주택 실거주는 공제 14억 원(비거주 12억 원), 부부 공동명의는 실거주 9억·비거주 6억 원, 장기보유 공제는 거주기간 공제로, 세율은 2027·2028년 두 단계 인상'
DESC = '2026년 12월 22일 공포된 종합부동산세법 개정(법률 제22153호)으로 2027년 납세의무 성립분(2027.6.1. 과세기준일)부터 1세대 1주택자 공제금액이 실거주 14억 원·비거주 12억 원, 공동명의 1주택은 실거주 9억 원·비거주 6억 원으로 나뉩니다(제8조①). 1세대 1주택자 장기보유 공제는 거주기간 공제(5년 20%·10년 40%·15년 50%)로 바뀌고 2027년에만 보유기간 공제(10·20·25%)와 비교해 큰 쪽을 적용하며, 공제 합계는 80% 범위에서 2027년 800만 원·2028년 이후 600만 원 한도가 생깁니다(제9조⑤~⑪). 2주택 이하 세율은 2027년, 모든 주택은 2028년 인상됩니다. 2026-12-25 현행·공포 법령 기준.'
OGDESC = '종합부동산세법 제8조·제9조·제10조의2·제20조의2(2027.1.1. 시행), 법률 제22153호 부칙'
TAGS = ['종합부동산세', '종부세개정', '2027세법개정', '1세대1주택', '실거주', '부산세무사']
ALTS = ['2027 종부세 개정 (표지)', '2027 종부세 개정 (상담 질문)', '2027 종부세 개정 (공제금액)', '2027 종부세 개정 (O·X 퀴즈)', '2027 종부세 개정 (세율 비교)', '2027 종부세 개정 (아직 정해지지 않은 것)', '2027 종부세 개정 (상담 안내)']

BODY = '''<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
<b>2026년 12월 22일 공포된 종합부동산세법</b>이 2027년 종부세(2027년 6월 1일 기준, 12월 고지분)부터 적용됩니다. 핵심은 <b>"실제로 사는 집이냐"</b>입니다. 실거주 1주택자는 공제가 <b>14억 원</b>으로 커지지만, 거주하지 않는 1주택자와 부부 공동명의 비거주자는 오히려 부담이 늘 수 있습니다. 세율도 <b>2027년·2028년 두 단계로 오릅니다.</b> 지금 1주택자 종부세 구조는 <a href="/column/154-comprehensive-real-estate-tax-one-house.html">칼럼 154</a>, 부부 공동명의는 <a href="/column/183-joint-owned-one-house-comprehensive-tax.html">칼럼 183</a>에 정리해 두었습니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li><b>공제금액</b>: 1세대 1주택 <b>실거주 14억 원</b>·비거주 12억 원, 부부 공동명의 1주택 <b>실거주 9억 원·비거주 6억 원</b>(지금은 1주택 12억·공동명의 각 9억 원).</li><li><b>세액공제</b>: 고령자 공제(20~40%)는 그대로, <b>장기보유 공제가 거주기간 공제</b>(5년 20%·10년 40%·15년 50%)로 바뀝니다. 2027년만 보유기간 공제(10·20·25%)와 비교해 큰 쪽. 합계 80% 범위에서 <b>2027년 800만 원·2028년부터 600만 원</b>까지만 공제.</li><li><b>세율</b>: 2주택 이하도 과세표준 6억 원 초과 구간부터 <b>2027년 인상</b>, 2028년부터는 주택 수와 관계없이 하나의 세율표(0.5~5%)로 통일.</li></ol>
<div class="small" style="margin-top:8px">(종합부동산세법 제8조①②, 제9조①⑤~⑫, 제10조의2, 법률 제22153호(2026. 12. 22. 공포) 부칙 제1조·제2조 / 2026-12-25 현행·공포 법령 기준 · "거주"의 판정 기준 등은 대통령령 위임으로 미확정)</div>
</div>

{{CARDNEWS}}
<div class="quote">"집 한 채를 세 주고 저는 다른 곳에 전세로 살고 있습니다. 종부세가 바뀐다는데 저는 어떻게 되나요?"</div>

<h2>1. 공제금액이 "실거주" 기준으로 나뉩니다</h2>
<div class="tbl"><table>
<tr><th>구분</th><th>2026년(현행)</th><th>2027년부터</th></tr>
<tr><td>1세대 1주택자 — 소유 주택에 <b>거주</b></td><td rowspan="2">12억 원</td><td><b>14억 원</b></td></tr>
<tr><td>1세대 1주택자 — 거주하지 않음</td><td>12억 원</td></tr>
<tr><td>부부 공동명의 1주택 — <b>거주</b></td><td rowspan="2">각 9억 원</td><td><b>9억 원</b></td></tr>
<tr><td>부부 공동명의 1주택 — 거주하지 않음</td><td><b>6억 원</b></td></tr>
<tr><td>법인(일반)</td><td>0원</td><td>0원</td></tr>
<tr><td>그 밖의 개인(다주택자 등)</td><td>9억 원</td><td>법률의 계산식에 따른 금액(원문 확인 후 안내)</td></tr>
</table></div>
<p class="small">※ 취학·질병 요양·근무 형편 등 부득이한 사유로 1년 이상 거주한 뒤 거주하지 못하는 경우 등은 거주한 것으로 보되, 총 4회까지만 인정합니다(제8조②). 구체적인 "거주자" 판정 기준은 대통령령에서 정하고, 9월 16~30일에 신청해야 합니다(제8조⑥⑦). 공정시장가액비율의 범위도 60~100%에서 <b>70~100%</b>로 바뀌며 실제 비율은 시행령으로 정합니다.</p>

<h2>2. 1세대 1주택자 세액공제가 달라집니다</h2>
<div class="tbl"><table>
<tr><th>공제</th><th>2026년(현행)</th><th>2027년</th><th>2028년 이후</th></tr>
<tr><td>고령자(만 60·65·70세 이상)</td><td>20·30·40%</td><td>20·30·40%</td><td>20·30·40%</td></tr>
<tr><td>장기보유(5·10·15년 이상 보유)</td><td>20·40·50%</td><td colspan="2" rowspan="2">→ <b>거주기간 공제</b>(5·10·15년 이상 거주) 20·40·50%<br>2027년만 보유기간 공제 10·20·25%와 비교해 큰 금액</td></tr>
<tr><td>거주기간</td><td>—</td></tr>
<tr><td>공제 한도</td><td>합계 80%</td><td>합계 80% · <b>최대 800만 원</b></td><td>합계 80% · <b>최대 600만 원</b></td></tr>
</table></div>
<p class="small">※ 종합부동산세법 제9조⑥~⑪. 거주기간은 보유기간 중 거주한 기간을 합산하고, 부득이한 사유 등으로 거주하지 못한 기간은 합산 4년까지 포함합니다(제9조⑩). 공제를 받으려면 9월 16~30일에 신청해야 합니다(제9조⑫).</p>

<h2>3. 세율 비교 (과세표준 기준)</h2>
<div class="tbl"><table>
<tr><th>과세표준 구간</th><th>2026년 2주택 이하</th><th>2027년 2주택 이하</th><th>2028년 이후(주택 수 무관)</th></tr>
<tr><td>3억 원 이하</td><td>0.5%</td><td>0.5%</td><td>0.5%</td></tr>
<tr><td>3억~6억 원</td><td>0.7%</td><td>0.7%</td><td>0.7%</td></tr>
<tr><td>6억~12억 원</td><td>1.0%</td><td><b>1.3%</b></td><td>1.3%</td></tr>
<tr><td>12억~25억 원</td><td>1.3%</td><td><b>1.5%</b></td><td><b>2.0%</b></td></tr>
<tr><td>25억~50억 원</td><td>1.5%</td><td>2.0%</td><td>3.0%</td></tr>
<tr><td>50억~94억 원</td><td>2.0%</td><td>2.7%</td><td>4.0%</td></tr>
<tr><td>94억 원 초과</td><td>2.7%</td><td>3.5%</td><td>5.0%</td></tr>
</table></div>
<p class="small">※ 3주택 이상은 2027년부터 위 2028년 표의 세율을 적용합니다(현행 3주택 이상 세율과 비교하면 6억~12억 원 구간이 1.0% → 1.3%로 오르고 나머지 구간은 같습니다). 예를 들어 과세표준이 10억 원이면 산출세액(재산세 공제·세액공제 전)이 현행 760만 원 → 2027년 880만 원이 됩니다(python 계산·검산). 법인(일반)은 2027년 2주택 이하 3.5%·3주택 이상 5%, 2028년부터 5%입니다.</p>

<h2>4. 지금 확인해 두실 것</h2>
<ul class="check">
<li>☐ 1주택자라면 2027년 <b>6월 1일 현재 그 집에 실제로 거주</b>하는지에 따라 공제가 14억 원/12억 원으로 갈립니다.</li>
<li>☐ <b>부부 공동명의</b>인데 거주하지 않는다면 공제가 각 6억 원으로 줄어듭니다. 한 사람을 납세의무자로 하는 1세대 1주택 특례와 비교해 세무서가 <b>적은 세액</b>으로 결정할 수 있도록 신청 제도도 바뀌었습니다(제10조의2②).</li>
<li>☐ 오래 보유만 하고 거주하지 않으셨다면 2028년부터 장기보유 공제가 사라집니다. 거주기간을 정리해 두세요.</li>
<li>☐ 거주 판정 기준·공정시장가액비율은 <b>시행령이 나와야</b> 확정됩니다. 확정되면 다시 안내드리겠습니다.</li>
</ul>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>2026년 종부세 고지서</td><td>공시가격·과세표준·세액공제 내역</td></tr>
<tr><td>주민등록초본(주소 변동 이력)</td><td>거주기간</td></tr>
<tr><td>등기사항증명서</td><td>보유기간·공동명의 지분</td></tr>
</table></div>
''' + _CTA

BASIS = '2026.12.25 현행·공포 법령 기준'
def HD(): return '<div class="ver">2026 Ver.</div><div class="brand"><img src="mark.png">세무법인 인성</div>'
def FT(n, basis=True, law=''): return (f'<div class="basis">{law + " · " if law else ""}{BASIS}</div>' if basis else '') + f'<div class="pg">{n} / 7</div>'

CARDS = [
f'''<div class="c bg-sky">{HD()}
<div class="bokeh" style="left:90px;top:220px;width:120px;height:120px;background:#fff;opacity:.3"></div>
<div class="bokeh" style="left:860px;top:260px;width:90px;height:90px;background:#ffe3b0;opacity:.35"></div>
<div class="cv-glow"></div>
<img class="ch" src="ch/wow-doc.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">2027년 종부세의 기준은</div><div class="t">"실제로<br>사는 집"</div><div class="series">세법 개정 series 3편</div></div>
{FT(1, False)}</div>''',
f'''<div class="c dk bg-cream">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#a0522d">고객님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:840px"><div class="who">오○○ 고객님</div><div class="say">집 한 채는 세 주고<br>저는 <span class="mk">전세</span>로 살아요.<br>종부세 어떻게 되나요?</div></div>
<div class="bub r" style="right:60px;top:690px;width:680px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">거주하지 않으면<br>공제는 <span class="hl">12억 원</span>이에요</div></div>
<img class="ch" src="ch/smile-doc.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#a0522d">공제금액 →</div>
{FT(2, False)}</div>''',
f'''<div class="c bg-forest">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">2027년 공제금액</div><div class="h1" style="margin-top:8px">실거주가 기준</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#2fa36b">①</div><div class="tx">1주택 실거주<br><span style="color:#1f8a57">14억 원</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">1주택 비거주<br><span style="color:#1b5fa8">12억 원</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">공동명의 실거주 / 비거주<br><span style="color:#c0392b">9억 / 6억 원</span></div></div>
</div>
{FT(3, True, '종부세법 제8조①')}</div>''',
f'''<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:62px;font-weight:900;line-height:1.3;letter-spacing:-2px">오래 보유만 해도<br>장기보유 공제는<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">계속 받는다?</span></div>
<div class="ox x" style="left:60px;top:640px"></div>
<img class="ch" src="ch/wow-none.svg" style="left:470px;top:620px;width:460px">
<div class="note" style="top:1020px">정답은 <b class="hl" style="font-weight:900">X</b>! <b style="font-weight:900">거주기간 공제</b>로 바뀌어요.<br>보유기간 공제는 2027년에만 비교 적용.</div>
{FT(4, True, '종부세법 제9조⑧⑨')}</div>''',
f'''<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">과세표준 10억 원 (2주택 이하)</div><div class="h1" style="font-size:62px;margin-top:6px">산출세액</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>2026년</small><b style="color:#2fa36b;font-size:60px">760만</b></div><div class="op">→</div><div class="bx"><small>2027년</small><b style="color:#ff5c8a;font-size:60px">880만</b></div></div>
<div class="total" style="top:610px"><small>6억~12억 구간 세율</small><b>1.0% → 1.3%</b><span>재산세 공제·세액공제 전 금액</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e"><b style="color:#e0463c">12억 원 넘는 구간</b>은<br>2028년 한 번 더 올라요</div>
{FT(5, True, '종부세법 제9조①')}</div>''',
f'''<div class="c bg-night">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:34px">시행령에서 정할 것</div><div class="h1" style="margin-top:8px">아직 미정</div></div>
<div class="rows" style="top:390px">
 <div class="row"><div class="ic" style="background:#2fa36b">①</div><div class="tx">"거주"의 판정 기준<br><span style="color:#1f8a57">대통령령 위임</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">공정시장가액비율<br><span style="color:#1b5fa8">70~100% 중 결정</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">신청 기간<br><span style="color:#c0392b">9월 16~30일</span></div></div>
</div>
{FT(6, True, '종부세법 제8조⑥⑦·제9조⑫')}</div>''',
CTA('종부세가 걱정되신다면', '<span class="hl">거주기간</span>부터 정리하세요!', '2026.12.25'),
]
