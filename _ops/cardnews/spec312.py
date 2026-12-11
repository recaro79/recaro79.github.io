import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]

NUM = 312
SLUG = 'house-purchase-acquisition-tax-rate-6-9'
CAT = '취득세'
DATE = '2026-12-11'
TITLE = '집 살 때 취득세는 얼마일까요 — 6억 원 이하 1%, 9억 원 초과 3%, 그 사이는 계산식으로 1.01~2.99%(7억 원이면 1.67%), 잔금일부터 60일 안 신고·납부, 지방교육세 등 별도'
DESC = '무주택자나 1주택자가 주택을 사면(중과 대상이 아닌 경우) 취득세 표준세율은 취득당시가액 6억 원 이하 1%, 9억 원 초과 3%이고, 6억 원 초과 9억 원 이하는 (취득당시가액 × 2/3억 원 − 3) × 1/100 계산식으로 소수점 넷째 자리까지 구한 세율을 적용합니다. 7억 원이면 1.67%, 8억 원이면 2.33%입니다. 취득일부터 60일 안에 신고·납부하며, 지방교육세·농어촌특별세가 별도로 붙습니다. 지방세법 제11조①8호·제20조 기준. 2026-12-11 현행 법령 기준.'
OGDESC = '지방세법 제11조①8호·제20조①'
TAGS = ['취득세', '주택취득세', '6억9억', '내집마련', '취득세계산', '부산세무사']
ALTS = ['주택 취득세 계산 (표지)', '주택 취득세 계산 (상담 질문)', '주택 취득세 계산 (세율 구간)', '주택 취득세 계산 (O·X 퀴즈)', '주택 취득세 계산 (계산식)', '주택 취득세 계산 (신고 기한)', '주택 취득세 계산 (상담 안내)']

