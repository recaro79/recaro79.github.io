import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]

NUM = 237
SLUG = 'restaurant-deemed-input-tax-credit'
CAT = '부가가치세'
DATE = '2026-12-04'
TITLE = '음식점 사장님, 쌀·채소·고기 매입에도 부가세 공제가 있습니다 — 의제매입세액공제 개인 8/108(과세표준 2억 원 이하 9/109), 한도 과세표준의 60~75%, 9/109 우대율 2년 연장안 국회 통과(공포 전)'
DESC = '음식점이 부가세가 면제된 농·축·수·임산물을 사서 음식을 만들어 팔면 매입가액에 공제율을 곱한 금액을 매입세액으로 공제합니다. 개인 음식점은 8/108, 과세표준 2억 원 이하는 2026년 12월 31일까지 9/109이고(2026.12.2. 국회 본회의에서 2년 연장 의결, 공포 전), 법인은 6/106입니다. 공제 대상 매입액 한도는 2027년 말까지 개인 음식점 과세표준의 75%(1억 원 이하)·70%(2억 원 이하)·60%(2억 원 초과)입니다. 부가가치세법 제42조, 같은 법 시행령 제84조 기준. 2026-12-04 현행 법령 기준.'
OGDESC = '부가가치세법 제42조, 같은 법 시행령 제84조'
TAGS = ['의제매입세액공제', '음식점부가세', '부가가치세', '면세농산물', '자영업자', '부산세무사']
ALTS = ['의제매입세액공제 (표지)', '의제매입세액공제 (상담 질문)', '의제매입세액공제 (공제율)', '의제매입세액공제 (O·X 퀴즈)', '의제매입세액공제 (세금 계산)', '의제매입세액공제 (한도)', '의제매입세액공제 (상담 안내)']

