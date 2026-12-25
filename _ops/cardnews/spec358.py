import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]
CTA = runpy.run_path(os.path.join(_D, 'cta.py'))['CTA']

NUM = 358
SLUG = 'business-owner-tax-changes-2027-roundup'
CAT = '법인세·종합소득세'
DATE = '2026-12-25'
TITLE = '사장님이 꼭 알아야 할 2027년 세법 개정 한 장 정리 — 업무용승용차 감가상각 700만 원, 중소기업 특별세액감면 110% 가산 폐지, 창업감면·R&D·투자공제 지방우대권역, 카드 발행세액공제 1.3% 1년 연장, 현금영수증 의무업종 추가'
DESC = '2026년 12월 22일 공포된 개정 세법 중 개인사업자·중소법인 대표님께 영향이 큰 내용을 모았습니다. 업무용승용차 감가상각비 한도 700만 원(전기·수소차 1,000만 원, 2027년 이후 취득·임차분), 중소기업 특별세액감면 장수 성실 소기업 110% 가산 폐지·졸업 후 3년 감면, 2027년 창업분 창업감면 권역별 개편, R&D·통합투자 세액공제 지방우대권역 가중, 신용카드 등 발행세액공제 1.3%·1천만 원 2027년 말까지 연장, 음식점 의제매입 9/109 2028년 말까지, 현금영수증 의무발행업종 추가, 자기주식 취득 의제배당, 성실신고 확인비용 공제 추징 확대, 소형주택 임대 감면 축소. 각 항목은 개별 칼럼 링크로 확인. 2026-12-25 공포 법령 기준.'
OGDESC = '법인세법 제27조의2, 소득세법 제33조의2, 조특법 제6조·제7조·제10조·제24조·제126조의6, 부가세법 제46조 등(2026.12.22. 공포 개정)'
TAGS = ['사장님절세', '개인사업자', '법인세', '종합소득세', '2027세법개정', '부산세무사']
ALTS = ['사장님 2027 세법 개정 (표지)', '사장님 2027 세법 개정 (상담 질문)', '사장님 2027 세법 개정 (줄어드는 것)', '사장님 2027 세법 개정 (O·X 퀴즈)', '사장님 2027 세법 개정 (계산 예시)', '사장님 2027 세법 개정 (늘어나는 것)', '사장님 2027 세법 개정 (상담 안내)']

