import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]

NUM = 232
SLUG = 'retirement-income-tax-irp-pension'
CAT = '종합소득세·퇴직소득세'
DATE = '2026-12-04'
TITLE = '퇴직금 세금은 얼마나 뗄까요 — 근속연수공제·환산급여공제로 계산하는 퇴직소득세, IRP로 옮기면 세금을 나중에, 연금으로 받으면 30~50% 덜 냅니다'
DESC = '퇴직소득세는 퇴직금에서 근속연수공제를 빼고 연 단위로 환산(÷근속연수×12)한 뒤 환산급여공제를 빼서 기본세율을 적용하고, 다시 12로 나눠 근속연수를 곱해 계산합니다. 퇴직금을 퇴직일 현재 또는 받은 날부터 60일 이내에 연금계좌(IRP 등)로 옮기면 원천징수하지 않고, 연금으로 받으면 연금외수령 세율의 70%(10년 이하)·60%(10년 초과 20년 이하)·50%(20년 초과)로 원천징수합니다. 소득세법 제48조·제55조제2항·제129조·제146조 기준. 2026-12-04 현행 법령 기준.'
OGDESC = '소득세법 제48조·제55조제2항·제129조제1항제5호의3·제146조제2항'
TAGS = ['퇴직소득세', '퇴직금', 'IRP', '근속연수공제', '연금수령', '부산세무사']
ALTS = ['퇴직소득세 (표지)', '퇴직소득세 (상담 질문)', '퇴직소득세 (계산 순서)', '퇴직소득세 (세금 계산)', '퇴직소득세 (O·X 퀴즈)', '퇴직소득세 (연금 수령 비율)', '퇴직소득세 (상담 안내)']

