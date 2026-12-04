import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]

NUM = 255
SLUG = 'multi-home-acquisition-tax-surcharge'
CAT = '취득세'
DATE = '2026-12-04'
TITLE = '집을 한 채 더 사실 때 취득세 — 조정대상지역 밖은 3주택째부터 8%, 4주택째부터 12%(조정지역은 2주택 8%·3주택 12%), 일시적 2주택은 3년 안 처분, 지방 공시가격 2억 원 이하 주택은 중과 제외'
DESC = '주택을 유상으로 취득할 때 1세대 2주택(일시적 2주택 제외)으로 조정대상지역 주택을 사거나 조정대상지역 밖에서 3주택째를 사면 8%, 조정대상지역에서 3주택 이상·그 밖의 지역에서 4주택 이상이면 12%, 법인은 12% 취득세율이 적용됩니다. 이사 등으로 새 집을 사고 3년(둘 다 조정대상지역이면 2년) 안에 종전 주택을 팔면 일시적 2주택으로 중과하지 않고, 수도권 밖 시가표준액 2억 원 이하 주택(정비구역 등 제외)과 2026년 중 취득하는 지방 준공 후 미분양 아파트(85㎡·6억 원 이하) 등은 중과 대상이 아닙니다. 지방세법 제11조·제13조의2, 같은 법 시행령 제28조의2·제28조의5 기준. 2026-12-04 현행 법령 기준.'
OGDESC = '지방세법 제13조의2, 같은 법 시행령 제28조의2·제28조의5'
TAGS = ['취득세중과', '다주택자', '일시적2주택', '조정대상지역', '취득세', '부산세무사']
ALTS = ['다주택 취득세 중과 (표지)', '다주택 취득세 중과 (상담 질문)', '다주택 취득세 중과 (세율표)', '다주택 취득세 중과 (O·X 퀴즈)', '다주택 취득세 중과 (세금 계산)', '다주택 취득세 중과 (중과 제외)', '다주택 취득세 중과 (상담 안내)']

