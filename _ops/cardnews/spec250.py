import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]

NUM = 250
SLUG = 'tax-appeal-90-days'
CAT = '세무조사·기타'
DATE = '2026-12-04'
TITLE = '고지된 세금이 억울하다면 90일을 기억하세요 — 이의신청(선택)·심사청구·심판청구는 고지를 받은 날부터 90일 안, 심사와 심판은 하나만, 불복해도 납부기한은 그대로'
DESC = '세법에 따른 위법·부당한 처분을 받았다면 처분이 있음을 안 날(통지를 받은 날)부터 90일 이내에 이의신청(선택), 심사청구 또는 심판청구를 할 수 있습니다. 이의신청 결정은 원칙적으로 30일 안에 나오고, 그 결정을 받은 날부터 90일 안에 심사·심판청구를 할 수 있으며, 같은 처분에 심사와 심판을 함께 할 수는 없습니다. 행정소송은 심사·심판 결정 통지를 받은 날부터 90일 안에 제기하고, 불복을 해도 원칙적으로 처분의 집행(납부)은 멈추지 않습니다. 국세기본법 제55조·제56조·제57조·제61조·제66조·제68조 기준. 2026-12-04 현행 법령 기준.'
OGDESC = '국세기본법 제55조·제56조·제57조·제61조·제66조·제68조'
TAGS = ['조세불복', '이의신청', '심판청구', '심사청구', '90일', '부산세무사']
ALTS = ['세금 불복 90일 (표지)', '세금 불복 90일 (상담 질문)', '세금 불복 90일 (불복 경로)', '세금 불복 90일 (O·X 퀴즈)', '세금 불복 90일 (기한 정리)', '세금 불복 90일 (확인할 점)', '세금 불복 90일 (상담 안내)']

