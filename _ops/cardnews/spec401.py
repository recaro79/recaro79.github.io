import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]
CTA = runpy.run_path(os.path.join(_D, 'cta.py'))['CTA']

NUM = 401
SLUG = 'expropriated-factory-relocation-deferral-2027'
CAT = '법인세'
DATE = '2026-12-25'
TITLE = '공익사업으로 공장·물류창고가 수용되어 옮기신다면 — 법인은 양도차익을 나중에 나눠 과세(공장 5년 거치·5년 균분, 물류시설 3년 거치·3년 균분), 2027년부터 기한 없이 계속, 개인사업자 양도세 분할납부는 폐지'
DESC = '2026.12.22. 개정 조세특례제한법(2027.1.1. 시행)으로 공익사업에 따른 공장 이전 과세특례(제85조의7)와 물류시설 이전 과세특례(제85조의9)의 "2026.12.31.까지 양도" 기한이 삭제되고 대상이 내국법인으로 한정되었습니다. 법인은 공장은 양도일이 속하는 사업연도 종료 후 5년이 되는 사업연도부터 5년간, 물류시설은 3년 후부터 3년간 균분해 익금에 산입합니다. 거주자(개인)의 양도소득세 분할납부 방식은 없어지지만, 2027년 전 양도분과 2027년 전에 사업인정고시된 공익사업지역 안 공장·물류시설은 종전 규정을 따릅니다(부칙 제53조·제54조). 2026-12-25 공포 법령 기준.'
OGDESC = '조세특례제한법 제85조의7·제85조의9(2026.12.22. 개정, 2027.1.1. 시행), 부칙 제53조·제54조'
TAGS = ['공장수용', '공장이전', '물류시설', '과세이연', '세법개정2027', '부산세무사']
ALTS = ['공장 이전 과세특례 (표지)', '공장 이전 과세특례 (상담 질문)', '공장 이전 과세특례 (요건)', '공장 이전 과세특례 (O·X 퀴즈)', '공장 이전 과세특례 (익금 일정)', '공장 이전 과세특례 (2027 개정)', '공장 이전 과세특례 (상담 안내)']

