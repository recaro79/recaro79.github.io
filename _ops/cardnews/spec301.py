import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]

NUM = 301
SLUG = 'capital-gains-local-income-tax'
CAT = '양도소득세'
DATE = '2026-12-11'
TITLE = '양도소득세를 내셨다면 지방소득세도 따로 신고·납부합니다 — 세율은 양도세의 10분의 1, 신고기한은 양도세 기한에 2개월을 더한 날(예정·확정 모두), 시·군·구에 신고, 조례로 50% 범위 가감 가능'
DESC = '부동산 등을 팔아 양도소득세를 신고하면 양도소득에 대한 개인지방소득세도 따로 신고·납부해야 합니다. 세율은 양도소득세 세율의 10분의 1 수준(기본세율 0.6~4.5%, 단기 주택 6~7% 등)이고, 신고기한은 양도소득세 예정신고·확정신고 기한에 각각 2개월을 더한 날입니다. 납세지 관할 지방자치단체에 신고하며, 양도차손이 나도 예정신고 의무가 있습니다. 지방세법 제92조·제103조의3·제103조의5·제103조의7 기준. 2026-12-11 현행 법령 기준.'
OGDESC = '지방세법 제92조·제103조의3·제103조의5·제103조의7'
TAGS = ['지방소득세', '양도소득세', '예정신고', '위택스', '신고기한', '부산세무사']
ALTS = ['양도소득 지방소득세 (표지)', '양도소득 지방소득세 (상담 질문)', '양도소득 지방소득세 (세율)', '양도소득 지방소득세 (O·X 퀴즈)', '양도소득 지방소득세 (계산)', '양도소득 지방소득세 (기한)', '양도소득 지방소득세 (상담 안내)']

