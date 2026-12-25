import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]
CTA = runpy.run_path(os.path.join(_D, 'cta.py'))['CTA']

NUM = 374
SLUG = 'closed-business-tax-arrears-relief-extended-2026'
CAT = '세무조사·기타'
DATE = '2026-12-25'
TITLE = '가게를 접은 뒤 다시 일을 시작하셨는데 밀린 세금이 있다면 — 영세 개인사업자 체납액 징수특례(납부지연가산세 면제·최대 5년 분납), 2026년 폐업자까지 대상 확대·2030년까지 신청'
DESC = '2026년 12월 22일 공포된 개정 조세특례제한법(법률 제22152호) 제99조의10으로 영세 개인사업자 체납액 징수특례의 대상이 2026년 12월 31일 이전에 모든 사업을 폐업한 사람으로, 재창업·취업·노무제공 기간이 2029년 12월 31일까지로, 신청기한이 2030년 12월 31일까지로 각각 1년 연장됩니다. 직전 3개 과세연도 평균 수입금액 15억 원 미만, 종합소득세·부가가치세 체납액 8천만 원 이하 등 요건을 갖추면 징수곤란 체납액의 납부지연가산세(국세기본법 제47조의4①1호·3호)를 면제받고 5년 이내 분납할 수 있습니다. 2026-12-25 공포 법령 기준.'
OGDESC = '조세특례제한법 제99조의10(2027.1.1. 시행), 법률 제22152호 부칙 제60조'
TAGS = ['체납', '폐업', '재창업', '분납', '가산세면제', '부산세무사']
ALTS = ['체납액 징수특례 (표지)', '체납액 징수특례 (상담 질문)', '체납액 징수특례 (혜택)', '체납액 징수특례 (O·X 퀴즈)', '체납액 징수특례 (분납 예시)', '체납액 징수특례 (요건)', '체납액 징수특례 (상담 안내)']