BODY = '''<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
"집을 하나 더 사려는데 취득세가 1%인 줄 알았더니 8%라고 하네요." 집을 늘리실 때 가장 많이 놀라시는 세금이 <b>취득세 중과</b>입니다. 같은 가격의 집이라도 <b>몇 번째 주택인지</b>, <b>조정대상지역인지</b>에 따라 세율이 1%에서 12%까지 달라집니다. 다만 이사 때문에 잠시 두 채가 되는 <b>일시적 2주택</b>이나 <b>지방의 저가 주택</b>은 중과하지 않습니다. 오늘은 그 기준을 쉽게 정리해 드리겠습니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li>조정대상지역 <b>밖</b>에서는 <b>3주택째 8%, 4주택째부터 12%</b>, 조정대상지역 <b>안</b>에서는 <b>2주택째 8%, 3주택째부터 12%</b>, 법인은 <b>12%</b>입니다(그 밖에는 1~3%).</li><li>이사 등으로 새 집을 사고 <b>3년</b>(종전·신규 주택이 모두 조정대상지역이면 <b>2년</b>) 안에 종전 주택을 팔면 <b>일시적 2주택</b>으로 중과하지 않습니다.</li><li>수도권 밖 <b>시가표준액 2억 원 이하</b> 주택(정비구역 등 제외), 2026년 중 취득하는 <b>지방 준공 후 미분양 아파트</b>(85㎡·6억 원 이하) 등은 중과 대상이 아닙니다.</li></ol>
<div class="small" style="margin-top:8px">(지방세법 제11조·제13조의2, 시행령 제28조의2·제28조의5 / 2026-12-04 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"부산에 집이 두 채 있는데, 투자용으로 5억 원짜리 아파트를 한 채 더 사면 취득세가 얼마인가요?"</div>

<h2>사례로 먼저 보겠습니다</h2>
<p>임○○ 님(가칭) 세대는 부산에 주택 두 채를 가지고 있습니다. 세 번째로 <b>5억 원</b> 아파트(조정대상지역 아님, 시가표준액 2억 원 초과)를 사려고 하십니다. 다른 방법으로, 기존 집 한 채를 먼저 팔고 사는 경우와도 비교해 보려 합니다.</p>
<p class="small">※ 이해를 돕기 위해 구성한 가상 사례입니다. 부산 지역의 조정대상지역 지정 여부는 취득일 기준으로 확인해야 합니다(<a href="/column/186-busan-adjusted-area-residence-requirement.html">칼럼 186</a>).</p>

<h2>1. 주택 유상취득 세율</h2>
<div class="tbl"><table>
<tr><th>취득 후 주택 수(1세대)</th><th>조정대상지역 밖</th><th>조정대상지역 안</th></tr>
<tr><td>1주택</td><td>1~3%</td><td>1~3%</td></tr>
<tr><td>2주택</td><td>1~3%</td><td><b>8%</b>(일시적 2주택은 1~3%)</td></tr>
<tr><td>3주택</td><td><b>8%</b></td><td><b>12%</b></td></tr>
<tr><td>4주택 이상</td><td><b>12%</b></td><td><b>12%</b></td></tr>
<tr><td>법인</td><td colspan="2"><b>12%</b></td></tr>
</table></div>
<p class="small">근거: 지방세법 제13조의2제1항(표준세율 4% + 중과기준세율 2%의 200% 또는 400%), 제11조제1항제8호(6억 원 이하 1%, 9억 원 초과 3%, 그 사이는 가액에 따라). 지방교육세·농어촌특별세는 별도입니다.</p>

<h2>2. 중과하지 않는 경우</h2>
<div class="tbl"><table>
<tr><th>구분</th><th>내용</th><th>근거</th></tr>
<tr><td>일시적 2주택</td><td>주택·입주권·분양권·오피스텔 1개를 가진 1세대가 이사·학업·취업 등으로 새 주택을 사고 <b>3년</b>(둘 다 조정대상지역이면 <b>2년</b>) 안에 종전 주택등을 처분</td><td>시행령 제28조의5</td></tr>
<tr><td>지방 저가 주택</td><td>수도권 밖 <b>시가표준액 2억 원 이하</b>(수도권 1억 원 이하). 정비구역·소규모주택정비 사업시행구역 주택은 제외</td><td>시행령 제28조의2제1호</td></tr>
<tr><td>지방 미분양 아파트</td><td>수도권 밖, 준공 후 미분양, 전용 85㎡·취득가 6억 원 이하 아파트를 <b>2026년 1월 1일~12월 31일</b> 최초 유상승계취득</td><td>같은 조 제17호</td></tr>
<tr><td>그 밖</td><td>지정문화유산 주택, 농어촌주택 요건 충족 주택, 가정어린이집용 주택 등</td><td>같은 조 각 호</td></tr>
</table></div>

<h2>3. 임○○ 님 사례</h2>
<div class="tbl"><table>
<tr><th>구분</th><th>그대로 3주택째 취득</th><th>먼저 1채 팔고 2주택째 취득</th></tr>
<tr><td>취득가액</td><td>500,000,000</td><td>500,000,000</td></tr>
<tr><td>세율(조정대상지역 밖)</td><td>8%</td><td>1%</td></tr>
<tr><td>취득세(본세)</td><td><b>40,000,000</b></td><td><b>5,000,000</b></td></tr>
</table></div>
<p>주택 수 하나 차이로 취득세 본세가 <b>3,500만 원</b> 달라집니다. 만약 사려는 집이 지방의 시가표준액 2억 원 이하 주택이라면 3주택째라도 중과되지 않습니다.</p>
<p class="small">※ python으로 계산·검산했습니다. 취득세 본세만 계산했고 지방교육세 등은 반영하지 않았습니다. 양도소득세 다주택 중과는 <a href="/column/111-multi-home-surcharge-resumed.html">칼럼 111</a>을 참고해 주세요.</p>

<h2>4. 이렇게 점검하세요</h2>
<ul class="check">
<li>☐ 세대원 전체의 <b>주택·분양권·입주권·주거용 오피스텔</b> 보유 현황을 확인했다.</li>
<li>☐ 사려는 주택의 <b>조정대상지역</b> 여부와 <b>시가표준액</b>을 확인했다.</li>
<li>☐ 일시적 2주택이라면 종전 주택 <b>처분 기한(3년 또는 2년)</b>을 달력에 적었다.</li>
<li>☐ 매수 순서(먼저 팔고 살지)를 바꾸면 세금이 달라지는지 비교했다.</li>
</ul>
<p>집을 늘리실 때는 계약서에 도장 찍기 전에 취득세부터 계산해 보셔야 합니다. 편하게 상담해 주세요.</p>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>세대원 주택·분양권·입주권 보유 내역</td><td>주택 수</td></tr>
<tr><td>매매계약서(예정)</td><td>취득가액·잔금일</td></tr>
<tr><td>공동주택가격·개별주택가격 확인서</td><td>시가표준액</td></tr>
<tr><td>종전 주택 매도 계획</td><td>일시적 2주택 기한</td></tr>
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
<img class="ch" src="ch/wow-calc.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">집 한 채 더 사기 전에</div><div class="t">취득세 1%가<br>8%·12%로?</div><div class="series">부가세·기타 series 15편</div></div>
{FT(1, False)}</div>''',
# 2 대화
f'''<div class="c dk bg-sky">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#1b5fa8">투자자의 질문</div>
<div class="bub" style="left:60px;top:240px;width:820px"><div class="who">임○○ 님</div><div class="say">세 번째 집 5억,<br><span class="mk">취득세</span>가<br>얼마예요?</div></div>
<div class="bub r" style="right:60px;top:690px;width:660px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">조정지역 밖이라도<br><span class="hl">8%, 4천만 원</span>이에요</div></div>
<img class="ch" src="ch/smile-calc.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#1b5fa8">세율표 →</div>
{FT(2, False)}</div>''',
# 3 숫자 타일
f'''<div class="c bg-forest">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">조정대상지역 밖 기준</div><div class="h1" style="margin-top:8px">주택 수별 세율</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#2fa36b">1~3</div><div class="tx">1 · 2주택째<br><span style="color:#1f8a57">1~3% 일반세율</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">8%</div><div class="tx">3주택째<br><span style="color:#1b5fa8">조정지역은 2주택째</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">12%</div><div class="tx">4주택째부터<br><span style="color:#c0392b">법인도 12%</span></div></div>
</div>
{FT(3, True, '지방세법 제13조의2①')}</div>''',
# 4 OX
f'''<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:62px;font-weight:900;line-height:1.3;letter-spacing:-2px">지방의 공시가격<br>2억 원 이하 주택도<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">3주택째면 8%?</span></div>
<div class="ox x" style="left:60px;top:600px"></div>
<img class="ch" src="ch/wink-thumb.svg" style="left:470px;top:580px;width:480px">
<div class="note" style="top:1000px">정답은 <b class="hl" style="font-weight:900">X</b>! 수도권 밖 <b style="font-weight:900">2억 원 이하</b>는<br>중과 제외(정비구역 등은 예외)예요.</div>
{FT(4, True, '지방세법 시행령 제28조의2제1호')}</div>''',
# 5 계산
f'''<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">5억 원 아파트 · 조정지역 밖 (가상 사례)</div><div class="h1" style="font-size:62px;margin-top:6px">취득세 비교</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>3주택째 8%</small><b style="color:#ff5c8a">4,000만</b></div><div class="op">vs</div><div class="bx"><small>2주택째 1%</small><b style="color:#2fa36b">500만</b></div></div>
<div class="total" style="top:610px"><small>주택 수 하나 차이</small><b>3,500만 원</b><span>취득세 본세 기준</span></div>
<img class="ch" src="ch/smile-piggy.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e"><b style="color:#e0463c">참고</b><br>· 지방교육세 등 별도<br>· 매수 순서도 검토</div>
{FT(5, True, '지방세법 제11조·제13조의2')}</div>''',
# 6 확인
f'''<div class="c bg-orange">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#fff3c4;font-size:34px">이런 경우는 중과 없음</div><div class="h1" style="margin-top:8px">중과 제외</div></div>
<div class="rows" style="top:390px">
 <div class="row"><div class="ic" style="background:#2fa36b">①</div><div class="tx">일시적 2주택<br><span style="color:#1f8a57">3년(조정 2년) 안 처분</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">지방 저가 주택<br><span style="color:#1b5fa8">시가표준액 2억 이하</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">지방 미분양 아파트<br><span style="color:#c0392b">2026년 취득분</span></div></div>
</div>
{FT(6, True, '지방세법 시행령 제28조의2·제28조의5')}</div>''',
# 7 상담 안내
_S217['CARDS'][6].replace('공익 출연 전에', '집 계약 전에').replace('<span class="hl">기한</span> 확인!', '<span class="hl">취득세</span> 확인!').replace('2026.11.27 현행', '2026.12.04 현행'),
]