BODY = '''<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
음식점 사장님들께서 부가세 신고 때 가장 많이 놓치시는 공제가 있습니다. 바로 <b>의제매입세액공제</b>입니다. 쌀·채소·생고기·생선처럼 <b>부가세가 붙지 않은 식재료</b>를 사서 음식을 만들어 파시면, 실제로 낸 부가세가 없어도 일정 비율을 낸 것으로 보고 부가세에서 빼 드립니다. 마침 지난 12월 2일 국회에서 소규모 개인 음식점 우대공제를 2년 연장하는 법안도 통과되었습니다. 오늘은 공제율과 한도를 쉽게 정리해 드리겠습니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li>면세 식재료 매입액 × 공제율을 부가세에서 공제합니다. 개인 음식점 <b>8/108</b>, 과세표준 <b>2억 원 이하는 9/109</b>(현행 2026년 12월 31일까지), 법인 음식점 <b>6/106</b>입니다.</li><li>공제받을 수 있는 매입액은 <b>해당 과세기간 과세표준의 75%</b>(1억 원 이하)·<b>70%</b>(2억 원 이하)·<b>60%</b>(2억 원 초과)까지입니다(2027년 말까지, 개인 음식점).</li><li>9/109 우대공제율을 <b>2년 연장</b>하는 부가가치세법 개정안이 <b>2026.12.2. 국회 본회의를 통과</b>했습니다. 아직 공포 전이라 확정 조문은 공포 후 다시 안내해 드리겠습니다.</li></ol>
<div class="small" style="margin-top:8px">(부가가치세법 제42조, 같은 법 시행령 제84조 / 2026-12-04 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"채소·고기는 계산서도 받고 카드로도 샀는데, 부가세 신고 때 공제가 되나요?"</div>

<h2>사례로 먼저 보겠습니다</h2>
<p>문○○ 사장님(가칭)은 부산에서 개인 한식당을 운영하십니다. 2026년 제1기(1~6월) 부가세 과세표준(매출 공급가액)은 <b>9천만 원</b>, 같은 기간 계산서·신용카드로 산 면세 식재료(쌀·채소·생고기·생선 등)는 <b>4천만 원</b>입니다.</p>
<p class="small">※ 이해를 돕기 위해 구성한 가상 사례입니다.</p>

<h2>1. 공제율</h2>
<div class="tbl"><table>
<tr><th>구분</th><th>공제율</th><th>근거</th></tr>
<tr><td>개인 음식점(과세표준 2억 원 이하)</td><td><b>9/109</b>(현행 2026년 12월 31일까지 · 2년 연장안 국회 통과, 공포 전)</td><td>부가가치세법 제42조제1항 표 제1호나목</td></tr>
<tr><td>개인 음식점(그 밖)</td><td><b>8/108</b></td><td>같은 목</td></tr>
<tr><td>법인 음식점 등</td><td>6/106</td><td>같은 표 제1호다목</td></tr>
<tr><td>과세유흥장소</td><td>2/102</td><td>같은 표 제1호가목</td></tr>
</table></div>
<p>공제 대상은 부가세가 면제된 농산물·축산물·수산물·임산물(1차 가공한 것과 소금 포함)입니다(시행령 제84조제1항). 계산서나 신용카드 매출전표 등 <b>증빙</b>이 있어야 하고, 부가세 신고 때 의제매입세액 공제신고서와 매입처별 계산서합계표 또는 신용카드매출전표등 수령명세서를 함께 냅니다(같은 조 제5항).</p>

<h2>2. 공제 한도(개인 음식점, 2027년 12월 31일까지)</h2>
<div class="tbl"><table>
<tr><th>해당 과세기간 과세표준</th><th>공제 대상 매입액 한도</th><th>근거</th></tr>
<tr><td>1억 원 이하</td><td>과세표준 × <b>75%</b></td><td>시행령 제84조제2항제2호가목</td></tr>
<tr><td>1억 원 초과 2억 원 이하</td><td>과세표준 × <b>70%</b></td><td>같은 호 나목</td></tr>
<tr><td>2억 원 초과</td><td>과세표준 × <b>60%</b></td><td>같은 호 다목</td></tr>
</table></div>
<p>한도를 넘는 식재료 매입액은 공제되지 않습니다. 법인 음식점은 과세표준의 50%가 한도입니다(같은 항 제1호).</p>

<h2>3. 문○○ 사장님 사례</h2>
<div class="tbl"><table>
<tr><th>구분</th><th>금액(원)</th></tr>
<tr><td>제1기 과세표준</td><td>90,000,000</td></tr>
<tr><td>매입액 한도(9천만 원 × 75%)</td><td>67,500,000</td></tr>
<tr><td>면세 식재료 매입액(한도 이내)</td><td>40,000,000</td></tr>
<tr><td>의제매입세액(4천만 원 × 9/109)</td><td><b>3,302,752</b></td></tr>
<tr><td>참고: 8/108이었다면</td><td>2,962,962</td></tr>
</table></div>
<p>반기마다 <b>약 330만 원</b>을 부가세에서 덜 내시게 되고, 우대공제율 덕분에 8/108보다 <b>약 34만 원</b> 더 공제됩니다.</p>
<p class="small">※ python으로 계산·검산했습니다(원 단위 미만 버림). 간이과세자는 의제매입세액공제를 적용받지 않습니다(<a href="/column/148-simplified-vat-taxpayer-2026.html">칼럼 148</a> 참고).</p>

<h2>4. 이렇게 점검하세요</h2>
<ul class="check">
<li>☐ 식재료를 살 때 <b>계산서·신용카드·현금영수증</b>으로 증빙을 남겼다.</li>
<li>☐ 가공식품(양념·통조림 등 부가세 과세 품목)과 <b>면세 식재료</b>를 구분했다.</li>
<li>☐ 이번 과세기간 과세표준으로 <b>한도(75%·70%·60%)</b>를 계산했다.</li>
<li>☐ 부가세 신고 때 <b>의제매입세액 공제신고서</b>를 함께 냈다.</li>
<li>☐ 2027년 이후 우대공제율은 개정 법률 <b>공포 내용</b>을 확인한다.</li>
</ul>
<p>음식점은 식재료비 비중이 커서 이 공제 하나로 부가세가 크게 달라집니다. 1월 부가세 확정신고 전에 편하게 상담해 주세요.</p>
<p class="small">개정 소식 출처: <a href="https://www.intn.co.kr/news/articleView.html?idxno=3000709" target="_blank" rel="noopener">日刊 NTN(2026.12.3.)</a>, <a href="https://www.taxtimes.co.kr/news/article.html?no=278078" target="_blank" rel="noopener">한국세정신문(2026.12.3.)</a> — 국회 본회의 의결 단계이며 공포·시행 전입니다.</p>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>매출 자료(카드·현금영수증·배달앱 정산서)</td><td>과세표준</td></tr>
<tr><td>식재료 매입 계산서·카드 내역</td><td>면세 매입액</td></tr>
<tr><td>직전 부가세 신고서</td><td>공제 적용 여부</td></tr>
<tr><td>사업자등록증</td><td>개인·법인, 업종 확인</td></tr>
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
<div class="cv-txt"><div class="kick">음식점 사장님 필독</div><div class="t">식재료 매입에도<br>부가세 공제!</div><div class="series">부가세·기타 series 4편</div></div>
{FT(1, False)}</div>''',
# 2 대화
f'''<div class="c dk bg-sky">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#1b5fa8">사장님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:820px"><div class="who">문○○ 사장님</div><div class="say">채소·고기는<br>부가세가 없는데<br><span class="mk">공제</span>가 되나요?</div></div>
<div class="bub r" style="right:60px;top:690px;width:660px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">네, <span class="hl">의제매입</span><br>세액공제가 있어요!</div></div>
<img class="ch" src="ch/smile-thumb.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#1b5fa8">공제율은? →</div>
{FT(2, False)}</div>''',
# 3 목록
f'''<div class="c bg-forest">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">음식점 의제매입</div><div class="h1" style="margin-top:8px">공제율</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#2fa36b">①</div><div class="tx">개인 · 2억 이하<br><span style="color:#1f8a57">9/109 (연장안 통과)</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">개인 · 그 밖<br><span style="color:#1b5fa8">8/108</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">법인 음식점<br><span style="color:#c0392b">6/106</span></div></div>
</div>
{FT(3, True, '부가가치세법 제42조')}</div>''',
# 4 OX
f'''<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:62px;font-weight:900;line-height:1.3;letter-spacing:-2px">식재료를 아무리<br>많이 사도<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">전부 공제된다?</span></div>
<div class="ox x" style="left:60px;top:600px"></div>
<img class="ch" src="ch/wow-none.svg" style="left:470px;top:580px;width:480px">
<div class="note" style="top:1000px">정답은 <b class="hl" style="font-weight:900">X</b>! 매입액은 과세표준의<br><b style="font-weight:900">60~75%까지만</b> 공제돼요.</div>
{FT(4, True, '부가가치세법 시행령 제84조②')}</div>''',
# 5 계산
f'''<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">반기 매출 9천만 · 식재료 4천만 (가상 사례)</div><div class="h1" style="font-size:62px;margin-top:6px">공제 계산</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>식재료 매입</small><b style="color:#16213e">4천만</b></div><div class="op">×</div><div class="bx"><small>공제율</small><b style="color:#2fa36b">9/109</b></div></div>
<div class="total" style="top:610px"><small>반기 의제매입세액</small><b>330만 원</b><span>8/108보다 약 34만 원 더 공제</span></div>
<img class="ch" src="ch/smile-piggy.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e"><b style="color:#e0463c">한도</b><br>· 9천만 × 75% = 6,750만<br>· 4천만은 한도 안</div>
{FT(5, True, '부가가치세법 제42조, 시행령 제84조')}</div>''',
# 6 숫자 타일
f'''<div class="c bg-orange">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#fff3c4;font-size:34px">개인 음식점 · 2027년 말까지</div><div class="h1" style="margin-top:8px">매입액 한도</div></div>
<div class="rows" style="top:390px">
 <div class="row"><div class="ic" style="background:#2fa36b">75%</div><div class="tx">과세표준 1억 이하<br><span style="color:#1f8a57">과세표준 × 75%</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">70%</div><div class="tx">2억 이하<br><span style="color:#1b5fa8">과세표준 × 70%</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">60%</div><div class="tx">2억 초과<br><span style="color:#c0392b">과세표준 × 60%</span></div></div>
</div>
{FT(6, True, '부가가치세법 시행령 제84조②')}</div>''',
# 7 상담 안내
_S217['CARDS'][6].replace('공익 출연 전에', '부가세 신고 전에').replace('<span class="hl">기한</span> 확인!', '<span class="hl">공제</span> 확인!').replace('2026.11.27 현행', '2026.12.04 현행'),
]