BODY = """<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
장사가 어려워 가게를 접으면서 <b>종합소득세·부가가치세를 못 내고 남은 분</b>들이 계십니다. 다시 창업하거나 취업해도 체납 때문에 통장 압류 걱정이 크시지요. 이런 분을 위한 제도가 <b>영세 개인사업자 체납액 징수특례</b>입니다. 요건을 갖춰 신청하면 <b>밀린 세금의 납부지연가산세를 면제</b>받고 <b>최대 5년 동안 나눠 낼 수 있습니다</b>. <b>2026년 12월 22일 공포된 개정 조세특례제한법</b>으로 대상과 신청기한이 1년씩 늘었습니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li><b>2026년 12월 31일 이전에 모든 사업을 폐업</b>하고, 그 뒤 <b>재창업(1개월 이상)·취업(3개월 이상)</b> 등을 한 분이 대상입니다(종전 2025년 폐업분까지).</li><li>직전 3개 과세연도 평균 수입금액 <b>15억 원 미만</b>, 종합소득세·부가가치세 체납액 <b>8천만 원 이하</b> 등을 갖추면 징수곤란 체납액의 <b>납부지연가산세 면제 + 5년 이내 분납</b>을 받을 수 있습니다.</li><li>신청은 <b>2030년 12월 31일까지</b> 체납액 관할 세무서에 합니다(종전 2029년). 분납 기간에는 강제징수를 하지 않습니다.</li></ol>
<div class="small" style="margin-top:8px">(조세특례제한법 제99조의10, 법률 제22152호(2026. 12. 22. 공포) 부칙 제1조·제60조 / 2026-12-25 공포 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"작년에 식당을 접으면서 부가세 2천만 원을 못 냈어요. 지금은 회사에 다니는데, 월급 통장이 압류될까 봐 걱정입니다."</div>

<h2>1. 누가 받을 수 있나요 (모두 갖춰야 합니다)</h2>
<div class="tbl"><table>
<tr><th>요건</th><th>내용</th></tr>
<tr><td>규모</td><td>최종 폐업 과세연도를 포함한 직전 3개 과세연도 사업소득 총수입금액 평균 <b>15억 원 미만</b></td></tr>
<tr><td>폐업 후 재기</td><td><b>2026.12.31. 이전</b> 모든 사업 폐업 후 ① 2020~2029년 중 사업 개시해 신청일 현재 <b>1개월 이상</b> 계속, 또는 ② 2020~2029년 중 취업해 <b>3개월 이상</b> 근무(시행령 요건), 또는 ③ 2026~2029년 중 예술인·노무제공자로 <b>3개월 이상</b> 노무 제공(시행령 요건)</td></tr>
<tr><td>체납액</td><td>신청일 현재 종합소득세(농특세 포함)·부가가치세 체납액 합계 <b>8천만 원 이하</b></td></tr>
<tr><td>조세범 아님</td><td>신청일 직전 5년 이내 조세범 처벌·처분이나 진행 중 재판, 조세범칙 조사가 없을 것</td></tr>
<tr><td>중복 아님</td><td>영세개인사업자·생계형체납자 체납액 납부의무 소멸특례(제99조의5·제99조의15)를 받은 적이 없을 것</td></tr>
</table></div>

<h2>2. 어떤 혜택인가요</h2>
<div class="tbl"><table>
<tr><th>혜택</th><th>내용</th></tr>
<tr><td>가산세 면제</td><td>징수곤란 체납액의 납부지연가산세(국세기본법 제47조의4①1호·3호, 신청일 이후분 포함) 납부의무 면제</td></tr>
<tr><td>분납</td><td>징수곤란 체납액을 <b>5년 이내</b>에서 나눠 납부</td></tr>
<tr><td>강제징수 중지</td><td>신청일부터 최종 분납기한까지 해당 체납액에 대해 강제징수 금지</td></tr>
</table></div>
<p class="small">※ "징수곤란 체납액"은 기준일(2026년 폐업자는 2026년 7월 25일) 현재 재산이 없거나 강제징수로 다 걷지 못한 체납액 등입니다. 기준일 당시 숨긴 재산이 발견되거나, 분납을 총 5회 또는 연속 3회 하지 않으면 특례가 취소되고 강제징수가 진행됩니다. 세무서는 국세체납정리위원회 심의를 거쳐 신청일부터 2개월 안에 결과를 알려 줍니다.</p>

<h2>3. 분납 예시 (가상 사례)</h2>
<p>징수곤란 체납액(본세)이 <b>3,000만 원</b>인 분이 5년(60개월) 분납을 허가받아 매달 같은 금액을 낸다고 가정하면 <b>월 50만 원</b>씩 내게 됩니다(3,000만 원 ÷ 60개월). 그동안 쌓이던 납부지연가산세는 면제됩니다.</p>
<p class="small">※ python으로 계산한 가상 사례입니다. 실제 분납 기간·금액은 세무서가 정하며, 시행령에 따른 분납 방법이 적용됩니다.</p>

<h2>4. 챙겨 두실 것</h2>
<ul class="check">
<li>☐ 폐업일, 재창업일(사업자등록증)·취업일(4대보험 가입 내역)을 확인하세요.</li>
<li>☐ 체납액 중 <b>종합소득세·부가가치세</b>가 얼마인지 홈택스·세무서에서 확인하세요(8천만 원 이하).</li>
<li>☐ 2026년에 폐업하셨다면 <b>2027년부터</b> 신청할 수 있게 되었습니다(신청기한 2030.12.31.).</li>
<li>☐ 요건이 안 되면 납부기한 연장·분납 등 다른 방법도 있습니다(<a href="/column/276-tax-arrears-sanctions.html">칼럼 276</a>).</li>
</ul>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>폐업사실증명·사업자등록증(재창업)</td><td>폐업일·재창업일</td></tr>
<tr><td>재직증명서·건강보험 자격득실 확인서</td><td>취업일·근무 기간</td></tr>
<tr><td>체납액 조회 내역(홈택스)</td><td>세목별 체납액</td></tr>
<tr><td>최근 3년 종합소득세 신고서</td><td>평균 수입금액</td></tr>
</table></div>
""" + _CTA

