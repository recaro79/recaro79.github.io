import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]

NUM = 249
SLUG = 'pre-assessment-review-30-days'
CAT = '세무조사·기타'
DATE = '2026-12-04'
TITLE = '세무서에서 과세예고통지·조사결과통지를 받으셨다면 — 고지서가 나오기 전 30일 안에 과세전적부심사 청구, 결정은 30일 안, 다툴 것이 없으면 조기결정 신청'
DESC = '세무조사 결과 서면통지나 과세예고통지(고지 예정 세액 100만 원 이상 등)를 받은 납세자는 통지를 받은 날부터 30일 이내에 통지한 세무서장·지방국세청장에게 과세전적부심사를 청구할 수 있습니다. 세무관서는 국세심사위원회 심사를 거쳐 청구일부터 30일 이내에 결과를 통지하며, 다툴 것이 없으면 조기결정을 신청할 수 있습니다. 납부기한 전 징수 사유, 고발·통고처분, 제척기간 만료까지 3개월 이하인 경우 등은 청구할 수 없습니다. 국세기본법 제81조의12·제81조의15 기준. 2026-12-04 현행 법령 기준.'
OGDESC = '국세기본법 제81조의15'
TAGS = ['과세전적부심사', '과세예고통지', '세무조사결과', '조세불복', '납세자권리', '부산세무사']
ALTS = ['과세전적부심사 (표지)', '과세전적부심사 (상담 질문)', '과세전적부심사 (통지 종류)', '과세전적부심사 (O·X 퀴즈)', '과세전적부심사 (일정)', '과세전적부심사 (결정 종류)', '과세전적부심사 (상담 안내)']

