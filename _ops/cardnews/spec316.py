import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]
CTA = runpy.run_path(os.path.join(_D, 'cta.py'))['CTA']

NUM = 316
SLUG = 'religious-workers-income-tax'
CAT = '종합소득세'
DATE = '2026-12-11'
TITLE = '목사님·스님·신부님의 사례비, 세금은 이렇게 — 종교인소득은 기타소득(필요경비 최대 80%)과 근로소득 중 선택, 식사대 월 20만 원·차량 여비 월 20만 원·사택은 비과세, 종교단체가 원천징수하지 않으면 5월에 직접 신고'
DESC = '종교관련종사자가 종교단체에서 받는 사례비 등은 종교인소득(기타소득)으로 과세되며, 받은 금액에 따라 80%·50%·30%·20% 구간의 필요경비를 공제합니다(소득세법 제21조①26호, 시행령 제87조3호). 근로소득으로 원천징수하거나 신고하면 근로소득으로 봅니다(제21조④). 학자금·식사대 월 20만 원·실비변상 여비(본인 차량 월 20만 원)·출산·보육 월 20만 원·사택 제공 이익은 비과세이고(제12조5호아목, 시행령 제19조), 종교단체는 원천징수를 하지 않을 수 있으며 이때는 5월 종합소득세 신고를 해야 합니다(제155조의6). 2026-12-11 현행 법령 기준.'
OGDESC = '소득세법 제12조5호아목·제21조①26호·④·제145조의3·제155조의6, 시행령 제19조·제87조3호'
TAGS = ['종교인소득', '목회자세금', '사례비', '기타소득', '종합소득세', '부산세무사']
ALTS = ['종교인소득 세금 (표지)', '종교인소득 세금 (상담 질문)', '종교인소득 세금 (필요경비율)', '종교인소득 세금 (O·X 퀴즈)', '종교인소득 세금 (비교 계산)', '종교인소득 세금 (비과세 항목)', '종교인소득 세금 (상담 안내)']

