import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]

NUM = 233
SLUG = 'excluded-from-aggregation-gift'
CAT = '증여세'
DATE = '2026-12-04'
TITLE = '10년 합산하지 않는 증여가 있습니다 — 합산배제증여재산(자금출처 증여추정·명의신탁·재산가치 증가 등)은 건별로 따로 과세, 증여재산공제 대신 3천만 원 차감, 상속세 합산에서도 제외'
DESC = '증여세는 10년 이내 같은 사람(직계존속은 그 배우자 포함)에게 받은 증여를 합산하지만, 재산취득자금 증여추정·명의신탁 증여의제·재산 취득 후 가치 증가·주식 상장 이익·일감몰아주기·사업기회 제공 등 합산배제증여재산은 합산하지 않고 건별로 과세합니다. 과세표준은 증여재산가액에서 3천만 원을 뺀 금액(명의신탁은 재산가액 전액, 일감몰아주기·사업기회는 증여의제이익)이며, 상속세 과세가액에 더하는 사전증여재산에서도 제외됩니다. 상속세 및 증여세법 제13조·제47조·제55조 기준. 2026-12-04 현행 법령 기준.'
OGDESC = '상속세 및 증여세법 제13조제3항·제47조제1항·제2항·제55조제1항'
TAGS = ['합산배제증여재산', '10년합산', '증여추정', '명의신탁', '증여세', '부산세무사']
ALTS = ['합산배제증여재산 (표지)', '합산배제증여재산 (상담 질문)', '합산배제증여재산 (해당 재산)', '합산배제증여재산 (O·X 퀴즈)', '합산배제증여재산 (세금 계산)', '합산배제증여재산 (과세표준 구분)', '합산배제증여재산 (상담 안내)']