BODY = '''<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
집을 사실 때 가장 먼저 준비하셔야 하는 세금이 <b>취득세</b>입니다. <b>"7억 원짜리 아파트를 사면 취득세가 얼마인가요? 1%예요, 3%예요?"</b> 6억 원과 9억 원 사이의 주택은 금액에 따라 세율이 조금씩 올라가는 <b>계산식</b>을 씁니다. 오늘은 주택 취득세 세율을 쉽게 정리해 드리겠습니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li>주택을 사면(다주택 중과 대상이 아닌 경우) 취득세 표준세율은 <b>6억 원 이하 1%, 9억 원 초과 3%</b>입니다.</li><li>6억 원 초과 9억 원 이하는 <b>(취득당시가액 × 2/3억 원 − 3) × 1/100</b>으로 계산합니다. 7억 원이면 <b>1.67%</b>, 8억 원이면 <b>2.33%</b>입니다.</li><li>잔금일 등 취득일부터 <b>60일 안</b>에 신고·납부하고, 등기를 먼저 하려면 등기 접수일까지 냅니다.</li></ol>
<div class="small" style="margin-top:8px">(지방세법 제11조①8호·제20조① / 2026-12-11 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"첫 집으로 7억 원 아파트를 사려고 합니다. 취득세를 얼마나 준비해야 하나요?"</div>

<h2>1. 주택 유상취득 세율</h2>
<div class="tbl"><table>
<tr><th>취득당시가액</th><th>세율</th></tr>
<tr><td>6억 원 이하</td><td>1%</td></tr>
<tr><td>6억 원 초과 9억 원 이하</td><td>(취득당시가액 × 2/3억 원 − 3) × 1/100<br>(소수점 이하 다섯째 자리에서 반올림해 넷째 자리까지)</td></tr>
<tr><td>9억 원 초과</td><td>3%</td></tr>
</table></div>
<p class="small">※ 지방세법 제11조①8호. 지분으로 취득하면 전체 주택 가액으로 환산해 구간을 판단합니다. 이미 집이 있어 중과(8%·12%) 대상이 되는 경우는 <a href="/column/255-multi-home-acquisition-tax-surcharge.html">칼럼 255</a>를 참고하세요.</p>

<h2>2. 금액별 계산 예시</h2>
<div class="tbl"><table>
<tr><th>취득당시가액</th><th>세율</th><th>취득세</th></tr>
<tr><td>5억 원</td><td>1%</td><td>5,000,000원</td></tr>
<tr><td>6억 1천만 원</td><td>(6.1 × 2/3 − 3) × 1/100 = 1.07%</td><td>6,527,000원</td></tr>
<tr><td>7억 원</td><td>(7 × 2/3 − 3) × 1/100 = 1.67%</td><td>11,690,000원</td></tr>
<tr><td>8억 원</td><td>(8 × 2/3 − 3) × 1/100 = 2.33%</td><td>18,640,000원</td></tr>
<tr><td>10억 원</td><td>3%</td><td>30,000,000원</td></tr>
</table></div>
<p class="small">※ python으로 계산·검산했습니다(계산식의 금액은 억 원 단위). 취득세 외에 지방교육세와, 일정 면적을 넘는 주택은 농어촌특별세가 따로 붙으므로 실제 납부액은 조금 더 많습니다.</p>

<h2>3. 신고·납부 기한</h2>
<div class="tbl"><table>
<tr><th>취득 원인</th><th>기한</th></tr>
<tr><td>매매(유상취득)</td><td>취득일(보통 잔금일)부터 <b>60일</b> 이내</td></tr>
<tr><td>증여 등 무상취득(상속 제외)·부담부증여</td><td>취득일이 속하는 달의 말일부터 <b>3개월</b> 이내</td></tr>
<tr><td>상속</td><td>상속개시일이 속하는 달의 말일부터 <b>6개월</b> 이내(외국 거주 상속인이 있으면 9개월)</td></tr>
<tr><td>그 전에 등기하는 경우</td><td>등기 신청서를 접수하는 날까지</td></tr>
</table></div>
<p class="small">※ 지방세법 제20조①④.</p>

<h2>4. 확인해 두실 점</h2>
<ul class="check">
<li>☐ 생애최초 주택 구입 감면(<a href="/column/242-first-home-acquisition-tax-relief.html">칼럼 242</a>)이나 출산 가구 감면(<a href="/column/244-childbirth-home-acquisition-tax-relief.html">칼럼 244</a>)에 해당하는지 확인했다.</li>
<li>☐ 이미 집이 있다면 <b>일시적 2주택</b> 등 중과 제외 요건을 확인했다.</li>
<li>☐ 잔금일을 기준으로 <b>60일 기한</b>을 달력에 표시했다.</li>
<li>☐ 증여로 받는 집이라면 세율이 다르다는 점을 알았다(<a href="/column/51-house-gift-acquisition-tax.html">칼럼 51</a>).</li>
</ul>
<p>취득세는 잔금 자금 계획에 바로 들어가는 세금입니다. 계약 전에 예상 금액을 함께 계산해 드리겠습니다.</p>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>매매계약서</td><td>취득당시가액·잔금일</td></tr>
<tr><td>세대원 주택 보유 현황</td><td>중과 여부·감면 요건</td></tr>
<tr><td>주민등록표 등본·가족관계증명서</td><td>생애최초·출산 감면</td></tr>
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
<img class="ch" src="ch/smile-calc.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">집 살 때 취득세</div><div class="t">7억 원 아파트,<br>취득세는 몇 %?</div><div class="series">부가세·기타 series 24편</div></div>
{FT(1, False)}</div>''',
# 2 대화
f'''<div class="c dk bg-cream">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#a0522d">고객님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:820px"><div class="who">임○○ 님</div><div class="say">첫 집으로<br><span class="mk">7억 원</span> 아파트,<br>1%예요, 3%예요?</div></div>
<div class="bub r" style="right:60px;top:690px;width:660px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">계산식으로<br><span class="hl">1.67%</span>예요</div></div>
<img class="ch" src="ch/smile-doc.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#a0522d">세율 보기 →</div>
{FT(2, False)}</div>''',
# 3 세율 구간
f'''<div class="c bg-forest">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">주택 유상취득</div><div class="h1" style="margin-top:8px">세율 구간</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#2fa36b">1%</div><div class="tx">6억 원 이하<br><span style="color:#1f8a57">1%</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">~</div><div class="tx">6억~9억 원<br><span style="color:#1b5fa8">계산식 1.01~2.99%</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">3%</div><div class="tx">9억 원 초과<br><span style="color:#c0392b">3%</span></div></div>
</div>
{FT(3, True, '지방세법 제11조①8호')}</div>''',
# 4 OX
f'''<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:62px;font-weight:900;line-height:1.3;letter-spacing:-2px">6억 원을 넘으면<br>바로 취득세<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">3%다?</span></div>
<div class="ox x" style="left:60px;top:600px"></div>
<img class="ch" src="ch/wow-none.svg" style="left:470px;top:580px;width:480px">
<div class="note" style="top:1000px">정답은 <b class="hl" style="font-weight:900">X</b>! 9억 원까지는<br><b style="font-weight:900">금액에 따라 조금씩</b> 올라요.</div>
{FT(4, True, '지방세법 제11조①8호나목')}</div>''',
# 5 계산식
f'''<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">7억 원 주택 (가상)</div><div class="h1" style="font-size:62px;margin-top:6px">계산식</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>(7 × 2/3 − 3)</small><b style="color:#2fa36b;font-size:60px">× 1/100</b></div><div class="op">=</div><div class="bx"><small>세율</small><b style="color:#ff5c8a;font-size:60px">1.67%</b></div></div>
<div class="total" style="top:610px"><small>7억 원 × 1.67%</small><b>1,169만 원</b><span>지방교육세 등 별도</span></div>
<img class="ch" src="ch/smile-piggy.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e"><b style="color:#e0463c">8억 원</b>이면<br>2.33% → 1,864만 원</div>
{FT(5, True, '지방세법 제11조①8호')}</div>''',
# 6 신고 기한
f'''<div class="c bg-night">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:34px">잊지 마세요</div><div class="h1" style="margin-top:8px">신고·납부 기한</div></div>
<div class="rows" style="top:390px">
 <div class="row"><div class="ic" style="background:#2fa36b">①</div><div class="tx">매매<br><span style="color:#1f8a57">잔금일부터 60일</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">증여<br><span style="color:#1b5fa8">달 말일부터 3개월</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">상속<br><span style="color:#c0392b">달 말일부터 6개월</span></div></div>
</div>
{FT(6, True, '지방세법 제20조①④')}</div>''',
# 7 상담 안내
_S217['CARDS'][6].replace('공익 출연 전에', '계약 전에').replace('<span class="hl">기한</span> 확인!', '<span class="hl">취득세</span> 계산!').replace('2026.11.27 현행', '2026.12.11 현행'),
]