BODY = '''<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
연말이 되면 정년퇴직이나 이직을 앞두신 분들께 <b>"퇴직금 3억 원을 받으면 세금이 얼마나 빠지나요? 일시금으로 받는 게 나을까요, IRP로 옮기는 게 나을까요?"</b> 하는 질문을 많이 받습니다. 퇴직금은 오랜 기간 쌓인 소득이라 근로소득과는 <b>전혀 다른 방식</b>으로 세금을 계산하고, 받는 방법에 따라 세금이 달라집니다. 오늘은 퇴직소득세 계산법과 연금으로 받을 때의 혜택을 쉽게 정리해 드리겠습니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li>퇴직소득세는 <b>근속연수공제</b>를 빼고 1년 치로 <b>환산</b>(÷근속연수×12)한 뒤 <b>환산급여공제</b>를 빼서 세율을 적용하고, 다시 근속연수만큼 되돌려 계산합니다. 오래 일할수록 세금이 크게 줄어듭니다.</li><li>퇴직금을 퇴직일 현재 또는 받은 날부터 <b>60일 이내에 연금계좌(IRP 등)</b>로 옮기면 그때는 세금을 떼지 않습니다(과세이연).</li><li>연금계좌에서 <b>연금으로</b> 받으면 일시금 세율의 <b>70%</b>(실제 수령 10년 이하), <b>60%</b>(10년 초과 20년 이하), <b>50%</b>(20년 초과)만 원천징수합니다.</li></ol>
<div class="small" style="margin-top:8px">(소득세법 제48조·제55조제2항·제129조제1항제5호의3·제146조제2항 / 2026-12-04 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"10년 다닌 회사에서 퇴직금 3억 원을 받는데, 세금이 얼마나 나오나요?"</div>

<h2>사례로 먼저 보겠습니다</h2>
<p>한○○ 님(가칭)은 부산의 한 회사에서 <b>10년</b> 근무하고 퇴직하시면서 <b>퇴직금 3억 원</b>을 받게 되셨습니다. 일시금으로 받으실지, IRP로 옮겨 연금으로 받으실지 고민하고 계십니다.</p>
<p class="small">※ 이해를 돕기 위해 구성한 가상 사례입니다.</p>

<h2>1. 퇴직소득세 계산 순서</h2>
<div class="tbl"><table>
<tr><th>순서</th><th>계산</th><th>근거</th></tr>
<tr><td>① 근속연수공제</td><td>5년 이하 100만 원×근속연수 / 10년 이하 500만 원+200만 원×(근속연수−5) / 20년 이하 1,500만 원+250만 원×(근속연수−10) / 20년 초과 4천만 원+300만 원×(근속연수−20)</td><td>법 제48조제1항제1호</td></tr>
<tr><td>② 환산급여</td><td>(퇴직소득금액 − 근속연수공제) ÷ 근속연수 × 12 (1년 미만 기간은 1년으로 봄)</td><td>같은 항</td></tr>
<tr><td>③ 환산급여공제</td><td>800만 원 이하 100% / 7천만 원 이하 800만 원+초과분 60% / 1억 원 이하 4,520만 원+초과분 55% / 3억 원 이하 6,170만 원+초과분 45% / 3억 원 초과 1억 5,170만 원+초과분 35%</td><td>같은 항 제2호</td></tr>
<tr><td>④ 과세표준</td><td>환산급여 − 환산급여공제</td><td>-</td></tr>
<tr><td>⑤ 산출세액</td><td>과세표준 × 기본세율(6~45%) ÷ 12 × 근속연수</td><td>법 제55조제2항</td></tr>
</table></div>

<h2>2. 한○○ 님 사례 — 일시금으로 받으면</h2>
<div class="tbl"><table>
<tr><th>구분</th><th>금액(원)</th></tr>
<tr><td>퇴직소득금액</td><td>300,000,000</td></tr>
<tr><td>① 근속연수공제(10년: 500만 + 200만 × 5)</td><td>△15,000,000</td></tr>
<tr><td>② 환산급여(2억 8,500만 ÷ 10 × 12)</td><td>342,000,000</td></tr>
<tr><td>③ 환산급여공제(1억 5,170만 + 4,200만 × 35%)</td><td>△166,400,000</td></tr>
<tr><td>④ 과세표준</td><td>175,600,000</td></tr>
<tr><td>연 환산 산출세액(× 38% − 1,994만 원)</td><td>46,788,000</td></tr>
<tr><td>⑤ 퇴직소득 산출세액(÷ 12 × 10년)</td><td><b>38,990,000</b></td></tr>
</table></div>
<p>3억 원 중 약 <b>13%</b>인 3,899만 원이 퇴직소득세입니다(지방소득세 10% 별도). 같은 방식으로 계산하면 <b>20년 근무·퇴직금 1억 원</b>인 경우 퇴직소득세는 <b>112만 원</b>(약 1.1%)에 불과합니다. 근속연수가 길수록 공제가 커지기 때문입니다.</p>

<h2>3. IRP로 옮겨 연금으로 받으면</h2>
<div class="tbl"><table>
<tr><th>받는 방법</th><th>세금</th><th>근거</th></tr>
<tr><td>퇴직일 현재 연금계좌에 있거나, 받은 날부터 <b>60일 이내</b>에 연금계좌(IRP 등)에 입금</td><td>그때는 원천징수하지 않음(이미 뗐다면 환급 신청 가능)</td><td>법 제146조제2항</td></tr>
<tr><td>연금계좌에서 <b>연금수령</b>(실제 수령연차 10년 이하)</td><td>연금외수령 원천징수세율의 <b>70%</b></td><td>법 제129조제1항제5호의3</td></tr>
<tr><td>연금수령(실제 수령연차 10년 초과 20년 이하)</td><td>연금외수령 원천징수세율의 <b>60%</b></td><td>같은 호</td></tr>
<tr><td>연금수령(실제 수령연차 20년 초과)</td><td>연금외수령 원천징수세율의 <b>50%</b></td><td>같은 호</td></tr>
<tr><td>연금계좌에서 <b>일시금</b>(연금외수령)으로 인출</td><td>원래 퇴직소득세 그대로</td><td>-</td></tr>
</table></div>
<p>한○○ 님이 IRP로 옮겨 10년 안에 연금으로 나눠 받으시면, 퇴직금 원금 부분의 세금은 대략 3,899만 원 × 70% = <b>약 2,729만 원</b>으로 줄어듭니다. 퇴직소득을 연금으로 받는 금액은 연금소득이지만 종합소득에 합산되지 않고 원천징수로 끝나는 분리과세 대상입니다(법 제14조제3항제9호가목, 사적연금 과세는 <a href="/column/56-private-pension-tax.html">칼럼 56</a> 참고).</p>
<p class="small">※ python으로 계산·검산했습니다. 연금 수령 시 세액은 이해를 돕기 위한 단순 비율 계산이며, 실제로는 해마다 받는 금액과 연금수령 요건(나이·연금수령한도 등, 소득세법 시행령 제40조의2 등)에 따라 달라집니다. IRP 운용수익에 대한 세금은 별도입니다.</p>

<h2>4. 이렇게 점검하세요</h2>
<ul class="check">
<li>☐ 회사에서 받을 <b>퇴직금 원천징수영수증</b>으로 근속연수·세액을 확인했다.</li>
<li>☐ 당장 쓸 돈이 아니라면 <b>IRP 계좌</b>를 미리 만들어 퇴직금을 바로 받거나, 받은 날부터 <b>60일 이내</b>에 입금할 계획을 세웠다.</li>
<li>☐ 연금으로 받을 경우 <b>수령 기간</b>(10년 이하·초과·20년 초과)에 따라 세금이 달라진다는 점을 비교했다.</li>
<li>☐ 회사 대표·임원이라면 임원 퇴직금 한도(<a href="/column/27-executive-retirement-pay.html">칼럼 27</a>)도 확인했다.</li>
</ul>
<p>퇴직금은 평생 한 번 받는 큰돈입니다. 받는 방법 하나로 세금이 수백만~수천만 원 달라질 수 있으니, 퇴직 전에 편하게 상담해 주세요.</p>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>퇴직소득 원천징수영수증(또는 예상 퇴직금 산정 내역)</td><td>퇴직금·근속연수</td></tr>
<tr><td>재직증명서·경력증명서</td><td>입사일·퇴사일</td></tr>
<tr><td>IRP·연금저축 계좌 내역</td><td>과세이연·연금수령 계획</td></tr>
<tr><td>중간정산 받은 내역(있는 경우)</td><td>근속연수 계산</td></tr>
</table></div>
''' + _CTA