BODY = """<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
도로·산업단지 같은 공익사업으로 <b>공장이나 물류창고가 수용</b>되면, 보상금으로 다른 곳에 공장을 다시 지어야 합니다. 그런데 보상금이 장부가보다 크면 <b>양도차익에 법인세</b>가 한꺼번에 나와 이전 자금이 부족해집니다. 그래서 세법은 <b>양도차익을 몇 년 뒤에 나눠서 과세</b>하는 특례를 두고 있습니다. 2026년 12월 22일 개정으로 이 특례가 <b>2027년부터 기한 없이</b> 계속되지만, <b>개인사업자 혜택은 없어집니다</b>.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li>공익사업지역에서 사업인정고시일 기준 <b>2년 이상 가동한 공장</b>을 사업시행자에게 넘기고 정해진 지역으로 이전하면, 법인은 양도차익 상당액을 <b>5년 뒤부터 5년간 나눠</b> 익금에 산입합니다.</li><li><b>5년 이상 사용한 물류시설</b>은 <b>3년 뒤부터 3년간</b> 나눠 익금에 산입합니다.</li><li>2027.1.1.부터 <b>"2026.12.31.까지" 기한이 삭제</b>되고 대상이 <b>내국법인</b>으로 한정됩니다. 개인은 2027년 전 양도분 또는 2027년 전 사업인정고시된 지역의 시설만 종전 분할납부를 받습니다.</li></ol>
<div class="small" style="margin-top:8px">(조세특례제한법 제85조의7·제85조의9(2026.12.22. 개정, 2027.1.1. 시행), 부칙 제53조·제54조 / 2026-12-25 공포 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"저희 법인 공장 부지가 산업도로 공사 구역에 들어가 수용될 예정입니다. 보상금으로 김해에 공장을 새로 지으려는데, 양도차익 법인세를 한 번에 내야 하나요?"</div>

<h2>1. 공장 이전 과세특례 요건 (제85조의7)</h2>
<div class="tbl"><table>
<tr><th>요건</th><th>내용</th></tr>
<tr><td>대상 공장</td><td>사업인정고시일(고시 전 양도는 양도일)부터 소급해 <b>2년 이상 가동</b>한 공장. 2년 미만 가동이면 양도일 현재 1년 이상 가동 + 고시일부터 소급해 <b>5년 이상 보유한 토지</b> 포함</td></tr>
<tr><td>양도 상대방</td><td>그 공익사업의 <b>사업시행자</b>에게 공장 대지와 건물을 양도(대지 일부 양도 포함)</td></tr>
<tr><td>이전 지역</td><td>공익사업 시행지역 밖으로서 대통령령으로 정하는 지역(사업시행자로부터 공익사업 지역 안 조성 토지를 직접 취득해 공장 용지로 쓰는 경우 포함)</td></tr>
<tr><td>과세이연</td><td>양도차익 상당액을 익금불산입 → 양도일이 속하는 사업연도 종료일 이후 <b>5년이 되는 날이 속하는 사업연도부터 5개 사업연도</b> 동안 균분 이상 익금산입</td></tr>
</table></div>
<p class="small">※ 물류시설(제85조의9)은 고시일 기준 <b>5년 이상 사용</b>한 물류시설을 이전하는 경우로, <b>3년 거치 후 3개 사업연도</b> 동안 균분해 익금에 산입합니다.</p>

<h2>2. 익금 산입 일정 (가상 사례)</h2>
<p>12월 결산 법인이 2027년에 공장을 양도해 <b>양도차익 10억 원</b>이 생겼고, 특례 전액을 적용한다고 가정합니다.</p>
<div class="tbl"><table>
<tr><th>사업연도</th><th>익금 산입액</th></tr>
<tr><td>2027년(양도 연도)</td><td>0원(익금불산입)</td></tr>
<tr><td>2028~2031년</td><td>0원</td></tr>
<tr><td>2032~2036년(5년이 되는 날이 속하는 사업연도부터 5개 사업연도)</td><td>매년 <b>2억 원 이상</b></td></tr>
</table></div>
<p class="small">※ python으로 균분액(10억 ÷ 5)을 계산한 가상 사례입니다. 익금불산입할 구체적 금액은 대통령령으로 정한 방식으로 계산합니다. 세금이 없어지는 것이 아니라 <b>나중에 나눠 내는 것</b>입니다.</p>

<h2>3. 추징되는 경우</h2>
<ul>
<li>대통령령으로 정하는 바에 따라 공장(물류시설)을 <b>이전하지 않은 경우</b></li>
<li>양도일부터 <b>3년 안에 사업을 폐업하거나 해산</b>한 경우</li>
</ul>
<p class="small">이때는 그 사유가 생긴 사업연도에 대통령령으로 정하는 금액을 익금에 산입하며, 이때 제33조제3항 후단을 준용합니다(제85조의7②·제85조의9②).</p>

<h2>4. 2027년부터 달라지는 점</h2>
<div class="tbl"><table>
<tr><th>구분</th><th>2026년까지</th><th>2027.1.1. 이후</th></tr>
<tr><td>적용 기한</td><td>2026.12.31.까지 양도</td><td><b>기한 삭제</b></td></tr>
<tr><td>법인</td><td>익금불산입 후 균분 익금산입</td><td>같음</td></tr>
<tr><td>개인(거주자)</td><td>양도소득세 5년 거치 5년 분할납부(공장)</td><td><b>적용 대상에서 제외</b></td></tr>
<tr><td>경과조치</td><td colspan="2">2027년 전 개인이 양도한 경우, 2027년 전 사업인정고시된 공익사업지역 안 시설을 2027년 이후 양도하는 경우는 <b>종전 규정</b>(부칙 제53조·제54조)</td></tr>
</table></div>

<h2>5. 챙겨 두실 것</h2>
<ul class="check">
<li>☐ <b>사업인정고시일</b>과 공장 <b>가동 기간</b>(2년)·토지 보유 기간(5년)을 확인하세요.</li>
<li>☐ 이전할 지역이 <b>대통령령으로 정하는 지역</b>에 해당하는지 미리 확인하세요.</li>
<li>☐ 법인세 신고 때 <b>양도차익명세서</b> 등 서류를 함께 내세요.</li>
<li>☐ 개인사업자라면 2027년 전 고시 여부를 확인하고, 일반 수용 감면(<a href="/column/83-expropriation-land-tax-reduction.html">칼럼 83</a>)과 비교하세요.</li>
<li>☐ 새 공장 취득세는 수용 대체취득 면제(<a href="/column/397-expropriation-replacement-acquisition-tax-exemption.html">칼럼 397</a>)도 검토하세요.</li>
</ul>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>사업인정고시문·보상 협의서</td><td>고시일·양도 상대방</td></tr>
<tr><td>공장등록증·가동 실적</td><td>가동 기간</td></tr>
<tr><td>토지·건물 장부가액 자료</td><td>양도차익</td></tr>
<tr><td>새 공장 부지 계약서</td><td>이전 지역</td></tr>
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
<img class="ch" src="ch/smile-doc.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">수용된 공장을 옮기는 법인</div><div class="t">양도차익 과세<br>5년 뒤부터 나눠서</div><div class="series">법인세 절세 series 26편</div></div>
{FT(1, False)}</div>""",
f"""<div class="c dk bg-cream">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#a0522d">대표님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:840px"><div class="who">서○○ 대표님</div><div class="say">공장이 도로 공사로<br>수용돼 이전해요.<br><span class="mk">법인세 한 번에 내나요?</span></div></div>
<div class="bub r" style="right:60px;top:690px;width:680px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">요건 맞으면<br><span class="hl">나눠서 과세</span>돼요</div></div>
<img class="ch" src="ch/smile-thumb.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#a0522d">요건 보기 →</div>
{FT(2, False)}</div>""",
f"""<div class="c bg-navy">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">공장 이전 과세특례</div><div class="h1" style="margin-top:8px">요건</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#3d8bff">①</div><div class="tx">고시일 기준<br><span style="color:#1b5fa8">2년 이상 가동한 공장</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">②</div><div class="tx">사업시행자에게<br><span style="color:#1f8a57">대지·건물 양도</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">정해진 지역으로<br><span style="color:#c0392b">공장 이전</span></div></div>
</div>
{FT(3, True, '조특법 제85조의7①')}</div>""",
f"""<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:60px;font-weight:900;line-height:1.3;letter-spacing:-2px">2027년부터는 개인사업자도<br>공장 이전 양도세를<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">나눠 낼 수 있다?</span></div>
<div class="ox x" style="left:60px;top:640px"></div>
<img class="ch" src="ch/wow-none.svg" style="left:470px;top:620px;width:460px">
<div class="note" style="top:1020px">정답은 <b class="hl" style="font-weight:900">X</b>! 2027년부터 대상은<br><b style="font-weight:900">법인만</b>(종전 고시분 등은 예외)</div>
{FT(4, True, '조특법 제85조의7①, 부칙 제53조')}</div>""",
f"""<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">2027년 양도, 양도차익 10억 (가상)</div><div class="h1" style="font-size:62px;margin-top:6px">익금 일정</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>2027~2031년</small><b style="color:#2fa36b;font-size:54px">0원</b></div><div class="op">→</div><div class="bx"><small>2032~2036년</small><b style="font-size:54px">매년 2억</b></div></div>
<div class="total" style="top:610px"><small>공장: 5년 거치 · 5년 균분</small><b>10억 원 이연</b><span>물류시설은 3년 거치 · 3년 균분</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e">3년 안 폐업·해산하면<br><b style="color:#e0463c">추징(익금 산입)</b></div>
{FT(5, True, '조특법 제85조의7①②·제85조의9①')}</div>""",
f"""<div class="c bg-sunset">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:34px">2027년 1월 1일부터</div><div class="h1" style="margin-top:8px">달라지는 점</div></div>
<div class="rows" style="top:390px">
 <div class="row"><div class="ic" style="background:#3d8bff">①</div><div class="tx">2026년 말 기한<br><span style="color:#1b5fa8">삭제(상시화)</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">②</div><div class="tx">개인 양도세<br><span style="color:#c0392b">분할납부 폐지</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">③</div><div class="tx">2027년 전 양도·고시분<br><span style="color:#1f8a57">종전 규정</span></div></div>
</div>
<div class="abs" style="left:60px;right:60px;top:1060px;font-size:34px;font-weight:800;color:#fff">사업인정고시일을 꼭 확인하세요!</div>
{FT(6, True, '조특법 부칙 제53조·제54조')}</div>""",
CTA('공장이 수용되셨다면,', '<span class="hl">과세이연</span> 신청!', '2026.12.25'),
]