BODY = '''<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
<b>"양도소득세는 세무서에 냈는데, 시청에서 지방소득세를 또 내라고 합니다. 이중으로 내는 건가요?"</b> 양도소득세를 내면 그와 별도로 <b>양도소득에 대한 개인지방소득세</b>를 지방자치단체에 신고·납부해야 합니다. 이중과세가 아니라 원래 따로 정해진 세금입니다. 오늘은 세율과 신고기한을 정리해 드리겠습니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li>양도소득에 대한 지방소득세 세율은 양도소득세 세율의 <b>10분의 1 수준</b>입니다(기본세율 구간 0.6~4.5%).</li><li>신고기한은 양도소득세 <b>예정신고·확정신고 기한에 각각 2개월을 더한 날</b>까지입니다.</li><li><b>납세지 관할 지방자치단체</b>에 신고·납부하며, 양도차익이 없거나 손해가 나도 예정신고 대상입니다.</li></ol>
<div class="small" style="margin-top:8px">(지방세법 제92조·제103조의3·제103조의5·제103조의7 / 2026-12-11 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"땅을 팔고 양도세 1,956만 원을 냈습니다. 지방소득세는 얼마이고, 언제까지 내야 하나요?"</div>

<h2>1. 세율 — 양도소득세의 10분의 1</h2>
<div class="tbl"><table>
<tr><th>구분</th><th>양도소득세</th><th>지방소득세(표준세율)</th></tr>
<tr><td>일반(2년 이상 보유 등)</td><td>6~45%</td><td>0.6~4.5%</td></tr>
<tr><td>주택 1년 이상 2년 미만</td><td>60%</td><td>6%</td></tr>
<tr><td>주택 1년 미만</td><td>70%</td><td>7%</td></tr>
<tr><td>토지·건물 1년 이상 2년 미만 / 1년 미만</td><td>40% / 50%</td><td>4% / 5%</td></tr>
<tr><td>비사업용 토지</td><td>16~55%</td><td>1.6~5.5%</td></tr>
<tr><td>미등기 양도</td><td>70%</td><td>7%</td></tr>
</table></div>
<p class="small">※ 지방세법 제103조의3①, 제92조①. 지방자치단체는 조례로 표준세율의 50% 범위에서 가감할 수 있습니다(제103조의3④).</p>

<h2>2. 계산 예시</h2>
<p>박○○ 님(가칭)이 <b>2027년 1월 20일</b> 10년 넘게 가진 토지를 팔아 양도소득 과세표준이 <b>1억 원</b>이 나온 경우입니다(비사업용 토지 아님, 다른 양도 없음).</p>
<div class="tbl"><table>
<tr><th>구분</th><th>계산</th><th>세액</th></tr>
<tr><td>양도소득세</td><td>1억 원 × 35% − 1,544만 원</td><td>19,560,000원</td></tr>
<tr><td>지방소득세</td><td>153만 6천 원 + (1억 − 8,800만 원) × 3.5%</td><td><b>1,956,000원</b></td></tr>
<tr><td>합계</td><td></td><td>21,516,000원</td></tr>
</table></div>
<p class="small">※ 이해를 돕기 위해 구성한 가상 사례이며 python으로 계산·검산했습니다.</p>

<h2>3. 신고기한 — 양도세 기한 + 2개월</h2>
<div class="tbl"><table>
<tr><th>구분</th><th>양도소득세</th><th>지방소득세</th></tr>
<tr><td>예정신고</td><td>양도일이 속하는 달의 말일부터 2개월<br>(사례: 2027.3.31.)</td><td>그 기한에 <b>2개월을 더한 날</b><br>(사례: <b>2027.5.31.</b>)</td></tr>
<tr><td>확정신고(한 해에 여러 건 양도 등)</td><td>다음 해 5월 31일</td><td>다음 해 <b>7월 31일</b></td></tr>
<tr><td>신고처</td><td>세무서(홈택스)</td><td><b>납세지 관할 지방자치단체</b>(다른 지자체에 신고해도 효력 있음)</td></tr>
</table></div>
<p class="small">※ 지방세법 제103조의5①·제103조의7①. 지방자치단체가 세액을 적은 납부서를 보내 기한까지 그대로 내면 신고·납부한 것으로 봅니다(제103조의5④⑤, 제103조의7⑨⑩). 기한이 토요일·공휴일이면 그다음 날까지입니다.</p>

<h2>4. 확인해 두실 점</h2>
<ul class="check">
<li>☐ 양도소득세를 신고할 때 <b>지방소득세 신고도 함께</b> 챙겼다.</li>
<li>☐ 양도차익이 없거나 <b>손해가 나도</b> 예정신고 대상이라는 점을 알았다(제103조의5②).</li>
<li>☐ 한 해에 두 건 이상 팔았다면 <b>확정신고</b>(양도세 5월, 지방소득세 7월)도 확인했다(<a href="/column/50-capital-gains-preliminary-return.html">칼럼 50</a>).</li>
<li>☐ 양도소득세 계산 순서도 함께 확인했다(<a href="/column/282-capital-gains-tax-calculation-steps.html">칼럼 282</a>).</li>
</ul>
<p>지방소득세는 금액이 상대적으로 작아 놓치기 쉽지만, 기한을 넘기면 가산세가 붙습니다. 양도세 신고 때 함께 정리해 드리겠습니다.</p>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>양도소득세 신고서·납부 영수증</td><td>과세표준·세율</td></tr>
<tr><td>매매계약서(양도일)</td><td>신고기한</td></tr>
<tr><td>같은 해 다른 양도 내역</td><td>확정신고 여부</td></tr>
</table></div>
''' + _CTA

BASIS = '2026.12.11 현행 법령 기준'
def HD(): return '<div class="ver">2026 Ver.</div><div class="brand"><img src="mark.png">세무법인 인성</div>'
def FT(n, basis=True, law=''): return (f'<div class="basis">{law + " · " if law else ""}{BASIS}</div>' if basis else '') + f'<div class="pg">{n} / 7</div>'

_S217 = runpy.run_path(os.path.join(_D, 'spec217.py'))

