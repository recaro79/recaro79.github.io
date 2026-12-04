import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]

NUM = 234
SLUG = 'capital-gains-tax-installment-payment'
CAT = '양도소득세'
DATE = '2026-12-04'
TITLE = '양도세가 1천만 원을 넘으면 나눠 낼 수 있습니다 — 납부기한이 지난 뒤 2개월 안 분할납부, 2천만 원 이하는 1천만 원 초과분, 2천만 원 초과는 절반까지'
DESC = '거주자가 양도소득세 예정신고 또는 확정신고로 납부할 세액이 각각 1천만 원을 넘으면 그 일부를 납부기한이 지난 후 2개월 이내에 나눠 낼 수 있습니다. 나눠 낼 수 있는 금액은 납부할 세액이 2천만 원 이하이면 1천만 원을 넘는 금액, 2천만 원을 넘으면 세액의 50% 이하입니다. 소득세법 제105조·제106조·제111조·제112조, 같은 법 시행령 제175조 기준. 2026-12-04 현행 법령 기준.'
OGDESC = '소득세법 제112조, 같은 법 시행령 제175조'
TAGS = ['양도세분납', '분할납부', '예정신고', '양도소득세', '납부기한', '부산세무사']
ALTS = ['양도세 분할납부 (표지)', '양도세 분할납부 (상담 질문)', '양도세 분할납부 (O·X 퀴즈)', '양도세 분할납부 (분납 금액)', '양도세 분할납부 (세금 계산)', '양도세 분할납부 (확인할 점)', '양도세 분할납부 (상담 안내)']