BODY = '''<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
증여세의 기본 원칙은 <b>"10년 안에 같은 분께 받은 증여는 모두 합쳐서 계산한다"</b>입니다. 그래서 고객분들께서 "예전에 받은 증여 때문에 이번 세금이 더 커지나요?"라고 자주 물으십니다. 그런데 세법에는 이 합산 원칙의 <b>예외</b>가 있습니다. 바로 <b>합산배제증여재산</b>입니다. 주로 세무조사·소명 과정에서 문제가 되는 증여들이라 미리 알아 두시면 좋습니다. 오늘은 어떤 증여가 여기에 해당하고 세금은 어떻게 계산하는지 정리해 드리겠습니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li>재산취득자금 증여추정, 명의신탁 증여의제, 재산 취득 후 가치 증가 이익, 주식 상장·합병 상장 이익, 일감몰아주기·사업기회 제공 등은 <b>10년 합산을 하지 않고 건별로</b> 과세합니다.</li><li>이 경우 증여재산공제(5천만 원 등)를 적용하지 않고 <b>증여재산가액에서 3천만 원</b>을 뺀 금액이 과세표준입니다. 명의신탁은 <b>재산가액 전액</b>, 일감몰아주기·사업기회 제공은 <b>증여의제이익</b>이 과세표준입니다.</li><li>합산배제증여재산은 나중에 <b>상속세 계산 때 더하는 사전증여재산에도 포함되지 않습니다.</b></li></ol>
<div class="small" style="margin-top:8px">(상속세 및 증여세법 제13조제3항·제47조·제55조제1항 / 2026-12-04 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"3년 전 아버지께 5천만 원을 받아 공제를 다 썼는데, 이번에 증여로 추정된 금액에도 공제가 없나요?"</div>

<h2>사례로 먼저 보겠습니다</h2>
<p>윤○○ 님(가칭, 30대)은 3년 전 아버지께 현금 <b>5천만 원</b>을 받아 증여세 신고를 하셨고, 증여재산공제 5천만 원으로 낼 세금은 없었습니다. 올해 아파트를 사셨는데 세무서에서 취득자금 출처 소명을 요청받아, 그중 <b>2억 원</b>의 출처를 입증하지 못해 재산취득자금 증여추정(법 제45조)을 받게 되셨습니다.</p>
<p class="small">※ 이해를 돕기 위해 구성한 가상 사례입니다.</p>

<h2>1. 합산배제증여재산에 해당하는 것</h2>
<div class="tbl"><table>
<tr><th>구분</th><th>근거(상증법)</th></tr>
<tr><td>재산 취득 후 가치가 증가한 경우의 재산가치상승금액</td><td>제31조제1항제3호</td></tr>
<tr><td>전환사채 등의 주식전환·양도 등에 따른 이익</td><td>제40조제1항제2호·제3호</td></tr>
<tr><td>주식 등의 상장에 따른 이익, 합병에 따른 상장 이익</td><td>제41조의3, 제41조의5</td></tr>
<tr><td>재산 취득 후 재산가치 증가에 따른 이익</td><td>제42조의3</td></tr>
<tr><td><b>재산취득자금 등의 증여 추정</b></td><td>제45조</td></tr>
<tr><td><b>명의신탁재산의 증여 의제</b></td><td>제45조의2</td></tr>
<tr><td>특수관계법인과의 거래(일감몰아주기)·사업기회 제공 증여 의제</td><td>제45조의3, 제45조의4</td></tr>
</table></div>
<p>이 재산들은 증여세 과세가액에서 따로 떼어(법 제47조제1항), 10년 이내 증여 합산에서도 빠집니다(같은 조 제2항 단서). 관련 내용은 <a href="/column/30-source-of-funds-family-loan.html">칼럼 30(자금출처)</a>, <a href="/column/67-nominee-stock-deemed-gift.html">칼럼 67(명의신탁)</a>, <a href="/column/59-property-value-increase-gift.html">칼럼 59(재산가치 증가)</a>, <a href="/column/210-pre-ipo-stock-gift-listing-gain.html">칼럼 210(상장 이익)</a>에서 자세히 다뤘습니다.</p>

<h2>2. 과세표준은 이렇게 다릅니다</h2>
<div class="tbl"><table>
<tr><th>구분</th><th>과세표준</th><th>근거</th></tr>
<tr><td>일반 증여</td><td>10년 합산 과세가액 − 증여재산공제(배우자 6억, 직계존속 5천만 원 등)</td><td>법 제55조제1항제4호</td></tr>
<tr><td>명의신탁 증여의제</td><td>명의신탁재산의 금액(공제 없음)</td><td>같은 항 제1호</td></tr>
<tr><td>일감몰아주기·사업기회 제공</td><td>증여의제이익</td><td>같은 항 제2호</td></tr>
<tr><td>그 밖의 합산배제증여재산(자금출처 증여추정 등)</td><td>증여재산가액 − <b>3천만 원</b></td><td>같은 항 제3호</td></tr>
</table></div>
<p>모든 경우 감정평가 수수료 공제는 따로 적용되고, 과세표준이 50만 원 미만이면 증여세를 부과하지 않습니다(같은 조 제1항·제2항).</p>

<h2>3. 윤○○ 님 사례 — 따로 계산합니다</h2>
<div class="tbl"><table>
<tr><th>구분</th><th>금액(원)</th></tr>
<tr><td>증여추정 재산가액</td><td>200,000,000</td></tr>
<tr><td>3천만 원 공제(합산배제증여재산)</td><td>△30,000,000</td></tr>
<tr><td>과세표준</td><td>170,000,000</td></tr>
<tr><td>산출세액(× 20% − 1천만 원)</td><td><b>24,000,000</b></td></tr>
</table></div>
<p>3년 전 받은 5천만 원과 <b>합치지 않고</b> 2억 원만 따로 계산합니다. 이미 증여재산공제를 다 쓰셨더라도 이 건에는 <b>3천만 원</b>을 빼 줍니다. 다만 세무서 조사로 과세되는 경우에는 신고세액공제가 없고 무신고·과소신고 가산세와 납부지연가산세가 더해질 수 있습니다.</p>
<p class="small">※ python으로 계산·검산했습니다. 가산세는 반영하지 않았습니다. 실제 증여추정 여부와 금액은 소명 자료에 따라 달라집니다.</p>

<h2>4. 상속세에서도 더하지 않습니다</h2>
<p>부모님이 돌아가시면 10년(상속인이 아닌 사람은 5년) 이내 증여재산을 상속세 과세가액에 더하는 것이 원칙입니다(법 제13조제1항, <a href="/column/15-prior-gift-inheritance-addition.html">칼럼 15</a>). 그러나 <b>합산배제증여재산은 여기에 포함하지 않습니다</b>(같은 조 제3항).</p>

<h2>5. 이렇게 점검하세요</h2>
<ul class="check">
<li>☐ 세무서에서 받은 과세 예고·결정 내용이 <b>어느 조문</b>의 증여인지 확인했다.</li>
<li>☐ 합산배제증여재산이라면 <b>다른 증여와 합산되지 않았는지</b> 계산 내역을 확인했다.</li>
<li>☐ 자금출처 소명 요청을 받았다면 <b>예금 거래내역·대출·소득 자료</b>로 최대한 출처를 입증했다.</li>
<li>☐ 상속세 신고 때 사전증여재산 목록에서 합산배제증여재산을 <b>빼고</b> 계산했다.</li>
</ul>
<p>합산배제증여재산은 대부분 세무조사나 소명 과정에서 나오는 만큼, 소명 요청을 받으셨다면 혼자 대응하시기보다 편하게 상담해 주세요.</p>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>세무서 소명 요청서·과세예고통지서</td><td>적용 조문·금액</td></tr>
<tr><td>예금 거래내역, 대출 약정서, 소득 증빙</td><td>자금 출처</td></tr>
<tr><td>최근 10년 증여세 신고서</td><td>합산 대상 구분</td></tr>
<tr><td>부동산·주식 취득 계약서</td><td>취득 시기·금액</td></tr>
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
<div class="cv-txt"><div class="kick">10년 합산의 예외</div><div class="t">합산하지 않는<br>증여가 있어요</div><div class="series">증여세 절세 series 9편</div></div>
{FT(1, False)}</div>''',
# 2 대화
f'''<div class="c dk bg-sky">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#1b5fa8">고객님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:820px"><div class="who">윤○○ 님</div><div class="say">예전 증여와<br><span class="mk">합쳐서</span><br>계산하나요?</div></div>
<div class="bub r" style="right:60px;top:690px;width:660px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">증여추정은<br><span class="hl">따로 계산</span>해요!</div></div>
<img class="ch" src="ch/smile-magnify.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#1b5fa8">어떤 증여? →</div>
{FT(2, False)}</div>''',
# 3 목록
f'''<div class="c bg-forest">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">합산하지 않는 대표 증여</div><div class="h1" style="margin-top:8px">합산배제증여재산</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#3d8bff">①</div><div class="tx">재산취득자금<br><span style="color:#1b5fa8">증여추정</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">②</div><div class="tx">명의신탁<br><span style="color:#c0392b">증여의제</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">③</div><div class="tx">가치 증가·상장 이익<br><span style="color:#1f8a57">일감몰아주기 등</span></div></div>
</div>
{FT(3, True, '상증법 제47조①')}</div>''',
# 4 OX
f'''<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:62px;font-weight:900;line-height:1.3;letter-spacing:-2px">합산배제 증여도<br>부모님 상속세에<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">10년 합산된다?</span></div>
<div class="ox x" style="left:60px;top:600px"></div>
<img class="ch" src="ch/wow-none.svg" style="left:470px;top:580px;width:480px">
<div class="note" style="top:1000px">정답은 <b class="hl" style="font-weight:900">X</b>! 상속세 과세가액에<br><b style="font-weight:900">더하는 증여재산에서 빠져요.</b></div>
{FT(4, True, '상증법 제13조③')}</div>''',
# 5 계산
f'''<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">취득자금 2억 원 증여추정 (가상 사례)</div><div class="h1" style="font-size:62px;margin-top:6px">증여세 계산</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>증여추정액</small><b style="color:#16213e">2억</b></div><div class="op">−</div><div class="bx"><small>공제</small><b style="color:#2fa36b">3천만</b></div></div>
<div class="total" style="top:610px"><small>산출세액 (과세표준 1.7억)</small><b>2,400만 원</b><span>3년 전 5천만 원 증여와 합산 안 함</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e"><b style="color:#e0463c">참고</b><br>· 가산세는 별도<br>· 소명 자료에 따라 달라짐</div>
{FT(5, True, '상증법 제45조·제55조')}</div>''',
# 6 숫자 타일
f'''<div class="c bg-orange">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#fff3c4;font-size:34px">합산배제 증여의</div><div class="h1" style="margin-top:8px">과세표준</div></div>
<div class="rows" style="top:390px">
 <div class="row"><div class="ic" style="background:#2fa36b">−3천</div><div class="tx">자금출처 추정 등<br><span style="color:#1f8a57">가액 − 3천만 원</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">전액</div><div class="tx">명의신탁<br><span style="color:#c0392b">재산가액 그대로</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">이익</div><div class="tx">일감·사업기회<br><span style="color:#1b5fa8">증여의제이익</span></div></div>
</div>
{FT(6, True, '상증법 제55조①')}</div>''',
# 7 상담 안내
_S217['CARDS'][6].replace('공익 출연 전에', '소명 요청을 받으셨다면').replace('<span class="hl">기한</span> 확인!', '<span class="hl">상담</span> 먼저!').replace('2026.11.27 현행', '2026.12.04 현행'),
]
