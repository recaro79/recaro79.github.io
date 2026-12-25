import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]
CTA = runpy.run_path(os.path.join(_D, 'cta.py'))['CTA']

NUM = 339
SLUG = 'house-to-commercial-conversion-holding-period-2028'
CAT = '양도소득세'
DATE = '2026-12-25'
TITLE = '집을 상가·사무실로 바꿔서 파시면 — 2028년 양도분부터 장기보유 소득공제 보유기간은 "실제 산 기간 + 상가로 가진 기간"만, 중과 대상 주택이었다면 상가로 가진 기간만(2027년 이후 용도변경분)'
DESC = '2026년 12월 22일 공포된 개정 소득세법(법률 제22151호) 제95조⑪⑫로 2027년 1월 1일 이후 주택을 사실상 주거용으로 쓰지 않거나 공부상 용도를 주택이 아닌 건물로 바꾼 뒤 2028년 1월 1일 이후 양도하면, 토지·건물 장기보유 소득공제(보유 3년 6%~15년 30%)의 보유기간은 주택으로 보유한 기간 중 거주한 기간과 주택이 아닌 자산으로 보유한 기간을 합한 기간으로 하고, 용도변경 전 주택이 다주택 중과 대상이었다면 주택이 아닌 자산으로 보유한 기간만 셉니다. 2026-12-25 공포 법령 기준.'
OGDESC = '소득세법 제95조③⑪⑫(2028.1.1. 시행), 법률 제22151호 부칙 제12조'
TAGS = ['양도소득세', '용도변경', '장기보유특별공제', '상가주택', '2027세법개정', '부산세무사']
ALTS = ['주택 용도변경 후 양도 (표지)', '주택 용도변경 후 양도 (상담 질문)', '주택 용도변경 후 양도 (보유기간 계산)', '주택 용도변경 후 양도 (O·X 퀴즈)', '주택 용도변경 후 양도 (계산 예시)', '주택 용도변경 후 양도 (챙길 것)', '주택 용도변경 후 양도 (상담 안내)']