BODY = '''<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
집이나 땅을 팔고 나면 잔금은 새 집 마련이나 대출 상환에 먼저 들어가는 경우가 많습니다. 그러다 보니 <b>"양도세를 한 번에 내기 빠듯한데, 나눠 낼 수는 없나요?"</b> 하는 질문을 자주 받습니다. 양도소득세는 납부할 세액이 <b>1천만 원을 넘으면</b> 일부를 <b>2개월 뒤에 나눠 낼 수 있습니다.</b> 오늘은 양도세 분할납부(분납)를 쉽게 정리해 드리겠습니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li>예정신고 또는 확정신고로 납부할 양도세가 <b>각각 1천만 원을 넘으면</b> 일부를 <b>납부기한이 지난 후 2개월 이내</b>에 나눠 낼 수 있습니다.</li><li>나눠 낼 수 있는 금액은 납부할 세액이 <b>2천만 원 이하면 1천만 원을 넘는 금액</b>, <b>2천만 원을 넘으면 세액의 50% 이하</b>입니다.</li><li>예정신고 기한은 <b>양도일이 속하는 달의 말일부터 2개월</b>(부동산 기준)이며, 지방소득세는 별도로 신고·납부합니다.</li></ol>
<div class="small" style="margin-top:8px">(소득세법 제105조·제106조·제111조·제112조, 같은 법 시행령 제175조 / 2026-12-04 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"양도세가 6천만 원 나온다는데, 잔금은 이미 새 집에 들어가서 한 번에 내기가 어렵습니다."</div>

<h2>사례로 먼저 보겠습니다</h2>
<p>오○○ 님(가칭)은 오래 가지고 계시던 상가를 팔고, 예정신고로 납부할 양도소득세가 <b>6천만 원</b>으로 계산되었습니다. 받은 잔금 대부분은 새 상가 계약금과 대출 상환에 쓰셔서, 한 번에 내기가 부담스러우신 상황입니다.</p>
<p class="small">※ 이해를 돕기 위해 구성한 가상 사례입니다.</p>

<h2>1. 분할납부 요건과 금액</h2>
<div class="tbl"><table>
<tr><th>구분</th><th>내용</th><th>근거</th></tr>
<tr><td>대상</td><td><b>거주자</b>로서 예정신고 납부세액 또는 확정신고 납부세액이 <b>각각 1천만 원 초과</b></td><td>법 제112조</td></tr>
<tr><td>분납 기한</td><td>납부기한이 지난 후 <b>2개월 이내</b></td><td>같은 조</td></tr>
<tr><td>납부할 세액 1천만 원 초과 ~ 2천만 원 이하</td><td><b>1천만 원을 넘는 금액</b>까지 분납</td><td>시행령 제175조제1호</td></tr>
<tr><td>납부할 세액 2천만 원 초과</td><td>세액의 <b>50% 이하</b> 금액까지 분납</td><td>같은 조 제2호</td></tr>
</table></div>
<p>예를 들어 납부할 세액이 <b>1,800만 원</b>이면 1천만 원은 기한 안에 내고 <b>800만 원</b>을 2개월 뒤에, <b>6천만 원</b>이면 <b>3천만 원</b>을 먼저 내고 나머지 3천만 원을 2개월 뒤에 낼 수 있습니다.</p>

<h2>2. 예정신고·확정신고 기한</h2>
<div class="tbl"><table>
<tr><th>구분</th><th>신고·납부 기한</th><th>근거</th></tr>
<tr><td>부동산 등 예정신고</td><td>양도일이 속하는 달의 말일부터 <b>2개월</b> 이내(부담부증여의 채무 부분은 3개월, 주식은 반기 말일부터 2개월)</td><td>법 제105조·제106조</td></tr>
<tr><td>확정신고</td><td>양도한 다음 해 <b>5월 1일 ~ 5월 31일</b></td><td>법 제110조·제111조</td></tr>
</table></div>
<p>한 해에 두 번 이상 양도하셨거나 예정신고를 하지 않으셨다면 다음 해 5월 확정신고가 필요하고, 이때 납부할 세액이 1천만 원을 넘으면 확정신고분도 분납할 수 있습니다. 예정신고·확정신고 일정은 <a href="/column/50-capital-gains-preliminary-return.html">칼럼 50</a>에서 자세히 다뤘습니다. 기한이 토요일·일요일·공휴일이면 그다음 날이 기한이 됩니다(국세기본법 제5조).</p>

<h2>3. 오○○ 님 사례</h2>
<div class="tbl"><table>
<tr><th>구분</th><th>금액(원)</th></tr>
<tr><td>예정신고 납부할 양도소득세</td><td>60,000,000</td></tr>
<tr><td>분납 가능 금액(2천만 원 초과 → 50% 이하)</td><td>30,000,000</td></tr>
<tr><td>예정신고 납부기한까지 낼 금액</td><td><b>30,000,000</b></td></tr>
<tr><td>납부기한 후 2개월 이내에 낼 금액</td><td><b>30,000,000</b></td></tr>
</table></div>
<p>분납은 법에서 허용하는 납부 방법이므로, 정해진 분납 기한 안에 내시면 그 부분에 납부지연가산세가 붙지 않습니다. 다만 <b>분납 기한을 넘기면</b> 그때부터 납부지연가산세가 붙으니 날짜를 꼭 챙기셔야 합니다.</p>
<p class="small">※ python으로 계산·검산했습니다. 양도소득분 지방소득세(양도세의 10%)는 시·군·구에 별도로 신고·납부합니다(<a href="/column/174-capital-gains-local-income-tax.html">칼럼 174</a>).</p>

<h2>4. 이렇게 점검하세요</h2>
<ul class="check">
<li>☐ 납부할 양도세가 <b>1천만 원을 넘는지</b> 확인했다.</li>
<li>☐ 신고서를 낼 때 <b>분납할 세액</b>을 함께 적어 신청했다.</li>
<li>☐ 1차 납부기한과 <b>2개월 뒤 분납 기한</b>을 달력에 표시했다.</li>
<li>☐ 지방소득세 신고·납부도 따로 챙겼다.</li>
<li>☐ 감면을 받는다면 농어촌특별세 등 함께 낼 세금도 확인했다(<a href="/column/179-rural-special-tax-on-reduction.html">칼럼 179</a>).</li>
</ul>
<p>잔금 사용 계획과 세금 납부 일정을 함께 세우시면 훨씬 수월합니다. 매도 전에 편하게 상담해 주세요.</p>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>매매계약서(양도·취득)</td><td>양도가액·취득가액·잔금일</td></tr>
<tr><td>취득세·중개수수료 등 영수증</td><td>필요경비</td></tr>
<tr><td>같은 해 다른 양도 내역</td><td>합산·확정신고 여부</td></tr>
<tr><td>잔금 사용 계획</td><td>납부·분납 일정</td></tr>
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
<div class="cv-txt"><div class="kick">양도세 1천만 원 넘으면</div><div class="t">2개월 뒤에<br>나눠 낼 수 있어요</div><div class="series">양도세 절세 series 22편</div></div>
{FT(1, False)}</div>''',
# 2 대화
f'''<div class="c dk bg-sky">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#1b5fa8">매도인의 질문</div>
<div class="bub" style="left:60px;top:240px;width:820px"><div class="who">오○○ 님</div><div class="say">양도세 6천만 원,<br><span class="mk">나눠 내도</span><br>되나요?</div></div>
<div class="bub r" style="right:60px;top:690px;width:660px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">절반은<br><span class="hl">2개월 뒤</span>에 내세요!</div></div>
<img class="ch" src="ch/smile-thumb.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#1b5fa8">퀴즈로 확인 →</div>
{FT(2, False)}</div>''',
# 3 OX
f'''<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:62px;font-weight:900;line-height:1.3;letter-spacing:-2px">양도세 분납은<br>5월 확정신고 때만<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">할 수 있다?</span></div>
<div class="ox x" style="left:60px;top:600px"></div>
<img class="ch" src="ch/wow-none.svg" style="left:470px;top:580px;width:480px">
<div class="note" style="top:1000px">정답은 <b class="hl" style="font-weight:900">X</b>! <b style="font-weight:900">예정신고</b> 납부세액도<br>1천만 원을 넘으면 분납할 수 있어요.</div>
{FT(3, True, '소득세법 제112조')}</div>''',
# 4 숫자 타일
f'''<div class="c bg-forest">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">얼마까지 나눠 낼까?</div><div class="h1" style="margin-top:8px">분납 가능 금액</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#3d8bff">①</div><div class="tx">1천만 원 이하<br><span style="color:#1b5fa8">분납 안 됨</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">②</div><div class="tx">2천만 원 이하<br><span style="color:#1f8a57">1천만 원 넘는 금액</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">2천만 원 초과<br><span style="color:#c0392b">세액의 절반까지</span></div></div>
</div>
{FT(4, True, '소득세법 시행령 제175조')}</div>''',
# 5 계산
f'''<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">납부할 양도세 6천만 원 (가상 사례)</div><div class="h1" style="font-size:62px;margin-top:6px">나눠 내기</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>기한 안에</small><b style="color:#16213e">3천만</b></div><div class="op">+</div><div class="bx"><small>2개월 뒤</small><b style="color:#2fa36b">3천만</b></div></div>
<div class="total" style="top:610px"><small>분납 기한 안에 내면</small><b>가산세 없음</b><span>분납 기한을 넘기면 납부지연가산세</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e"><b style="color:#e0463c">참고</b><br>· 지방소득세 10%는 별도<br>· 신고서에 분납세액 기재</div>
{FT(5, True, '소득세법 제112조, 시행령 제175조')}</div>''',
# 6 확인
f'''<div class="c bg-orange">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#fff3c4;font-size:34px">양도세 신고 전에 확인!</div><div class="h1" style="margin-top:8px">체크 포인트</div></div>
<div class="rows" style="top:390px">
 <div class="row"><div class="ic" style="background:#2fa36b">①</div><div class="tx">예정신고 기한<br><span style="color:#1f8a57">양도 달 말일 + 2개월</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">분납 기한<br><span style="color:#1b5fa8">납부기한 + 2개월</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">지방소득세<br><span style="color:#c0392b">따로 신고·납부</span></div></div>
</div>
{FT(6, True, '소득세법 제105조·제112조')}</div>''',
# 7 상담 안내
_S217['CARDS'][6].replace('공익 출연 전에', '부동산 매도 전에').replace('<span class="hl">기한</span> 확인!', '<span class="hl">납부 일정</span> 확인!').replace('2026.11.27 현행', '2026.12.04 현행'),
]