BODY = '''<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
연말이 되면 교회·사찰·성당의 사무를 맡으신 분들과 목사님·스님·신부님들께 "사례비는 세금을 어떻게 내야 하나요?"라는 문의를 자주 받습니다. 2018년부터 종교인도 소득세를 내고 있지만, 종교인소득은 <b>일반 직장인과 다른 계산 방식</b>을 따로 두고 있어 처음에는 헷갈리기 쉽습니다. 오늘은 그 핵심을 쉽게 정리해 드리겠습니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li>종교단체에서 받는 사례비 등은 <b>종교인소득(기타소득)</b>이며, 받은 금액에 따라 <b>80%~20%의 필요경비</b>를 빼고 과세합니다. 원하면 <b>근로소득</b>으로 처리할 수도 있습니다.</li><li><b>학자금, 식사대 월 20만 원, 본인 차량 여비 월 20만 원, 출산·6세 이하 보육 월 20만 원, 사택 제공 이익</b>은 비과세입니다.</li><li>종교단체가 원천징수·연말정산(다음 해 2월)을 할 수 있고, <b>하지 않으면</b> 종교인이 <b>5월에 종합소득세를 직접 신고</b>합니다.</li></ol>
<div class="small" style="margin-top:8px">(소득세법 제12조5호아목·제21조①26호·④·제145조의3·제155조의6, 같은 법 시행령 제19조·제87조3호 / 2026-12-11 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"교회에서 한 달에 330만 원 정도 사례비를 받습니다. 식비·차량비도 조금 나오는데, 전부 세금을 내야 하나요? 근로소득으로 하는 게 나은가요?"</div>

<h2>1. 종교인소득은 기타소득 — 필요경비가 큽니다</h2>
<p>종교관련종사자가 종교의식 집행 등 종교 활동과 관련해 종교단체로부터 받는 소득은 <b>종교인소득</b>으로 기타소득에 해당합니다(소득세법 제21조①26호). 필요경비는 실제 비용을 따지지 않고 <b>받은 금액(비과세 제외)에 아래 비율</b>을 적용합니다. 실제 비용이 더 많으면 그 금액도 인정됩니다(시행령 제87조3호).</p>
<div class="tbl"><table>
<tr><th>1년간 받은 금액(비과세 제외)</th><th>필요경비</th></tr>
<tr><td>2천만 원 이하</td><td>받은 금액의 <b>80%</b></td></tr>
<tr><td>2천만 원 초과 4천만 원 이하</td><td>1,600만 원 + 2천만 원 초과분의 <b>50%</b></td></tr>
<tr><td>4천만 원 초과 6천만 원 이하</td><td>2,600만 원 + 4천만 원 초과분의 <b>30%</b></td></tr>
<tr><td>6천만 원 초과</td><td>3,200만 원 + 6천만 원 초과분의 <b>20%</b></td></tr>
</table></div>
<p>종교인소득을 <b>근로소득으로 원천징수하거나 근로소득으로 신고</b>하면 근로소득으로 봅니다(제21조④). 이때는 위 필요경비 대신 <b>근로소득공제</b>(제47조)를 적용합니다.</p>

<h2>2. 기타소득 vs 근로소득 — 소득금액 비교</h2>
<div class="tbl"><table>
<tr><th>1년 받은 금액</th><th>기타소득(종교인소득) 소득금액</th><th>근로소득 선택 시 근로소득금액</th></tr>
<tr><td>2,000만 원</td><td>400만 원 (경비 1,600만)</td><td>1,175만 원 (공제 825만)</td></tr>
<tr><td>4,000만 원</td><td><b>1,400만 원</b> (경비 2,600만)</td><td>2,875만 원 (공제 1,125만)</td></tr>
<tr><td>6,000만 원</td><td>2,800만 원 (경비 3,200만)</td><td>4,725만 원 (공제 1,275만)</td></tr>
</table></div>
<p class="small">※ 비과세 금액을 뺀 뒤의 금액으로 가정해 python으로 계산·검산한 소득금액 비교입니다(소득세법 시행령 제87조3호, 소득세법 제47조). 기타소득으로 신고하는지 근로소득으로 하는지에 따라 받을 수 있는 소득공제·세액공제 항목과 각종 지원 제도 기준이 달라질 수 있으므로, 실제로는 두 방식의 <b>최종 세액을 함께 계산</b>해 보고 정하시는 것이 좋습니다.</p>

<h2>3. 세금이 없는 항목(비과세)</h2>
<div class="tbl"><table>
<tr><th>항목</th><th>비과세 범위</th><th>근거</th></tr>
<tr><td>학자금</td><td>종교 활동과 관련된 교육·훈련을 위한 학교(초·중·고·대학, 외국 포함)·평생교육시설의 입학금·수업료 등</td><td>시행령 제19조①</td></tr>
<tr><td>식사·식사대</td><td>종교단체가 제공하는 식사, 식사를 제공받지 않으면 <b>월 20만 원 이하</b> 식사대</td><td>시행령 제19조②</td></tr>
<tr><td>실비변상 여비</td><td>일직·숙직료, 실비 정도의 여비, <b>본인 차량</b>을 직접 운전해 종교 활동에 쓰고 단체 규정에 따라 받는 금액 중 <b>월 20만 원</b> 이내</td><td>시행령 제19조③</td></tr>
<tr><td>출산·보육</td><td>본인·배우자 출산이나 <b>6세 이하 자녀</b> 보육 관련 금액, 자녀 1명당 <b>월 20만 원</b> 이내</td><td>법 제12조5호아목4)</td></tr>
<tr><td>사택</td><td>종교단체가 제공하는 사택을 이용해 얻는 이익</td><td>법 제12조5호아목5)</td></tr>
</table></div>

<h2>4. 신고는 누가, 언제 하나요</h2>
<ul>
<li><b>종교단체가 원천징수하는 경우</b>: 매달 사례비를 줄 때 원천징수하고, 다음 해 <b>2월분</b>을 줄 때(또는 2월 말일) <b>연말정산</b>합니다(제145조의3). 다른 소득이 없으면 5월 신고를 따로 하지 않아도 됩니다.</li>
<li><b>원천징수하지 않는 경우</b>: 종교단체는 원천징수를 하지 않을 수 있고, 이때는 종교인이 다음 해 <b>5월 1일~31일</b>에 종합소득세를 직접 신고·납부합니다(제155조의6, 제70조).</li>
<li>다른 소득(강연료·원고료, 연금 등)이 있으면 함께 합산해 신고합니다(강연료는 <a href="/column/101-other-income-lecture-fee.html">칼럼 101</a>, 신고를 놓쳤다면 <a href="/column/303-income-tax-late-filing-penalty-relief.html">칼럼 303</a>).</li>
</ul>

<h2>5. 확인해 두실 점</h2>
<ul class="check">
<li>☐ 사례비 중 <b>식사대·차량 여비·보육수당</b>을 단체 규정으로 나눠 지급하고 있다(비과세 적용).</li>
<li>☐ 우리 단체가 <b>원천징수·연말정산</b>을 하는지, 아니면 <b>5월에 직접 신고</b>해야 하는지 확인했다.</li>
<li>☐ <b>기타소득·근로소득</b> 중 어느 쪽이 유리한지 최종 세액으로 비교해 보았다.</li>
</ul>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>1년간 사례비 지급 내역(월별)</td><td>과세·비과세 구분</td></tr>
<tr><td>종교단체 지급 규정(식사대·여비·사택)</td><td>비과세 요건</td></tr>
<tr><td>가족관계·자녀 나이, 보험·의료비 등 자료</td><td>공제 항목</td></tr>
</table></div>
''' + _CTA