BASIS = '2026.12.04 현행 법령 기준'
def HD(): return '<div class="ver">2026 Ver.</div><div class="brand"><img src="mark.png">세무법인 인성</div>'
def FT(n, basis=True, law=''): return (f'<div class="basis">{law + " · " if law else ""}{BASIS}</div>' if basis else '') + f'<div class="pg">{n} / 7</div>'

_S217 = runpy.run_path(os.path.join(_D, 'spec217.py'))

CARDS = [
# 1 표지
f'''<div class="c bg-navy">{HD()}
<div class="bokeh" style="left:90px;top:220px;width:120px;height:120px;background:#ffe3b0;opacity:.3"></div>
<div class="bokeh" style="left:860px;top:260px;width:90px;height:90px;background:#9fe0ff;opacity:.35"></div>
<div class="cv-glow"></div>
<img class="ch" src="ch/wow-piggy.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">퇴직금 받기 전에 꼭 보세요</div><div class="t">퇴직금 세금,<br>얼마나 뗄까요?</div><div class="series">종합소득세 절세 series 13편</div></div>
{FT(1, False)}</div>''',
# 2 대화
f'''<div class="c dk bg-sky">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#1b5fa8">퇴직 예정자의 질문</div>
<div class="bub" style="left:60px;top:240px;width:820px"><div class="who">한○○ 님</div><div class="say">10년 근무, 퇴직금 3억<br><span class="mk">세금</span>이<br>얼마나 나와요?</div></div>
<div class="bub r" style="right:60px;top:690px;width:660px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">약 <span class="hl">3,899만 원</span>,<br>연금이면 줄어요!</div></div>
<img class="ch" src="ch/smile-calc.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#1b5fa8">계산 순서 →</div>
{FT(2, False)}</div>''',
# 3 목록
f'''<div class="c bg-forest">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">퇴직소득세는 이렇게</div><div class="h1" style="margin-top:8px">계산 3단계</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#2fa36b">①</div><div class="tx">근속연수공제<br><span style="color:#1f8a57">오래 일할수록 큼</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">1년 치로 환산<br><span style="color:#1b5fa8">÷ 근속연수 × 12</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">세율 적용 후<br><span style="color:#c0392b">÷ 12 × 근속연수</span></div></div>
</div>
{FT(3, True, '소득세법 제48조·제55조②')}</div>''',
# 4 계산
f'''<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">10년 근무 · 퇴직금 3억 원 (가상 사례)</div><div class="h1" style="font-size:62px;margin-top:6px">세금 비교</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>일시금</small><b style="color:#ff5c8a">3,899만</b></div><div class="op">→</div><div class="bx"><small>연금(10년 내) 약</small><b style="color:#2fa36b">2,729만</b></div></div>
<div class="total" style="top:610px"><small>연금으로 받으면 원천징수</small><b>70%로 줄어요</b><span>IRP 운용수익 세금은 별도</span></div>
<img class="ch" src="ch/smile-piggy.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e"><b style="color:#e0463c">참고</b><br>· 지방소득세 10% 별도<br>· 연금 세액은 단순 비율 계산</div>
{FT(4, True, '소득세법 제48조·제55조·제129조')}</div>''',
# 5 OX
f'''<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:62px;font-weight:900;line-height:1.3;letter-spacing:-2px">퇴직금을 받은 뒤<br>60일 안에 IRP에 넣으면<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">뗀 세금을 돌려받는다?</span></div>
<div class="ox o" style="left:60px;top:600px"></div>
<img class="ch" src="ch/wink-thumb.svg" style="left:470px;top:580px;width:480px">
<div class="note" style="top:1000px">정답은 <b class="hl" style="font-weight:900">O</b>! 이미 원천징수됐다면<br><b style="font-weight:900">환급을 신청</b>할 수 있어요.</div>
{FT(5, True, '소득세법 제146조②')}</div>''',
# 6 숫자 타일
f'''<div class="c bg-orange">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#fff3c4;font-size:34px">연금으로 받으면 원천징수는</div><div class="h1" style="margin-top:8px">수령 기간별 비율</div></div>
<div class="rows" style="top:390px">
 <div class="row"><div class="ic" style="background:#e0463c">70%</div><div class="tx">10년 이하<br><span style="color:#c0392b">일시금 세율의 70%</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">60%</div><div class="tx">10년 초과~20년<br><span style="color:#1b5fa8">일시금 세율의 60%</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">50%</div><div class="tx">20년 초과<br><span style="color:#1f8a57">일시금 세율의 50%</span></div></div>
</div>
{FT(6, True, '소득세법 제129조①5의3')}</div>''',
# 7 상담 안내
_S217['CARDS'][6].replace('공익 출연 전에', '퇴직금 받기 전에').replace('<span class="hl">기한</span> 확인!', '<span class="hl">세금</span> 확인!').replace('2026.11.27 현행', '2026.12.04 현행'),
]
