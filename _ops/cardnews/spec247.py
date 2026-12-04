import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]

NUM = 247
SLUG = 'card-sales-vat-credit-1-3-percent'
CAT = '부가가치세'
DATE = '2026-12-04'
TITLE = '카드·현금영수증 매출이 많은 가게라면 부가세를 1.3% 덜 냅니다 — 신용카드 등 발행세액공제(연 1천만 원 한도, 현행 2026년 말까지), 1년 연장안 국회 통과(공포 전), 매출 10억 원 넘는 개인·법인은 제외'
DESC = '음식점·소매업 등 주로 소비자를 상대하는 개인사업자(직전 연도 사업장 공급가액 10억 원 이하)와 일정 간이과세자가 신용카드매출전표·현금영수증 등을 발급하면 발급금액의 1.3%(연 1천만 원 한도, 2026년 12월 31일까지)를 부가세 납부세액에서 공제합니다. 2027년부터는 현행 법률상 1%·연 500만 원이지만, 2026년 12월 2일 국회 본회의에서 1년 연장안이 통과되어 공포를 기다리고 있습니다. 공제액은 납부할 세액을 넘을 수 없습니다. 부가가치세법 제46조, 같은 법 시행령 제88조 기준. 2026-12-04 현행 법령 기준.'
OGDESC = '부가가치세법 제46조, 같은 법 시행령 제88조'
TAGS = ['신용카드발행세액공제', '부가가치세', '음식점', '소매업', '현금영수증', '부산세무사']
ALTS = ['카드 매출 세액공제 (표지)', '카드 매출 세액공제 (상담 질문)', '카드 매출 세액공제 (대상)', '카드 매출 세액공제 (O·X 퀴즈)', '카드 매출 세액공제 (세금 계산)', '카드 매출 세액공제 (한도)', '카드 매출 세액공제 (상담 안내)']