BODY = '''<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
세무조사가 끝났거나 세무서에서 자료를 확인한 뒤 <b>'과세예고통지서'</b>나 <b>'세무조사 결과 통지서'</b>를 받으시는 경우가 있습니다. 이 통지는 아직 고지서가 아니라 <b>"이렇게 과세하려고 합니다"</b>라는 예고입니다. 이때 내용이 억울하다면 <b>고지서가 나오기 전에</b> 다툴 수 있는 제도가 <b>과세전적부심사</b>입니다. 기한이 짧으니 꼭 알아 두세요.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li>세무조사 결과 서면통지나 과세예고통지를 받으면 <b>통지를 받은 날부터 30일 이내</b>에 과세전적부심사를 청구할 수 있습니다.</li><li>세무관서는 국세심사위원회 심사를 거쳐 <b>청구일부터 30일 이내</b>에 결과(채택·일부 채택·불채택·재조사 등)를 통지합니다.</li><li>다툴 것이 없으면 과세전적부심사 대신 <b>조기결정</b>을 신청할 수 있고, 제척기간 만료까지 3개월 이하 등 일정한 경우에는 청구할 수 없습니다.</li></ol>
<div class="small" style="margin-top:8px">(국세기본법 제81조의12·제81조의15 / 2026-12-04 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"세무서에서 양도세 2천만 원을 더 내라는 과세예고통지를 받았는데, 저는 필요경비 증빙이 있습니다. 어떻게 해야 하나요?"</div>

<h2>사례로 먼저 보겠습니다</h2>
<p>송○○ 님(가칭)은 작년에 판 상가의 양도세 신고 때 수리비 일부를 필요경비로 넣으셨는데, 세무서가 이를 인정하지 않고 <b>2천만 원</b>을 더 과세하겠다는 <b>과세예고통지</b>를 보냈습니다. 송○○ 님께는 공사 계약서와 계좌이체 내역이 있습니다.</p>
<p class="small">※ 이해를 돕기 위해 구성한 가상 사례입니다.</p>

<h2>1. 어떤 통지를 받으면 청구할 수 있나요</h2>
<div class="tbl"><table>
<tr><th>통지</th><th>내용</th><th>근거</th></tr>
<tr><td>세무조사 결과 서면통지</td><td>조사를 마친 날부터 20일 안에 받는 결과통지</td><td>국세기본법 제81조의12, 제81조의15제2항제1호</td></tr>
<tr><td>과세예고통지</td><td>① 상급 관서 업무감사 결과에 따른 과세, ② 다른 사람 조사·현지확인에서 나온 자료에 따른 과세, ③ <b>고지하려는 세액이 100만 원 이상</b>인 경우(일부 예외)</td><td>같은 조 제1항</td></tr>
</table></div>

<h2>2. 청구 방법과 일정</h2>
<div class="tbl"><table>
<tr><th>구분</th><th>내용</th><th>근거</th></tr>
<tr><td>청구 기한</td><td>통지를 받은 날부터 <b>30일 이내</b></td><td>같은 조 제2항</td></tr>
<tr><td>청구 대상</td><td>통지한 세무서장·지방국세청장(유권해석 변경이 필요한 사항 등은 국세청장)</td><td>같은 항</td></tr>
<tr><td>결정 기한</td><td>국세심사위원회 심사 후 청구일부터 <b>30일 이내</b> 통지</td><td>같은 조 제4항</td></tr>
<tr><td>조기결정 신청</td><td>청구하지 않고 통지 내용대로 <b>바로 결정</b>해 달라고 신청 가능</td><td>같은 조 제8항</td></tr>
</table></div>

<h2>3. 청구할 수 없는 경우</h2>
<ul class="check">
<li>✔ 「국세징수법」상 납부기한 전 징수 사유나 수시부과 사유가 있는 경우</li>
<li>✔ 「조세범 처벌법」 위반으로 고발·통고처분하는 경우(관련 없는 세목·세액은 제외)</li>
<li>✔ 통지일부터 국세 부과 제척기간 만료일까지 <b>3개월 이하</b>인 경우</li>
<li>✔ 그 밖에 대통령령으로 정하는 경우</li>
</ul>
<p class="small">근거: 국세기본법 제81조의15제3항</p>

<h2>4. 결정은 이렇게 나옵니다</h2>
<div class="tbl"><table>
<tr><th>결정</th><th>의미</th></tr>
<tr><td>채택·일부 채택</td><td>청구가 이유 있다고 보아 과세 내용을 고침</td></tr>
<tr><td>재조사 결정</td><td>사실관계 확인이 더 필요하면 처음 통지한 관서가 다시 조사해 수정 통지</td></tr>
<tr><td>불채택</td><td>청구가 이유 없다고 봄 → 고지 후 이의신청·심사·심판청구 등으로 다툴 수 있음</td></tr>
<tr><td>심사하지 않음(각하)</td><td>30일 기한을 넘기거나 보정을 하지 않는 등 부적법한 청구</td></tr>
</table></div>
<p class="small">근거: 국세기본법 제81조의15제5항</p>

<h2>5. 송○○ 님 사례</h2>
<p>통지를 받은 날부터 <b>30일 안에</b> 공사 계약서·세금계산서·계좌이체 내역을 첨부해 과세전적부심사를 청구하시면 됩니다. 수리비가 자본적 지출(필요경비)로 인정되면 과세가 취소되거나 줄어듭니다. 필요경비로 인정되는 항목은 <a href="/column/39-capital-gains-necessary-expenses.html">칼럼 39</a>에서 정리했습니다. 고지서가 나온 뒤에는 90일 안에 이의신청·심사청구·심판청구로 다툴 수 있습니다.</p>

<h2>6. 이렇게 준비하세요</h2>
<ul class="check">
<li>☐ 통지서를 <b>받은 날짜</b>를 기록하고 30일 기한을 달력에 적었다.</li>
<li>☐ 통지서의 과세 근거(조문·사실관계)를 확인했다.</li>
<li>☐ 반박할 <b>증빙</b>(계약서·영수증·이체 내역)을 모았다.</li>
<li>☐ 다툴 실익이 없다면 <b>조기결정</b> 신청으로 가산세 부담 기간을 줄이는 것도 검토했다.</li>
</ul>
<p>과세전적부심사는 고지 전에 바로잡을 수 있는 기회입니다. 통지서를 받으셨다면 서둘러 상담해 주세요.</p>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>과세예고통지서·조사결과통지서</td><td>과세 사유·세액·받은 날</td></tr>
<tr><td>당초 신고서</td><td>신고 내용</td></tr>
<tr><td>반박 증빙(계약서·영수증·이체 내역)</td><td>청구 이유</td></tr>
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
<img class="ch" src="ch/wow-magnify.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">과세예고통지를 받으셨다면</div><div class="t">고지 전 30일 안<br>과세전적부심사</div><div class="series">부가세·기타 series 13편</div></div>
{FT(1, False)}</div>''',
# 2 대화
f'''<div class="c dk bg-sky">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#1b5fa8">납세자의 질문</div>
<div class="bub" style="left:60px;top:240px;width:820px"><div class="who">송○○ 님</div><div class="say">과세예고통지가<br>왔는데 <span class="mk">억울해요</span>,<br>방법이 있나요?</div></div>
<div class="bub r" style="right:60px;top:690px;width:660px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">30일 안에<br><span class="hl">적부심사</span> 청구!</div></div>
<img class="ch" src="ch/smile-doc.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#1b5fa8">어떤 통지? →</div>
{FT(2, False)}</div>''',
# 3 목록
f'''<div class="c bg-forest">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">이 통지를 받으면</div><div class="h1" style="margin-top:8px">청구할 수 있어요</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#3d8bff">①</div><div class="tx">세무조사<br><span style="color:#1b5fa8">결과 서면통지</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">②</div><div class="tx">과세예고통지<br><span style="color:#1f8a57">고지 예정 100만 원↑ 등</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">다툴 게 없으면<br><span style="color:#c0392b">조기결정 신청</span></div></div>
</div>
{FT(3, True, '국세기본법 제81조의15①②⑧')}</div>''',
# 4 OX
f'''<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:62px;font-weight:900;line-height:1.3;letter-spacing:-2px">과세예고통지는<br>고지서가 나온 뒤에만<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">다툴 수 있다?</span></div>
<div class="ox x" style="left:60px;top:600px"></div>
<img class="ch" src="ch/wow-none.svg" style="left:470px;top:580px;width:480px">
<div class="note" style="top:1000px">정답은 <b class="hl" style="font-weight:900">X</b>! 고지 전에<br><b style="font-weight:900">과세전적부심사</b>로 다툴 수 있어요.</div>
{FT(4, True, '국세기본법 제81조의15②')}</div>''',
# 5 일정
f'''<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">통지를 받은 날부터</div><div class="h1" style="font-size:62px;margin-top:6px">적부심사 일정</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>청구 기한</small><b style="color:#ff5c8a">30일</b></div><div class="op">→</div><div class="bx"><small>결정 통지</small><b style="color:#2fa36b">30일</b></div></div>
<div class="total" style="top:610px"><small>기한을 넘기면</small><b>심사 안 함</b><span>고지 후 90일 안 불복으로</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e"><b style="color:#e0463c">참고</b><br>· 국세심사위원회 심사<br>· 재조사 결정도 가능</div>
{FT(5, True, '국세기본법 제81조의15②④⑤')}</div>''',
# 6 확인
f'''<div class="c bg-orange">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#fff3c4;font-size:34px">이럴 땐 청구 불가</div><div class="h1" style="margin-top:8px">제외되는 경우</div></div>
<div class="rows" style="top:390px">
 <div class="row"><div class="ic" style="background:#2fa36b">①</div><div class="tx">납부기한 전 징수<br><span style="color:#1f8a57">수시부과 사유</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">조세범<br><span style="color:#1b5fa8">고발·통고처분</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">제척기간 만료<br><span style="color:#c0392b">3개월 이하 남음</span></div></div>
</div>
{FT(6, True, '국세기본법 제81조의15③')}</div>''',
# 7 상담 안내
_S217['CARDS'][6].replace('공익 출연 전에', '통지서를 받으셨다면').replace('<span class="hl">기한</span> 확인!', '<span class="hl">30일</span> 기한 확인!').replace('2026.11.27 현행', '2026.12.04 현행'),
]