BODY = """<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
<b>2026년 12월 22일 공포된 개정 세법</b>에는 사장님들의 매년 세금에 직접 영향을 주는 내용이 많습니다. 대부분 <b>2027년 1월 1일 이후 시작하는 과세연도</b>(개인사업자는 2027년 귀속분, 2028년 5월 신고)부터 적용되므로, 새해 차량 구입·투자·채용 계획을 세우기 전에 한 번 훑어보시면 좋겠습니다. 그동안 하나씩 정리한 칼럼을 사장님 입장에서 한 장으로 모았습니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li><b>줄어드는 것</b>: 업무용승용차 감가상각 한도 <b>800만 → 700만 원</b>(2027년 취득분), 중소기업 특별세액감면 <b>110% 가산 폐지</b>, 등록 임대주택 1채 감면 축소.</li><li><b>늘어나거나 연장</b>: 지방 사업장 R&D·투자공제 <b>최대 1.5배</b>, 카드 발행세액공제 <b>1.3%·1천만 원 2027년 말까지</b>, 음식점 의제매입 <b>9/109 2028년 말까지</b>.</li><li><b>새로 챙길 것</b>: 2027년 창업 감면 <b>권역별</b>, 현금영수증 <b>의무업종 추가</b>, 회사가 주주 주식을 사면 <b>배당소득</b>.</li></ol>
<div class="small" style="margin-top:8px">(2026. 12. 22. 공포 소득세법·법인세법·부가가치세법·조세특례제한법 및 각 부칙 / 2026-12-25 공포 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"내년에 차도 바꾸고 기계도 사려는데, 세법 바뀐 것 중 저한테 해당되는 게 뭐가 있을까요?"</div>

<h2>1. 사장님 세금, 2027년부터 이렇게 달라집니다</h2>
<div class="tbl"><table>
<tr><th>항목</th><th>바뀌는 내용</th><th>자세히</th></tr>
<tr><td>업무용승용차</td><td>감가상각비 연 한도 일반 <b>700만 원</b>, 전기·수소차 1,000만 원(2027년 이후 취득·임차분, 그 전 차량은 800만 원)</td><td><a href="/column/326-business-car-depreciation-limit-7m-2027.html">칼럼 326</a></td></tr>
<tr><td>중소기업 특별세액감면</td><td>10년 이상 성실 소기업 110% 가산 폐지, 수도권 중기업 출판·공연기획 등 15%, 졸업 후 3년 감면</td><td><a href="/column/352-sme-special-tax-reduction-changes-2027.html">칼럼 352</a></td></tr>
<tr><td>창업중소기업 감면</td><td>2027년 이후 창업분 권역별: 일반 25~70%, 청년 50·75·100%</td><td><a href="/column/353-startup-sme-tax-reduction-regional-2027.html">칼럼 353</a></td></tr>
<tr><td>R&amp;D·통합투자 세액공제</td><td>공제율 × 지방우대권역 비율(100~150%)</td><td><a href="/column/354-rnd-investment-credit-regional-weight-2027.html">칼럼 354</a></td></tr>
<tr><td>국내생산세액공제(신설)</td><td>태양광·풍력·이차전지·반도체·핵심소재·AI로봇부품·전기차 적격품목을 국내 생산·판매하면 판매량 기준 공제(2027~2036년)</td><td><a href="/column/367-domestic-production-tax-credit-2027.html">칼럼 367</a></td></tr>
<tr><td>신용카드 등 발행세액공제·의제매입</td><td>1.3%·연 1천만 원 2027년 말까지, 음식점 개인 과표 2억 원 이하 9/109 2028년 말까지</td><td><a href="/column/331-vat-card-credit-deemed-input-extended.html">칼럼 331</a></td></tr>
<tr><td>현금영수증 의무발행업종</td><td>보육시설 운영업(인가 어린이집 제외)·그 외 기타 숙박업 추가</td><td><a href="/column/321-cash-receipt-mandatory-industries-2027.html">칼럼 321</a></td></tr>
<tr><td>자기주식</td><td>회사가 주주 주식을 사면 차익은 의제배당, 법인 처분손익은 자본거래, 불균등 거래는 증여세</td><td><a href="/column/346-treasury-stock-deemed-dividend-2027.html">칼럼 346</a>·<a href="/column/347-treasury-stock-uneven-gift-tax-2027.html">347</a></td></tr>
<tr><td>추계신고 시 감면 배제</td><td>장부 없이 추계로 신고하면 창업중소기업 감면 등 세액감면 배제(2027년 이후 개시 과세연도)</td><td><a href="/column/368-estimated-filing-startup-reduction-denied-2027.html">칼럼 368</a></td></tr>
<tr><td>성실신고 확인비용 공제</td><td>부정행위 과다신고도 전액 추징 대상</td><td><a href="/column/06-faithful-return-confirmation.html">칼럼 06</a></td></tr>
<tr><td>출산지원금</td><td>직원 임신 중 지급분도 비과세</td><td><a href="/column/350-childbirth-support-pregnancy-tax-free-2027.html">칼럼 350</a></td></tr>
</table></div>
<p class="small">※ 권역별 지역, 감면 업종 세부 등은 시행령으로 정합니다. 이 글을 쓰는 2026년 12월 25일 현재 관련 시행령 개정은 공포되지 않았습니다.</p>

<h2>2. 계산 예시 (가상 사례)</h2>
<p>카드·현금영수증 매출이 연 <b>5억 원</b>인 개인 음식점(직전 연도 공급가액 10억 원 이하 개인사업자)의 신용카드 등 발행세액공제는,</p>
<div class="tbl"><table>
<tr><th>구분</th><th>계산</th><th>공제액</th></tr>
<tr><td>2027년까지(1.3%, 한도 1천만 원)</td><td>5억 × 1.3%</td><td><b>650만 원</b></td></tr>
<tr><td>2028년부터(1%, 한도 500만 원)</td><td>5억 × 1% = 500만 원(한도 500만 원)</td><td>500만 원</td></tr>
</table></div>
<p class="small">※ python으로 계산·검산한 가상 사례입니다. 공제액은 납부세액을 한도로 하며, 공제 대상 사업자 요건은 부가가치세법 제46조에 따릅니다(<a href="/column/331-vat-card-credit-deemed-input-extended.html">칼럼 331</a>).</p>

<h2>3. 새해 계획 세우실 때</h2>
<ul class="check">
<li>☐ 법인·개인 차량은 <b>취득·임차 시점</b>(2026년 말 vs 2027년 초)에 따라 한도가 달라집니다.</li>
<li>☐ 10년 이상 사업하신 소기업 사장님은 2026년 귀속 신고 때 <b>110% 가산</b>을 꼭 챙기세요.</li>
<li>☐ 지방 사업장 투자·연구개발 계획이 있다면 시행령 공포 후 <b>권역</b>을 확인하세요.</li>
<li>☐ 회사가 대표·가족 지분을 사들이는 계획은 <b>2026년 안</b>과 <b>2027년 이후</b>의 세목이 다릅니다.</li>
</ul>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>사업자등록증·업종코드</td><td>감면 업종·권역</td></tr>
<tr><td>최근 결산서·신고서</td><td>감면·공제 현황</td></tr>
<tr><td>2027년 투자·차량·채용 계획</td><td>적용 시기·공제 비교</td></tr>
</table></div>
""" + _CTA