BODY = '''<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
세금 고지서를 받았는데 아무리 봐도 납득이 안 되는 경우가 있습니다. 이럴 때 가장 중요한 숫자는 <b>90일</b>입니다. 세금에 대한 불복은 정해진 기간 안에 하지 않으면 내용이 아무리 억울해도 다투기 어렵습니다. 오늘은 고지서를 받은 뒤 밟을 수 있는 <b>불복 절차와 기한</b>을 쉽게 정리해 드리겠습니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li>위법·부당한 세금 처분은 <b>처분의 통지를 받은 날부터 90일 이내</b>에 이의신청(선택)·심사청구·심판청구로 다툽니다.</li><li>이의신청은 원칙적으로 <b>30일 안</b>에 결정되고, 결정 통지를 받은 날부터 다시 <b>90일 안</b>에 심사·심판청구를 할 수 있습니다. <b>심사와 심판은 둘 중 하나만</b> 할 수 있습니다.</li><li>행정소송은 심사·심판 결정 통지를 받은 날부터 90일 안에 제기하며, 불복을 해도 원칙적으로 <b>납부 등 처분의 집행은 멈추지 않습니다.</b></li></ol>
<div class="small" style="margin-top:8px">(국세기본법 제55조·제56조·제57조·제61조·제66조·제68조 / 2026-12-04 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"증여세 고지서를 받았는데 저는 빌린 돈이라 억울합니다. 언제까지, 어디에 다투면 되나요?"</div>

<h2>사례로 먼저 보겠습니다</h2>
<p>문○○ 님(가칭)은 아버지께 빌린 돈으로 집을 샀는데, 세무서가 이를 증여로 보아 증여세를 고지했습니다. 차용증과 이자 지급 내역이 있어 다퉈 보려고 하십니다. 고지서는 <b>12월 4일</b>에 받으셨습니다.</p>
<p class="small">※ 이해를 돕기 위해 구성한 가상 사례입니다.</p>

<h2>1. 불복 경로</h2>
<div class="tbl"><table>
<tr><th>단계</th><th>어디에, 언제까지</th><th>근거</th></tr>
<tr><td>(고지 전) 과세전적부심사</td><td>과세예고·조사결과 통지를 받은 날부터 30일 안(<a href="/column/249-pre-assessment-review-30-days.html">칼럼 249</a>)</td><td>제81조의15</td></tr>
<tr><td>이의신청(선택)</td><td>처분한 세무서장 또는 지방국세청장에게, 통지를 받은 날부터 <b>90일 안</b>. 결정은 <b>30일 안</b>(의견서에 항변하면 60일)</td><td>제55조제3항, 제66조</td></tr>
<tr><td>심사청구</td><td>통지를 받은 날(이의신청을 거쳤으면 그 결정 통지를 받은 날)부터 <b>90일 안</b></td><td>제61조</td></tr>
<tr><td>심판청구(조세심판원)</td><td>같은 기간 기준 <b>90일 안</b></td><td>제68조</td></tr>
<tr><td>행정소송</td><td>심사·심판 결정 통지를 받은 날부터 <b>90일 안</b>(결정기간 안에 통지가 없으면 그 기간이 지난 날부터 제기 가능)</td><td>제56조제2항·제3항</td></tr>
</table></div>
<p>같은 처분에 대해 <b>심사청구와 심판청구를 중복해서 할 수 없으므로</b>(제55조제9항) 어느 쪽으로 갈지 처음에 잘 정해야 합니다. 이의신청 결정을 기간 안에 받지 못하면 그 결정기간이 지난 날부터 90일 안에 심사·심판청구를 할 수 있습니다(제61조제2항).</p>

<h2>2. 불복해도 세금은 그대로 내야 하나요</h2>
<p>이의신청·심사청구·심판청구는 세법에 특별한 규정이 없으면 <b>처분의 집행에 영향을 주지 않습니다</b>(제57조제1항). 즉 불복과 별개로 납부기한은 그대로 지켜야 가산세가 늘어나지 않습니다. 다만 중대한 손해를 막기 위해 긴급한 경우에는 재결청이 <b>집행정지</b>를 결정할 수 있습니다. 불복에서 이기면 낸 세금은 환급가산금과 함께 돌려받습니다.</p>

<h2>3. 문○○ 님 사례 — 기한 정리</h2>
<div class="tbl"><table>
<tr><th>절차</th><th>기한</th></tr>
<tr><td>고지서 받은 날</td><td>2026년 12월 4일</td></tr>
<tr><td>이의신청·심사청구·심판청구 기한(90일)</td><td><b>2027년 3월 4일</b>까지</td></tr>
<tr><td>이의신청을 했다면</td><td>결정 통지를 받은 날부터 90일 안에 심사·심판청구</td></tr>
</table></div>
<p class="small">※ 기한은 python으로 날짜를 계산했습니다(받은 날 다음 날부터 세어 90일째). 기한이 토요일·공휴일이면 그다음 날로 연장됩니다(국세기본법 제5조). 부모·자녀 사이 차용의 증여 판단은 <a href="/column/30-source-of-funds-family-loan.html">칼럼 30</a>을 참고해 주세요.</p>

<h2>4. 이렇게 점검하세요</h2>
<ul class="check">
<li>☐ 고지서를 <b>받은 날</b>을 기록하고 90일 기한을 확인했다.</li>
<li>☐ 이의신청을 거칠지, 바로 심사·심판청구를 할지 정했다(<b>심사·심판 중 하나만</b>).</li>
<li>☐ 과세 근거를 반박할 <b>증빙</b>(계약서·이체 내역 등)을 모았다.</li>
<li>☐ 불복과 별개로 <b>납부기한</b>을 지키거나 분납·납부기한 연장을 검토했다.</li>
</ul>
<p>불복은 기한과 경로 선택이 결과를 좌우합니다. 고지서를 받으셨다면 서둘러 상담해 주세요.</p>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>납부고지서·결정통지서</td><td>처분 내용·받은 날</td></tr>
<tr><td>과세예고통지서·조사결과통지서(있는 경우)</td><td>과세 사유</td></tr>
<tr><td>반박 증빙</td><td>불복 이유</td></tr>
<tr><td>당초 신고서</td><td>신고 내용</td></tr>
</table></div>
''' + _CTA

BASIS = '2026.12.04 현행 법령 기준'
def HD(): return '<div class="ver">2026 Ver.</div><div class="brand"><img src="mark.png">세무법인 인성</div>'
def FT(n, basis=True, law=''): return (f'<div class="basis">{law + " · " if law else ""}{BASIS}</div>' if basis else '') + f'<div class="pg">{n} / 7</div>'

