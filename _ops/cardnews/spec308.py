import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]

NUM = 308
SLUG = 'individual-e-tax-invoice-obligation'
CAT = '부가가치세'
DATE = '2026-12-11'
TITLE = '개인사업자 전자세금계산서 의무 — 올해 매출(면세 포함) 8천만 원을 넘으면 2027년 7월 1일부터 의무 발급, 종이 발급 1%·미발급 2% 가산세, 다음 날까지 전송, 3억 원 미만은 건당 200원 세액공제(2027년 말까지)'
DESC = '직전 연도 사업장별 공급가액(면세공급가액 포함) 합계가 8천만 원 이상인 개인사업자는 그다음 해 7월 1일(제2기 과세기간 시작일)부터 전자세금계산서를 발급해야 합니다. 의무자가 종이 세금계산서를 발급하면 공급가액의 1%, 아예 발급하지 않으면 2% 가산세가 붙고, 발급 다음 날까지 국세청에 전송하지 않으면 0.3~0.5% 가산세가 있습니다. 직전 연도 공급가액 3억 원 미만 개인사업자 등은 건당 200원(연 100만 원 한도) 세액공제를 2027년 말까지 받습니다. 2026-12-11 현행 법령 기준.'
OGDESC = '부가세법 제32조·제47조·제60조, 시행령 제68조·제89조'
TAGS = ['전자세금계산서', '개인사업자', '8천만원', '세금계산서가산세', '부가가치세', '부산세무사']
ALTS = ['개인사업자 전자세금계산서 (표지)', '개인사업자 전자세금계산서 (상담 질문)', '개인사업자 전자세금계산서 (대상·시기)', '개인사업자 전자세금계산서 (O·X 퀴즈)', '개인사업자 전자세금계산서 (가산세)', '개인사업자 전자세금계산서 (세액공제)', '개인사업자 전자세금계산서 (상담 안내)']