BASIS = '2026.12.11 현행 법령 기준'
def HD(): return '<div class="ver">2026 Ver.</div><div class="brand"><img src="mark.png">세무법인 인성</div>'
def FT(n, basis=True, law=''): return (f'<div class="basis">{law + " · " if law else ""}{BASIS}</div>' if basis else '') + f'<div class="pg">{n} / 7</div>'

CARDS = [
f'''<div class="c bg-lilac">{HD()}
<div class="bokeh" style="left:90px;top:220px;width:120px;height:120px;background:#fff0c8;opacity:.3"></div>
<div class="bokeh" style="left:860px;top:260px;width:90px;height:90px;background:#ffd0e0;opacity:.35"></div>
<div class="cv-glow"></div>
<img class="ch" src="ch/smile-doc.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">목사님·스님·신부님</div><div class="t">사례비 세금<br>이렇게 냅니다</div><div class="series">종합소득세 절세 series 37편</div></div>
{FT(1, False)}</div>''',
f'''<div class="c dk bg-cream">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#a0522d">고객님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:840px"><div class="who">○○ 목사님</div><div class="say">사례비, 직장인처럼<br><span class="mk">근로소득</span>으로<br>내야 하나요?</div></div>
<div class="bub r" style="right:60px;top:690px;width:680px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">기본은 <span class="hl">기타소득</span>,<br>근로소득도 선택 가능해요</div></div>
<img class="ch" src="ch/smile-calc.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#a0522d">경비율 보기 →</div>
{FT(2, False)}</div>''',
f'''<div class="c bg-forest">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">받은 금액(비과세 제외)별</div><div class="h1" style="margin-top:8px">필요경비 비율</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#2fa36b">①</div><div class="tx">2천만 원까지<br><span style="color:#1f8a57">80%</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">2천만~4천만 원 부분<br><span style="color:#1b5fa8">50%</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">4천만~6천만 30%<br><span style="color:#c0392b">6천만 원 초과 20%</span></div></div>
</div>
{FT(3, True, '소득세법 시행령 제87조3호')}</div>''',
f'''<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:62px;font-weight:900;line-height:1.3;letter-spacing:-2px">교회가 원천징수를<br>안 하면 세금도<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">안 내도 된다?</span></div>
<div class="ox x" style="left:60px;top:640px"></div>
<img class="ch" src="ch/wow-none.svg" style="left:470px;top:620px;width:460px">
<div class="note" style="top:1020px">정답은 <b class="hl" style="font-weight:900">X</b>! 원천징수를 안 하면<br><b style="font-weight:900">5월에 직접</b> 종합소득세를 신고해요.</div>
{FT(4, True, '소득세법 제155조의6')}</div>''',
f'''<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">1년 4,000만 원을 받으면 (가상)</div><div class="h1" style="font-size:62px;margin-top:6px">소득금액 비교</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>근로소득 선택</small><b style="color:#ff5c8a;font-size:60px">2,875만</b></div><div class="op">vs</div><div class="bx"><small>종교인소득</small><b style="color:#2fa36b;font-size:60px">1,400만</b></div></div>
<div class="total" style="top:610px"><small>필요경비 2,600만 원</small><b>기타소득이 작아요</b><span>최종 세액은 공제까지 비교</span></div>
<img class="ch" src="ch/smile-piggy.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e"><b style="color:#e0463c">근로소득공제</b><br>4,000만 원이면<br>1,125만 원</div>
{FT(5, True, '소득세법 제47조, 시행령 제87조3호')}</div>''',
f'''<div class="c bg-night">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:34px">세금이 없어요</div><div class="h1" style="margin-top:8px">비과세 항목</div></div>
<div class="rows" style="top:390px">
 <div class="row"><div class="ic" style="background:#2fa36b">①</div><div class="tx">식사대<br><span style="color:#1f8a57">월 20만 원까지</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">본인 차량 여비·보육<br><span style="color:#1b5fa8">각 월 20만 원까지</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">학자금·사택<br><span style="color:#c0392b">요건 맞으면 비과세</span></div></div>
</div>
{FT(6, True, '소득세법 제12조5호아목, 시행령 제19조')}</div>''',
CTA('5월 신고 전에', '<span class="hl">유리한 쪽</span> 계산!'),
]