_S217 = runpy.run_path(os.path.join(_D, 'spec217.py'))

CARDS = [
# 1 표지
f'''<div class="c bg-navy">{HD()}
<div class="bokeh" style="left:90px;top:220px;width:120px;height:120px;background:#9fe0ff;opacity:.3"></div>
<div class="bokeh" style="left:860px;top:260px;width:90px;height:90px;background:#ffe3b0;opacity:.35"></div>
<div class="cv-glow"></div>
<img class="ch" src="ch/wow-doc.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">고지된 세금이 억울하다면</div><div class="t">불복은<br>90일 안에!</div><div class="series">부가세·기타 series 14편</div></div>
{FT(1, False)}</div>''',
# 2 대화
f'''<div class="c dk bg-sky">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#1b5fa8">납세자의 질문</div>
<div class="bub" style="left:60px;top:240px;width:820px"><div class="who">문○○ 님</div><div class="say">증여세 고지서,<br><span class="mk">언제까지</span><br>다툴 수 있나요?</div></div>
<div class="bub r" style="right:60px;top:690px;width:660px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">받은 날부터<br><span class="hl">90일</span>이에요!</div></div>
<img class="ch" src="ch/smile-magnify.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#1b5fa8">경로 보기 →</div>
{FT(2, False)}</div>''',
# 3 목록
f'''<div class="c bg-forest">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">고지서를 받은 뒤</div><div class="h1" style="margin-top:8px">불복 경로</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#3d8bff">①</div><div class="tx">이의신청 (선택)<br><span style="color:#1b5fa8">세무서·지방청 · 90일</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">②</div><div class="tx">심사 또는 심판<br><span style="color:#1f8a57">둘 중 하나 · 90일</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">행정소송<br><span style="color:#c0392b">결정 통지 후 90일</span></div></div>
</div>
{FT(3, True, '국세기본법 제55조·제56조·제61조·제68조')}</div>''',
# 4 OX
f'''<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:62px;font-weight:900;line-height:1.3;letter-spacing:-2px">불복을 하면<br>결정이 날 때까지<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">세금을 안 내도 된다?</span></div>
<div class="ox x" style="left:60px;top:600px"></div>
<img class="ch" src="ch/wow-none.svg" style="left:470px;top:580px;width:480px">
<div class="note" style="top:1000px">정답은 <b class="hl" style="font-weight:900">X</b>! 불복은 원칙적으로<br><b style="font-weight:900">처분 집행을 멈추지 않아요.</b></div>
{FT(4, True, '국세기본법 제57조①')}</div>''',
# 5 기한
f'''<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">2026.12.4. 고지서 받음 (가상 사례)</div><div class="h1" style="font-size:62px;margin-top:6px">불복 기한</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>받은 날</small><b style="color:#16213e">12.4.</b></div><div class="op">+</div><div class="bx"><small>기간</small><b style="color:#ff5c8a">90일</b></div></div>
<div class="total" style="top:610px"><small>이의신청·심사·심판 기한</small><b>2027.3.4.</b><span>이의신청 결정은 원칙 30일</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e"><b style="color:#e0463c">참고</b><br>· 토·공휴일이면 다음 날<br>· 납부기한은 따로 지키기</div>
{FT(5, True, '국세기본법 제61조·제66조·제68조')}</div>''',
# 6 확인
f'''<div class="c bg-orange">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#fff3c4;font-size:34px">불복 전에 확인!</div><div class="h1" style="margin-top:8px">체크 포인트</div></div>
<div class="rows" style="top:390px">
 <div class="row"><div class="ic" style="background:#2fa36b">①</div><div class="tx">받은 날짜<br><span style="color:#1f8a57">90일 기한 계산</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">심사 vs 심판<br><span style="color:#1b5fa8">하나만 선택</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">납부기한<br><span style="color:#c0392b">불복과 별개로 지키기</span></div></div>
</div>
{FT(6, True, '국세기본법 제55조⑨·제57조')}</div>''',
# 7 상담 안내
_S217['CARDS'][6].replace('공익 출연 전에', '고지서를 받으셨다면').replace('<span class="hl">기한</span> 확인!', '<span class="hl">90일</span> 기한 확인!').replace('2026.11.27 현행', '2026.12.04 현행'),
]