BODY = '''<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
식당·카페·미용실·소매점처럼 손님 대부분이 카드나 간편결제로 계산하는 가게라면, 부가세 신고 때 꼭 들어가는 공제가 있습니다. <b>신용카드 등 발행세액공제</b>입니다. 카드·현금영수증 매출의 <b>1.3%</b>를 부가세에서 빼 주는 제도로, 1년에 <b>최대 1천만 원</b>까지 줄어듭니다. 마침 12월 2일 국회에서 이 우대 공제를 1년 더 연장하는 법안도 통과되었습니다. 오늘은 대상과 계산법을 정리해 드리겠습니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li>주로 소비자를 상대하는 <b>개인사업자</b>(직전 연도 사업장 공급가액 <b>10억 원 이하</b>)가 카드·현금영수증 등을 발급하면 발급금액의 <b>1.3%</b>를 부가세에서 공제합니다(현행 <b>2026년 12월 31일까지</b>, 연 <b>1천만 원</b> 한도). 법인은 제외됩니다.</li><li>현행 법률상 2027년부터는 <b>1%·연 500만 원</b>이지만, 1.3%·1천만 원을 <b>1년 연장</b>하는 부가가치세법 개정안이 <b>2026.12.2. 국회 본회의를 통과</b>했습니다(공포 전).</li><li>공제액은 그 과세기간에 <b>납부할 세액을 넘을 수 없어</b> 환급되지는 않습니다.</li></ol>
<div class="small" style="margin-top:8px">(부가가치세법 제46조, 같은 법 시행령 제88조 / 2026-12-04 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"카드 매출이 대부분인데, 부가세 신고서에 '신용카드 발행세액공제'라는 게 있더라고요. 얼마나 줄어드나요?"</div>

<h2>사례로 먼저 보겠습니다</h2>
<p>부산에서 개인 음식점을 하는 최○○ 사장님(가칭)은 2026년 한 해 카드·현금영수증·간편결제 매출(부가세 포함 발급금액)이 <b>4억 원</b>입니다. 직전 연도 공급가액은 10억 원보다 훨씬 적습니다.</p>
<p class="small">※ 이해를 돕기 위해 구성한 가상 사례입니다.</p>

<h2>1. 누가 받을 수 있나요</h2>
<div class="tbl"><table>
<tr><th>구분</th><th>내용</th><th>근거</th></tr>
<tr><td>대상 업종</td><td>소매업·음식점업·숙박업 등 영수증 발급 대상 사업(주로 소비자 상대)</td><td>법 제46조제1항제1호가목, 시행령 제88조제2항</td></tr>
<tr><td>제외</td><td><b>법인사업자</b>, 직전 연도 사업장 공급가액이 <b>10억 원 초과</b>인 개인사업자</td><td>같은 목, 시행령 제88조제3항</td></tr>
<tr><td>간이과세자</td><td>세금계산서 발급 대상이 아닌 일정 간이과세자도 대상</td><td>같은 호 나목</td></tr>
<tr><td>대상 증빙</td><td>신용카드매출전표, 현금영수증, 직불·선불카드 영수증, 일정 간편결제(전자적 결제수단) 등</td><td>법 제46조제1항, 시행령 제88조제1항·제4항</td></tr>
</table></div>

<h2>2. 공제율과 한도</h2>
<div class="tbl"><table>
<tr><th>기간</th><th>공제율</th><th>연간 한도</th></tr>
<tr><td>현행 ~ 2026년 12월 31일</td><td><b>1.3%</b></td><td><b>1천만 원</b></td></tr>
<tr><td>2027년 이후(현행 법률)</td><td>1%</td><td>500만 원</td></tr>
<tr><td>2027년(국회 통과 개정안, 공포 전)</td><td colspan="2">1.3%·1천만 원 1년 연장 예정 — 공포되면 법령 원문으로 다시 안내</td></tr>
</table></div>

<h2>3. 최○○ 사장님 사례</h2>
<div class="tbl"><table>
<tr><th>구분</th><th>금액(원)</th></tr>
<tr><td>2026년 카드·현금영수증 등 발급금액</td><td>400,000,000</td></tr>
<tr><td>발행세액공제(× 1.3%)</td><td><b>5,200,000</b></td></tr>
<tr><td>연간 한도</td><td>10,000,000(한도 이내)</td></tr>
<tr><td>참고: 1%였다면</td><td>4,000,000</td></tr>
</table></div>
<p>1년에 <b>520만 원</b>의 부가세가 줄어듭니다. 다만 공제액이 그 과세기간 납부할 세액보다 크면 넘는 부분은 없어지므로(법 제46조제2항), 의제매입세액공제(<a href="/column/237-restaurant-deemed-input-tax-credit.html">칼럼 237</a>) 등과 함께 계산해 보셔야 합니다.</p>
<p class="small">※ python으로 계산·검산했습니다. 2026년 1기·2기 신고분 합계 기준이며, 각 신고 때 납부할 세액 한도 안에서만 공제됩니다.</p>

<h2>4. 이렇게 점검하세요</h2>
<ul class="check">
<li>☐ 우리 가게가 <b>법인이 아니고</b> 직전 연도 공급가액이 <b>10억 원 이하</b>인지 확인했다.</li>
<li>☐ 카드사·간편결제·배달앱 정산 자료로 <b>발급금액</b>을 빠짐없이 집계했다.</li>
<li>☐ 1월 2기 확정신고 때 <b>신용카드매출전표등 발행금액 집계표</b>를 함께 낸다.</li>
<li>☐ 2027년 공제율은 개정 법률 <b>공포 내용</b>을 확인한다.</li>
</ul>
<p>자주 보는 공제일수록 빠뜨리기 쉽습니다. 1월 부가세 신고 전에 편하게 상담해 주세요.</p>
<p class="small">개정 소식 출처: <a href="https://www.intn.co.kr/news/articleView.html?idxno=3000709" target="_blank" rel="noopener">日刊 NTN(2026.12.3.)</a>, <a href="https://www.taxtimes.co.kr/news/article.html?no=278078" target="_blank" rel="noopener">한국세정신문(2026.12.3.)</a> — 국회 본회의 의결 단계이며 공포·시행 전입니다.</p>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>카드사·간편결제·배달앱 매출 자료</td><td>발급금액</td></tr>
<tr><td>현금영수증 발급 내역</td><td>발급금액</td></tr>
<tr><td>직전 연도 부가세 신고서</td><td>10억 원 기준</td></tr>
<tr><td>매입 세금계산서·식재료 계산서</td><td>납부세액 계산</td></tr>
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
<img class="ch" src="ch/wow-calc.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">카드 매출 많은 사장님</div><div class="t">부가세에서<br>1.3% 빼 드려요</div><div class="series">부가세·기타 series 11편</div></div>
{FT(1, False)}</div>''',
# 2 대화
f'''<div class="c dk bg-sky">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#1b5fa8">사장님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:820px"><div class="who">최○○ 사장님</div><div class="say">카드 매출 4억,<br><span class="mk">부가세</span>가<br>얼마나 줄어요?</div></div>
<div class="bub r" style="right:60px;top:690px;width:660px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">1.3%,<br><span class="hl">520만 원</span>이요!</div></div>
<img class="ch" src="ch/smile-thumb.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#1b5fa8">누가 받나? →</div>
{FT(2, False)}</div>''',
# 3 목록
f'''<div class="c bg-forest">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">이런 사장님이 대상</div><div class="h1" style="margin-top:8px">공제 대상</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#3d8bff">①</div><div class="tx">음식점·소매 등<br><span style="color:#1b5fa8">소비자 상대 업종</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">②</div><div class="tx">개인사업자<br><span style="color:#1f8a57">직전 연도 10억 이하</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">법인사업자<br><span style="color:#c0392b">공제 대상 아님</span></div></div>
</div>
{FT(3, True, '부가가치세법 제46조①, 시행령 제88조')}</div>''',
# 4 OX
f'''<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:62px;font-weight:900;line-height:1.3;letter-spacing:-2px">공제액이 부가세보다<br>크면 남는 돈을<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">환급해 준다?</span></div>
<div class="ox x" style="left:60px;top:600px"></div>
<img class="ch" src="ch/wow-none.svg" style="left:470px;top:580px;width:480px">
<div class="note" style="top:1000px">정답은 <b class="hl" style="font-weight:900">X</b>! 납부할 세액을 넘는<br><b style="font-weight:900">부분은 없어져요.</b></div>
{FT(4, True, '부가가치세법 제46조②')}</div>''',
# 5 계산
f'''<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">카드·현금영수증 매출 4억 원 (가상 사례)</div><div class="h1" style="font-size:62px;margin-top:6px">공제 계산</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>발급금액</small><b style="color:#16213e">4억</b></div><div class="op">×</div><div class="bx"><small>공제율</small><b style="color:#2fa36b">1.3%</b></div></div>
<div class="total" style="top:610px"><small>2026년 발행세액공제</small><b>520만 원</b><span>연 1천만 원 한도 이내</span></div>
<img class="ch" src="ch/smile-piggy.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e"><b style="color:#e0463c">참고</b><br>· 1%였다면 400만 원<br>· 납부세액 한도 내 공제</div>
{FT(5, True, '부가가치세법 제46조')}</div>''',
# 6 숫자 타일
f'''<div class="c bg-orange">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#fff3c4;font-size:34px">연도별 공제율·한도</div><div class="h1" style="margin-top:8px">언제까지 1.3%?</div></div>
<div class="rows" style="top:390px">
 <div class="row"><div class="ic" style="background:#2fa36b">①</div><div class="tx">2026년<br><span style="color:#1f8a57">1.3% · 1천만 원</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">2027년 연장안<br><span style="color:#1b5fa8">국회 통과 · 공포 전</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">현행법상 2027년~<br><span style="color:#c0392b">1% · 500만 원</span></div></div>
</div>
{FT(6, True, '부가가치세법 제46조①3호')}</div>''',
# 7 상담 안내
_S217['CARDS'][6].replace('공익 출연 전에', '1월 부가세 신고 전에').replace('<span class="hl">기한</span> 확인!', '<span class="hl">공제</span> 확인!').replace('2026.11.27 현행', '2026.12.04 현행'),
]