BODY = '''<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
매출이 늘어나는 개인사업자 사장님께 꼭 알려 드려야 할 것이 <b>전자세금계산서 의무</b>입니다. <b>"저는 지금까지 종이로 발급했는데, 언제부터 전자로 해야 하나요?"</b> 올해 매출이 기준을 넘으면 <b>내년 7월 1일부터</b> 전자세금계산서를 발급해야 하고, 종이로 발급하면 가산세가 붙습니다. 오늘은 대상·시기·가산세를 정리해 드리겠습니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li>직전 연도 사업장별 공급가액(<b>면세 포함</b>) 합계가 <b>8천만 원 이상</b>인 개인사업자는 그다음 해 <b>7월 1일부터</b> 전자세금계산서 의무 발급 대상입니다.</li><li>의무자가 <b>종이로 발급하면 1%</b>, <b>발급하지 않으면 2%</b> 가산세이고, 발급 <b>다음 날까지 전송</b>하지 않으면 0.3~0.5% 가산세가 있습니다.</li><li>직전 연도 공급가액 <b>3억 원 미만</b>(또는 신규) 개인사업자는 전자 발급 <b>건당 200원</b>(연 100만 원 한도)을 부가세에서 공제받습니다(2027년 말까지).</li></ol>
<div class="small" style="margin-top:8px">(부가가치세법 제32조·제47조·제60조②, 같은 법 시행령 제68조·제89조 / 2026-12-11 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"올해 매출이 9천만 원 정도 될 것 같습니다. 세금계산서를 계속 종이로 써도 되나요?"</div>

<h2>1. 대상과 시작 시기</h2>
<div class="tbl"><table>
<tr><th>구분</th><th>내용</th><th>근거</th></tr>
<tr><td>대상</td><td>직전 연도 <b>사업장별</b> 재화·용역 공급가액(면세공급가액 포함) 합계 <b>8천만 원 이상</b> 개인사업자(그 뒤 8천만 원 미만이 되어도 계속 대상)</td><td>시행령 제68조①</td></tr>
<tr><td>시작</td><td>8천만 원 이상인 해의 <b>다음 해 제2기 과세기간 시작일(7월 1일)</b>부터</td><td>시행령 제68조②</td></tr>
<tr><td>수정신고·경정으로 넘은 경우</td><td>수정신고 등을 한 날이 속하는 과세기간의 다음 과세기간부터</td><td>시행령 제68조② 단서</td></tr>
<tr><td>통지</td><td>세무서가 시작 1개월 전까지 통지. 통지를 못 받았다면 통지서를 받은 달의 다다음 달 1일부터</td><td>시행령 제68조③④</td></tr>
<tr><td>전송 기한</td><td>발급일의 <b>다음 날</b>까지 국세청에 전송</td><td>시행령 제68조⑦</td></tr>
</table></div>
<p class="small">※ 예: 2026년 공급가액이 9천만 원이면 <b>2027년 7월 1일</b>부터 의무 발급 대상입니다. 의무 대상이 아니어도 전자세금계산서를 발급할 수 있습니다(법 제32조⑤).</p>

<h2>2. 가산세</h2>
<div class="tbl"><table>
<tr><th>상황</th><th>가산세(공급가액 기준)</th><th>예: 공급가액 1천만 원</th></tr>
<tr><td>의무자가 발급시기에 <b>종이 세금계산서</b>를 발급</td><td>1%</td><td>100,000원</td></tr>
<tr><td>확정신고기한까지 <b>발급하지 않음</b></td><td>2%</td><td>200,000원</td></tr>
<tr><td>발급시기가 지나 확정신고기한까지 <b>늦게 발급</b></td><td>1%</td><td>100,000원</td></tr>
<tr><td>전송 기한 후 확정신고기한까지 <b>늦게 전송</b></td><td>0.3%</td><td>30,000원</td></tr>
<tr><td>확정신고기한까지 <b>전송하지 않음</b></td><td>0.5%</td><td>50,000원</td></tr>
</table></div>
<p class="small">※ 부가가치세법 제60조②1~4호. python으로 계산·검산했습니다. 세금계산서 발급 시기와 지연 발급은 <a href="/column/246-tax-invoice-late-issuance-penalty.html">칼럼 246</a>, 수정 발급은 <a href="/column/288-amended-tax-invoice-reasons-dates.html">칼럼 288</a>을 참고하세요.</p>

<h2>3. 전자 발급 세액공제(소규모 사업자)</h2>
<div class="tbl"><table>
<tr><th>구분</th><th>내용</th></tr>
<tr><td>대상</td><td>직전 연도 사업장별 공급가액(면세 포함) <b>3억 원 미만</b> 개인사업자, 해당 연도 신규 개인사업자</td></tr>
<tr><td>금액</td><td>전자세금계산서 발급(기한 내 전송분) <b>건당 200원</b>, 연간 <b>100만 원</b> 한도</td></tr>
<tr><td>기한</td><td><b>2027년 12월 31일</b>까지 발급분</td></tr>
<tr><td>신청</td><td>부가세 신고 때 전자세금계산서 발급세액공제신고서 제출</td></tr>
</table></div>
<p class="small">※ 부가가치세법 제47조, 시행령 제89조. 예를 들어 1년에 300건을 발급·전송하면 6만 원을 공제받습니다.</p>

<h2>4. 준비하실 일</h2>
<ul class="check">
<li>☐ 올해 <b>사업장별</b> 공급가액(면세 포함)이 8천만 원을 넘는지 확인했다.</li>
<li>☐ 홈택스 전자세금계산서 발급용 <b>인증서</b>를 준비했다.</li>
<li>☐ 거래처에 내년 7월부터 <b>전자 발급</b>으로 바뀐다고 알렸다.</li>
<li>☐ 부가세 신고 때 <b>세액공제</b> 신청을 빠뜨리지 않았다.</li>
</ul>
<p>전자세금계산서는 한 번 익숙해지면 오히려 편합니다. 발급 방법이 처음이시면 편하게 문의해 주세요.</p>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>올해 부가세 신고서·매출 자료</td><td>8천만 원 기준</td></tr>
<tr><td>사업자등록증(사업장별)</td><td>사업장 구분</td></tr>
<tr><td>최근 발급한 세금계산서</td><td>발급·전송 방식</td></tr>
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
<img class="ch" src="ch/wink-doc.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">개인사업자 전자세금계산서</div><div class="t">매출 8천만 원 넘으면<br>내년 7월부터 전자로</div><div class="series">부가세·기타 series 22편</div></div>
{FT(1, False)}</div>''',
# 2 대화
f'''<div class="c dk bg-cream">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#a0522d">사장님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:820px"><div class="who">정○○ 사장님</div><div class="say">올해 매출 <span class="mk">9천만 원</span>,<br>계속 종이로<br>발급해도 되나요?</div></div>
<div class="bub r" style="right:60px;top:690px;width:660px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">2027년 7월부터는<br><span class="hl">전자 발급</span> 의무예요</div></div>
<img class="ch" src="ch/smile-doc.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#a0522d">대상 보기 →</div>
{FT(2, False)}</div>''',
# 3 대상·시기
f'''<div class="c bg-forest">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">개인사업자</div><div class="h1" style="margin-top:8px">대상과 시기</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#2fa36b">①</div><div class="tx">직전 연도 공급가액<br><span style="color:#1f8a57">면세 포함 8천만 원↑</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">다음 해<br><span style="color:#1b5fa8">7월 1일부터 의무</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">발급 다음 날까지<br><span style="color:#c0392b">국세청 전송</span></div></div>
</div>
{FT(3, True, '부가가치세법 시행령 제68조①②⑦')}</div>''',
# 4 OX
f'''<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:62px;font-weight:900;line-height:1.3;letter-spacing:-2px">다음 해 매출이<br>8천만 원 밑이면<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">의무가 풀린다?</span></div>
<div class="ox x" style="left:60px;top:600px"></div>
<img class="ch" src="ch/wow-none.svg" style="left:470px;top:580px;width:480px">
<div class="note" style="top:1000px">정답은 <b class="hl" style="font-weight:900">X</b>! 한 번 대상이 되면<br><b style="font-weight:900">8천만 원 미만이 돼도 계속</b>이에요.</div>
{FT(4, True, '부가가치세법 시행령 제68조①')}</div>''',
# 5 가산세
f'''<div class="c bg-night">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:34px">공급가액 기준</div><div class="h1" style="margin-top:8px">가산세</div></div>
<div class="rows" style="top:390px">
 <div class="row"><div class="ic" style="background:#3d8bff">1%</div><div class="tx">의무자가<br><span style="color:#1b5fa8">종이로 발급</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">2%</div><div class="tx">아예<br><span style="color:#c0392b">발급하지 않음</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">0.3</div><div class="tx">늦게 전송 0.3%<br><span style="color:#1f8a57">미전송 0.5%</span></div></div>
</div>
{FT(5, True, '부가가치세법 제60조②1~4호')}</div>''',
# 6 세액공제
f'''<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">직전 연도 3억 원 미만·신규 개인사업자</div><div class="h1" style="font-size:62px;margin-top:6px">전자 발급 혜택</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>건당</small><b style="color:#2fa36b;font-size:60px">200원</b></div><div class="op">×</div><div class="bx"><small>연 300건</small><b style="color:#ff5c8a;font-size:60px">6만 원</b></div></div>
<div class="total" style="top:610px"><small>부가세에서 공제</small><b>연 100만 원 한도</b><span>2027년 12월 31일 발급분까지</span></div>
<img class="ch" src="ch/smile-piggy.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e"><b style="color:#e0463c">조건</b><br>기한 안에 국세청에<br>전송한 건만</div>
{FT(6, True, '부가가치세법 제47조, 시행령 제89조')}</div>''',
# 7 상담 안내
_S217['CARDS'][6].replace('공익 출연 전에', '7월 전에').replace('<span class="hl">기한</span> 확인!', '<span class="hl">전자 발급</span> 준비!').replace('2026.11.27 현행', '2026.12.11 현행'),
]