CARDS = [
# 1 표지
f'''<div class="c bg-sunset">{HD()}
<div class="bokeh" style="left:90px;top:220px;width:120px;height:120px;background:#ffe3b0;opacity:.3"></div>
<div class="bokeh" style="left:860px;top:260px;width:90px;height:90px;background:#ffd0e0;opacity:.35"></div>
<div class="cv-glow"></div>
<img class="ch" src="ch/wow-doc.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">양도소득 지방소득세</div><div class="t">양도세 냈는데<br>또 내라고요?</div><div class="series">양도세 절세 series 33편</div></div>
{FT(1, False)}</div>''',
# 2 대화
f'''<div class="c dk bg-cream">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#a0522d">고객님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:820px"><div class="who">박○○ 님</div><div class="say">세무서에 냈는데<br>시청에서 <span class="mk">또</span><br>내라고 해요</div></div>
<div class="bub r" style="right:60px;top:690px;width:660px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">따로 정해진<br><span class="hl">지방소득세</span>예요</div></div>
<img class="ch" src="ch/smile-doc.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#a0522d">세율 보기 →</div>
{FT(2, False)}</div>''',
# 3 세율
f'''<div class="c bg-forest">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">양도세의 10분의 1</div><div class="h1" style="margin-top:8px">지방소득세율</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#2fa36b">①</div><div class="tx">일반 기본세율<br><span style="color:#1f8a57">0.6~4.5%</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">2년 미만 주택<br><span style="color:#1b5fa8">6% · 7%</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">비사업용 토지<br><span style="color:#c0392b">1.6~5.5%</span></div></div>
</div>
{FT(3, True, '지방세법 제92조①·제103조의3①')}</div>''',
# 4 OX
f'''<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:62px;font-weight:900;line-height:1.3;letter-spacing:-2px">손해 보고 팔았으면<br>지방소득세 신고는<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">안 해도 된다?</span></div>
<div class="ox x" style="left:60px;top:600px"></div>
<img class="ch" src="ch/wow-none.svg" style="left:470px;top:580px;width:480px">
<div class="note" style="top:1000px">정답은 <b class="hl" style="font-weight:900">X</b>! 양도차손이 나도<br><b style="font-weight:900">예정신고 대상</b>이에요.</div>
{FT(4, True, '지방세법 제103조의5②')}</div>''',
# 5 계산
f'''<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">과세표준 1억 원 토지 (가상)</div><div class="h1" style="font-size:62px;margin-top:6px">얼마일까요?</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>양도소득세</small><b style="color:#ff5c8a;font-size:60px">1,956만</b></div><div class="op">+</div><div class="bx"><small>지방소득세</small><b style="color:#2fa36b;font-size:60px">195.6만</b></div></div>
<div class="total" style="top:610px"><small>합계</small><b>2,151.6만 원</b><span>지방소득세는 따로 신고·납부</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e"><b style="color:#e0463c">지방소득세</b><br>153.6만 + 1,200만 × 3.5%</div>
{FT(5, True, '소득세법 제55조, 지방세법 제92조①')}</div>''',
# 6 기한
f'''<div class="c bg-night">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:34px">양도세 기한 + 2개월</div><div class="h1" style="margin-top:8px">신고기한</div></div>
<div class="rows" style="top:390px">
 <div class="row"><div class="ic" style="background:#2fa36b">①</div><div class="tx">2027.1.20. 양도라면<br><span style="color:#1f8a57">양도세 예정 3.31.</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">지방소득세 예정<br><span style="color:#1b5fa8">2027.5.31.</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">확정신고라면<br><span style="color:#c0392b">다음 해 7월 31일</span></div></div>
</div>
{FT(6, True, '지방세법 제103조의5①·제103조의7①')}</div>''',
# 7 상담 안내
_S217['CARDS'][6].replace('공익 출연 전에', '양도세 신고 때').replace('<span class="hl">기한</span> 확인!', '<span class="hl">지방세</span>도 함께!').replace('2026.11.27 현행', '2026.12.11 현행'),
]