BASIS = '2026.12.25 공포 법령 기준'
def HD(): return '<div class="ver">2026 Ver.</div><div class="brand"><img src="mark.png">세무법인 인성</div>'
def FT(n, basis=True, law=''): return (f'<div class="basis">{law + " · " if law else ""}{BASIS}</div>' if basis else '') + f'<div class="pg">{n} / 7</div>'

CARDS = [
f"""<div class="c bg-orange">{HD()}
<div class="bokeh" style="left:90px;top:220px;width:120px;height:120px;background:#ffe3b0;opacity:.3"></div>
<div class="bokeh" style="left:860px;top:260px;width:90px;height:90px;background:#fff0c0;opacity:.35"></div>
<div class="cv-glow"></div>
<img class="ch" src="ch/wink-doc.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">사장님 필독</div><div class="t">2027년 세법 개정<br>한 장 정리</div><div class="series">법인세 절세 series 20편</div></div>
{FT(1, False)}</div>""",
f"""<div class="c dk bg-cream">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#a0522d">사장님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:840px"><div class="who">배○○ 사장님</div><div class="say">차도 바꾸고<br>기계도 사려는데<br><span class="mk">뭐가 바뀌죠?</span></div></div>
<div class="bub r" style="right:60px;top:690px;width:680px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">2027년부터<br><span class="hl">시점</span>이 중요해요</div></div>
<img class="ch" src="ch/smile-doc.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#a0522d">줄어드는 것 →</div>
{FT(2, False)}</div>""",
f"""<div class="c bg-navy">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">2027년부터</div><div class="h1" style="margin-top:8px">줄어드는 것</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#e0463c">①</div><div class="tx">업무용승용차 한도<br><span style="color:#c0392b">800만 → 700만 원</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">특별세액감면<br><span style="color:#1b5fa8">110% 가산 폐지</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">③</div><div class="tx">임대주택 1채 감면<br><span style="color:#1f8a57">75% → 50%</span></div></div>
</div>
{FT(3, True, '법인세법 제27조의2, 조특법 제7조·제96조')}</div>""",
f"""<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:60px;font-weight:900;line-height:1.3;letter-spacing:-2px">2026년에 산 법인차도<br>2027년부터 한도가<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">700만 원?</span></div>
<div class="ox x" style="left:60px;top:640px"></div>
<img class="ch" src="ch/wow-none.svg" style="left:470px;top:620px;width:460px">
<div class="note" style="top:1020px">정답은 <b class="hl" style="font-weight:900">X</b>! 2026년까지 산 차는<br><b style="font-weight:900">800만 원 그대로</b>예요.</div>
{FT(4, True, '법인세법 부칙 제7조')}</div>""",
f"""<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">카드매출 연 5억 원 음식점 (가상)</div><div class="h1" style="font-size:62px;margin-top:6px">카드 발행세액공제</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>2027년까지</small><b style="color:#2fa36b;font-size:58px">650만</b></div><div class="op">→</div><div class="bx"><small>2028년부터</small><b style="color:#ff5c8a;font-size:58px">500만</b></div></div>
<div class="total" style="top:610px"><small>2027년까지</small><b>1.3% · 1천만 원</b><span>1년 연장 확정</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e">납부세액<br><b style="color:#e0463c">범위에서 공제</b></div>
{FT(5, True, '부가세법 제46조')}</div>""",
f"""<div class="c bg-forest">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:34px">2027년부터</div><div class="h1" style="margin-top:8px">늘어나거나 새로</div></div>
<div class="rows" style="top:390px">
 <div class="row"><div class="ic" style="background:#2fa36b">①</div><div class="tx">지방 R&amp;D·투자<br><span style="color:#1f8a57">최대 1.5배</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">창업 감면<br><span style="color:#1b5fa8">권역별 25~100%</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">현금영수증<br><span style="color:#c0392b">의무업종 추가</span></div></div>
</div>
{FT(6, True, '조특법 제6조·제10조·제24조')}</div>""",
CTA('2027년 사업 계획,', '<span class="hl">세금</span>부터 점검하세요!', '2026.12.25'),
]