BODY = """<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
2028년부터 집을 팔 때 장기보유특별공제는 "얼마나 <b>살았나</b>"를 기준으로 바뀝니다(<a href="/column/332-long-term-residence-deduction-2028.html">칼럼 332</a>). 반면 상가·사무실 같은 건물은 지금처럼 "얼마나 <b>가지고 있었나</b>"(보유 3년 6% ~ 15년 30%)로 공제합니다. 그렇다면 오래 가지고 있던 집을 <b>상가나 사무실로 바꿔서</b> 팔면 어떻게 될까요? <b>2026년 12월 22일 공포된 개정 소득세법</b>은 이 경우의 보유기간 계산법을 새로 정했습니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li><b>2027년 1월 1일 이후</b> 집을 주거용으로 쓰지 않거나 건축물대장 용도를 바꾸고, <b>2028년 1월 1일 이후</b> 파는 경우에 적용됩니다.</li><li>보유기간 = <b>주택일 때 실제 거주한 기간 + 주택이 아닌 건물로 가진 기간</b>. 세만 주고 살지 않은 기간은 빠집니다.</li><li>바꾸기 전 집이 <b>다주택 중과 대상 주택</b>이었다면 <b>주택이 아닌 건물로 가진 기간만</b> 셉니다.</li></ol>
<div class="small" style="margin-top:8px">(소득세법 제95조③⑪⑫(2028. 1. 1. 시행), 법률 제22151호(2026. 12. 22. 공포) 부칙 제1조제1호·제12조 / 2026-12-25 공포 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"15년 가진 단독주택인데, 1층을 카페로 바꿔서 팔면 공제를 더 받을 수 있다고 들었어요."</div>

<h2>1. 보유기간은 이렇게 셉니다</h2>
<div class="tbl"><table>
<tr><th>구분</th><th>장기보유 소득공제에 쓰는 보유기간</th></tr>
<tr><td>지금(2027년 말까지 양도)</td><td>양도 당시 용도(상가 등)를 기준으로 <b>취득일부터 양도일까지</b> 전체 보유기간</td></tr>
<tr><td>2028년 이후 양도 ① 용도변경 전 주택이 중과 대상(제104조⑦)인 경우</td><td><b>주택이 아닌 건물로 보유한 기간</b>만</td></tr>
<tr><td>2028년 이후 양도 ② 그 밖의 경우</td><td><b>주택으로 보유한 기간 중 거주한 기간</b>(부득이한 사유·재건축 공사기간 등 거주기간으로 보는 기간 포함) <b>+ 주택이 아닌 건물로 보유한 기간</b></td></tr>
</table></div>
<p class="small">※ "주택이 아닌 건물로 보유한 기간"은 <b>실제로 주거용으로 쓰지 않은 날</b>부터 셉니다. 그날이 분명하지 않으면 건축물대장 등 <b>공부상 용도를 바꾼 날</b>부터 셉니다(제95조⑫). 공제율은 토지·건물 표(보유 3년 6% ~ 15년 30%)를 씁니다. 2026년 12월 31일까지 용도를 바꾼 경우에는 이 규정을 적용하지 않습니다(부칙 제12조).</p>

<h2>2. 계산 예시 (가상 사례)</h2>
<p>15년 보유(그중 <b>3년 거주</b>)한 집을 2027년 3월에 근린생활시설로 바꾸고 2029년 3월(상가로 2년)에 판다고 가정합니다. 양도차익 <b>5억 원</b>, 중과 대상 아님.</p>
<div class="tbl"><table>
<tr><th>구분</th><th>보유기간</th><th>공제율</th><th>과세표준</th><th>산출세액</th></tr>
<tr><td>(옛 규정이라면) 전체 보유기간</td><td>17년</td><td>30%</td><td>3억 4,750만 원</td><td>1억 1,306만 원</td></tr>
<tr><td><b>새 규정</b> 거주 3년 + 상가 2년</td><td>5년</td><td>10%</td><td>4억 4,750만 원</td><td><b>1억 5,306만 원</b></td></tr>
<tr><td>중과 대상 주택이었다면 (상가 2년만)</td><td>2년</td><td>0%</td><td>4억 9,750만 원</td><td>1억 7,306만 원</td></tr>
</table></div>
<p class="small">※ python으로 계산·검산한 가상 사례입니다(기본세율, 기본공제 250만 원, 지방소득세 별도). 겸용주택 등 실제 판정은 구체적인 사실관계에 따라 달라집니다.</p>

<h2>3. 챙겨 두실 것</h2>
<ul class="check">
<li>☐ 용도를 바꾸기 전에 <b>실제 거주기간</b>(주민등록 초본)을 확인하세요. 거주하지 않은 보유기간은 공제에 반영되지 않습니다.</li>
<li>☐ 용도변경 후에는 <b>사업자등록·임대차계약·영업 사실</b> 등으로 주거용으로 쓰지 않은 날을 증명할 자료를 남겨 두세요.</li>
<li>☐ 집을 판 뒤 매수인이 상가로 바꾸는 경우의 비과세 판정은 <a href="/column/119-use-change-after-contract.html">칼럼 119</a>, 상가주택의 비과세 범위는 <a href="/column/33-mixed-use-house-exemption.html">칼럼 33</a>을 참고하세요.</li>
</ul>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>건축물대장(변경 이력)</td><td>공부상 용도변경일</td></tr>
<tr><td>주민등록 초본</td><td>주택일 때 거주기간</td></tr>
<tr><td>임대차계약서·사업자등록증</td><td>주거용으로 쓰지 않은 날</td></tr>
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
<img class="ch" src="ch/wow-magnify.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">집 → 상가로 바꿔 파시면</div><div class="t">보유기간<br>새로 계산합니다</div><div class="series">세법 개정 series 11편</div></div>
{FT(1, False)}</div>""",
f"""<div class="c dk bg-cream">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#a0522d">집주인의 질문</div>
<div class="bub" style="left:60px;top:240px;width:840px"><div class="who">강○○ 님</div><div class="say">15년 된 집,<br>카페로 바꿔 팔면<br><span class="mk">공제 더 받나요?</span></div></div>
<div class="bub r" style="right:60px;top:690px;width:680px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">2028년부터는<br><span class="hl">산 기간</span>만 쳐요</div></div>
<img class="ch" src="ch/smile-doc.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#a0522d">계산법 →</div>
{FT(2, False)}</div>""",
f"""<div class="c bg-forest">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">2028년 이후 양도</div><div class="h1" style="margin-top:8px">보유기간 계산</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#2fa36b">①</div><div class="tx">주택일 때<br><span style="color:#1f8a57">실제 거주한 기간</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">더하기<br><span style="color:#1b5fa8">상가로 가진 기간</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">중과 주택이었다면<br><span style="color:#c0392b">상가 기간만</span></div></div>
</div>
{FT(3, True, '소득세법 제95조⑪')}</div>""",
f"""<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:60px;font-weight:900;line-height:1.3;letter-spacing:-2px">2026년에 이미 상가로<br>바꾼 건물도<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">새 계산법 적용?</span></div>
<div class="ox x" style="left:60px;top:640px"></div>
<img class="ch" src="ch/wow-none.svg" style="left:470px;top:620px;width:460px">
<div class="note" style="top:1020px">정답은 <b class="hl" style="font-weight:900">X</b>! <b style="font-weight:900">2027년 1월 1일 이후</b><br>용도를 바꾼 경우부터예요.</div>
{FT(4, True, '소득세법 부칙 제12조')}</div>""",
f"""<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">15년 보유·3년 거주 → 상가 2년 (가상)</div><div class="h1" style="font-size:62px;margin-top:6px">산출세액</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>17년 다 쳐 주면</small><b style="color:#2fa36b;font-size:50px">1억 1,306만</b></div><div class="op">vs</div><div class="bx"><small>새 규정 5년</small><b style="color:#ff5c8a;font-size:50px">1억 5,306만</b></div></div>
<div class="total" style="top:610px"><small>차이</small><b>4,000만 원</b><span>양도차익 5억 원, 공제 30% → 10%</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e">중과 주택이었다면<br><b style="color:#e0463c">공제 0%</b></div>
{FT(5, True, '소득세법 제55조·제95조')}</div>""",
f"""<div class="c bg-night">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:34px">바꾸기 전</div><div class="h1" style="margin-top:8px">챙길 것</div></div>
<div class="rows" style="top:390px">
 <div class="row"><div class="ic" style="background:#2fa36b">①</div><div class="tx">거주기간 확인<br><span style="color:#1f8a57">주민등록 초본</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">용도변경일 증빙<br><span style="color:#1b5fa8">건축물대장·계약서</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">세금 비교<br><span style="color:#c0392b">주택으로 팔 때와</span></div></div>
</div>
{FT(6, True, '소득세법 제95조⑫')}</div>""",
CTA('용도변경 전,', '<span class="hl">세금</span>부터 따져 보세요!', '2026.12.25'),
]