BASIS = '2026.12.25 공포 법령 기준'
def HD(): return '<div class="ver">2026 Ver.</div><div class="brand"><img src="mark.png">세무법인 인성</div>'
def FT(n, basis=True, law=''): return (f'<div class="basis">{law + " · " if law else ""}{BASIS}</div>' if basis else '') + f'<div class="pg">{n} / 7</div>'

CARDS = [
f"""<div class="c bg-sunset">{HD()}
<div class="bokeh" style="left:90px;top:220px;width:120px;height:120px;background:#ffe3b0;opacity:.3"></div>
<div class="bokeh" style="left:860px;top:260px;width:90px;height:90px;background:#ffd0e0;opacity:.35"></div>
<div class="cv-glow"></div>
<img class="ch" src="ch/smile-thumb.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">폐업 후 다시 일하시는 분</div><div class="t">밀린 세금<br>5년 나눠 내기</div><div class="series">부가세·기타 series 30편</div></div>
{FT(1, False)}</div>""",
f"""<div class="c dk bg-cream">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#a0522d">전직 사장님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:840px"><div class="who">박○○ 님</div><div class="say">식당 접고 못 낸 부가세,<br>월급 통장이<br><span class="mk">압류될까 걱정돼요</span></div></div>
<div class="bub r" style="right:60px;top:690px;width:680px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">요건이 되면<br><span class="hl">징수특례</span> 신청하세요</div></div>
<img class="ch" src="ch/smile-doc.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#a0522d">혜택 보기 →</div>
{FT(2, False)}</div>""",
f"""<div class="c bg-navy">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">영세 개인사업자 체납액 징수특례</div><div class="h1" style="margin-top:8px">세 가지 혜택</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#e0463c">①</div><div class="tx">납부지연가산세<br><span style="color:#c0392b">면제</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">체납 세금<br><span style="color:#1b5fa8">5년 이내 분납</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">③</div><div class="tx">분납 기간<br><span style="color:#1f8a57">강제징수 중지</span></div></div>
</div>
{FT(3, True, '조특법 제99조의10②⑤')}</div>""",
f"""<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:60px;font-weight:900;line-height:1.3;letter-spacing:-2px">2026년에 폐업한<br>사장님도 이 특례를<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">신청할 수 있다?</span></div>
<div class="ox o" style="left:60px;top:640px"></div>
<img class="ch" src="ch/wink-thumb.svg" style="left:470px;top:620px;width:460px">
<div class="note" style="top:1020px">정답은 <b class="hl" style="font-weight:900">O</b>! 개정으로 <b style="font-weight:900">2026년 폐업분까지</b><br>대상이 되고, 2030년까지 신청해요.</div>
{FT(4, True, '조특법 제99조의10①③')}</div>""",
f"""<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">징수곤란 체납액 3,000만 원 (가상)</div><div class="h1" style="font-size:62px;margin-top:6px">5년 분납이면</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>체납 본세</small><b style="color:#16213e;font-size:54px">3,000만</b></div><div class="op">÷</div><div class="bx"><small>분납 기간</small><b style="color:#16213e;font-size:54px">60개월</b></div></div>
<div class="total" style="top:610px"><small>매달 내는 금액</small><b>월 50만 원</b><span>납부지연가산세는 면제</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e">5회 또는 연속 3회 안 내면<br><b style="color:#e0463c">특례 취소</b>돼요</div>
{FT(5, True, '조특법 제99조의10⑦')}</div>""",
f"""<div class="c bg-night">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:34px">모두 갖춰야 해요</div><div class="h1" style="margin-top:8px">주요 요건</div></div>
<div class="rows" style="top:390px">
 <div class="row"><div class="ic" style="background:#2fa36b">①</div><div class="tx">평균 수입금액<br><span style="color:#1f8a57">15억 원 미만</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">재창업 1개월·취업 3개월<br><span style="color:#1b5fa8">이상 계속</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">종소세·부가세 체납<br><span style="color:#c0392b">8천만 원 이하</span></div></div>
</div>
{FT(6, True, '조특법 제99조의10①')}</div>""",
CTA('밀린 세금 걱정,', '<span class="hl">혼자</span> 고민하지 마세요!', '2026.12.25'),
]
