import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]
CTA = runpy.run_path(os.path.join(_D, 'cta.py'))['CTA']

NUM = 343
SLUG = 'credit-card-deduction-changes-2027'
CAT = '종합소득세'
DATE = '2026-12-25'
TITLE = '2027년부터 신용카드 소득공제가 이렇게 바뀝니다 — 대중교통 40% 별도 공제율 삭제, 도서·공연·체육시설 등 문화체육 30%는 총급여와 관계없이, 추가 한도는 전통시장+문화체육 연 100만 원(총급여 7천만 원 이하 200만 원)'
DESC = '2026년 12월 22일 공포된 개정 조세특례제한법(법률 제22152호) 제126조의2로 2027년 1월 1일 이후 사용분부터 신용카드 등 소득공제에서 대중교통 이용분 40% 공제율 규정이 삭제되어 결제수단별 공제율(신용카드 15%, 체크카드·현금영수증 30%)을 적용하고, 문화체육사용분 30%는 총급여 7천만 원 초과자도 받으며, 기본 한도를 넘는 경우의 추가 공제는 전통시장·문화체육사용분 합계 연 100만 원(총급여 7천만 원 이하 200만 원)으로 바뀝니다. 2026년 사용분은 종전 규정. 2026-12-25 공포 법령 기준.'
OGDESC = '조세특례제한법 제126조의2②⑪(2027.1.1. 시행), 법률 제22152호 부칙 제68조'
TAGS = ['연말정산', '신용카드소득공제', '대중교통', '전통시장', '2027세법개정', '부산세무사']
ALTS = ['신용카드 소득공제 2027 (표지)', '신용카드 소득공제 2027 (상담 질문)', '신용카드 소득공제 2027 (바뀌는 것)', '신용카드 소득공제 2027 (O·X 퀴즈)', '신용카드 소득공제 2027 (계산 예시)', '신용카드 소득공제 2027 (챙길 것)', '신용카드 소득공제 2027 (상담 안내)']

BODY = """<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
직장인 연말정산의 기본인 <b>신용카드 등 소득공제</b>(2026년 기준은 <a href="/column/185-credit-card-deduction-2026-children.html">칼럼 185</a>)가 <b>2027년 1월 1일 사용분</b>부터 달라집니다. <b>2026년 12월 22일 공포된 개정 조세특례제한법</b>으로 <b>대중교통 이용분 40%</b> 공제율 규정이 삭제되고, <b>문화체육사용분</b>과 <b>추가 한도</b> 규정이 바뀌었습니다. 올해(2026년) 사용분, 즉 2027년 1~2월 연말정산은 지금 규정 그대로입니다(부칙 제68조).</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li><b>대중교통 40%</b>: 별도 공제율 규정 삭제 → 2027년 사용분부터는 결제수단에 따라 <b>신용카드 15%, 체크카드·현금영수증 30%</b>.</li><li><b>문화체육사용분 30%</b>(도서·신문·공연·박물관·미술관·영화관·체육시설 등): 지금은 총급여 7천만 원 이하만 → <b>총급여와 관계없이</b> 적용.</li><li><b>추가 한도</b>(기본 한도 초과 시): 지금 전통시장+대중교통 200만 원(7천만 원 이하는 문화체육 포함 300만 원) → <b>전통시장+문화체육 100만 원(7천만 원 이하 200만 원)</b>.</li></ol>
<div class="small" style="margin-top:8px">(조세특례제한법 제126조의2②⑩⑪, 법률 제22152호(2026. 12. 22. 공포) 부칙 제1조·제68조 / 2026-12-25 공포 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"출퇴근 지하철·버스비는 40% 공제라 따로 챙겼는데, 내년에도 그대로인가요?"</div>

<h2>1. 공제율이 이렇게 바뀝니다</h2>
<div class="tbl"><table>
<tr><th>사용처·결제수단</th><th>2026년 사용분</th><th>2027년 사용분부터</th></tr>
<tr><td>전통시장</td><td>40%</td><td>40% (같음)</td></tr>
<tr><td>대중교통</td><td>40%</td><td><b>별도 공제율 없음</b> → 신용카드 15%, 체크카드·현금영수증 30%</td></tr>
<tr><td>문화체육(도서·신문·공연·박물관·미술관·영화관·체육시설)</td><td>30% (총급여 7천만 원 이하만)</td><td><b>30% (총급여 관계없이)</b></td></tr>
<tr><td>체크카드·현금영수증</td><td>30%</td><td>30%</td></tr>
<tr><td>신용카드</td><td>15%</td><td>15%</td></tr>
</table></div>
<p class="small">※ 총급여의 25%(최저사용금액)를 넘게 쓴 금액부터 공제합니다. 공제 기간은 2028년 12월 31일 사용분까지입니다(제126조의2①). 문화체육사용분은 문화체육관광부장관이 지정한 사업자에게 지급한 금액만 해당합니다.</p>

<h2>2. 한도는 이렇게 됩니다</h2>
<div class="tbl"><table>
<tr><th>구분</th><th>2026년 사용분</th><th>2027년 사용분부터</th></tr>
<tr><td>기본 한도</td><td colspan="2">총급여 7천만 원 이하 300만 원, 초과 250만 원(자녀 등 있으면 더 큼) — 같음</td></tr>
<tr><td>추가 한도 (7천만 원 이하)</td><td>전통시장+대중교통+문화체육 300만 원</td><td>전통시장+문화체육 <b>200만 원</b></td></tr>
<tr><td>추가 한도 (7천만 원 초과)</td><td>전통시장+대중교통 200만 원</td><td>전통시장+문화체육 <b>100만 원</b></td></tr>
</table></div>

<h2>3. 계산 예시 (가상 사례)</h2>
<p>총급여 5천만 원, 카드 사용액이 최저사용금액을 넉넉히 넘고 한도 안이라고 가정할 때, <b>대중교통비 연 120만 원</b>에 대한 공제는</p>
<div class="tbl"><table>
<tr><th>구분</th><th>계산</th><th>소득공제</th></tr>
<tr><td>2026년 사용분</td><td>120만 × 40%</td><td>48만 원</td></tr>
<tr><td>2027년 사용분 (신용카드 결제)</td><td>120만 × 15%</td><td><b>18만 원</b></td></tr>
<tr><td>2027년 사용분 (체크카드 결제)</td><td>120만 × 30%</td><td><b>36만 원</b></td></tr>
</table></div>
<p class="small">※ python으로 계산·검산한 가상 사례입니다. 신용카드 결제라면 소득공제가 30만 원 줄어, 세율 15% 구간 기준 세금이 약 4만 9,500원(지방소득세 포함) 늘어납니다. 실제 금액은 전체 사용액·한도에 따라 달라집니다.</p>

<h2>4. 챙겨 두실 것</h2>
<ul class="check">
<li>☐ 2027년부터 교통비는 <b>체크카드·현금영수증</b>으로 결제하면 30%로 공제율이 더 높습니다.</li>
<li>☐ 책·공연·영화·박물관·체육시설 이용은 총급여와 관계없이 30%입니다. 문화체육 지정 사업자인지 확인하세요.</li>
<li>☐ 전통시장 40%는 그대로입니다.</li>
<li>☐ 대중교통 이용 지원(교통카드 환급 등) 정책은 세법이 아닌 별도 제도이므로 해당 기관 안내를 확인하세요.</li>
</ul>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>연말정산 간소화 자료</td><td>사용처별 사용액</td></tr>
<tr><td>원천징수영수증</td><td>총급여·결정세액</td></tr>
<tr><td>부양가족 명단</td><td>자녀 등 한도 확대 여부</td></tr>
</table></div>
""" + _CTA

BASIS = '2026.12.25 공포 법령 기준'
def HD(): return '<div class="ver">2026 Ver.</div><div class="brand"><img src="mark.png">세무법인 인성</div>'
def FT(n, basis=True, law=''): return (f'<div class="basis">{law + " · " if law else ""}{BASIS}</div>' if basis else '') + f'<div class="pg">{n} / 7</div>'

CARDS = [
f"""<div class="c bg-sunset">{HD()}
<div class="bokeh" style="left:90px;top:220px;width:120px;height:120px;background:#ffe3b0;opacity:.3"></div>
<div class="bokeh" style="left:860px;top:260px;width:90px;height:90px;background:#ffd0e0;opacity:.35"></div>
<div class="cv-glow"></div>
<img class="ch" src="ch/wow-calc.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">2027년 연말정산부터</div><div class="t">신용카드 공제<br>이렇게 바뀝니다</div><div class="series">세법 개정 series 15편</div></div>
{FT(1, False)}</div>""",
f"""<div class="c dk bg-cream">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#a0522d">직장인의 질문</div>
<div class="bub" style="left:60px;top:240px;width:840px"><div class="who">한○○ 님</div><div class="say">지하철·버스비<br>40% 공제,<br><span class="mk">내년에도요?</span></div></div>
<div class="bub r" style="right:60px;top:690px;width:680px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">2027년부터는<br><span class="hl">결제수단</span>대로예요</div></div>
<img class="ch" src="ch/smile-doc.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#a0522d">바뀌는 것 →</div>
{FT(2, False)}</div>""",
f"""<div class="c bg-forest">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">2027년 사용분부터</div><div class="h1" style="margin-top:8px">바뀌는 3가지</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#2fa36b">①</div><div class="tx">대중교통 40%<br><span style="color:#1f8a57">별도 공제율 삭제</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">문화체육 30%<br><span style="color:#1b5fa8">총급여 관계없이</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">추가 한도<br><span style="color:#c0392b">100만·200만 원</span></div></div>
</div>
{FT(3, True, '조특법 제126조의2②⑪')}</div>""",
f"""<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:60px;font-weight:900;line-height:1.3;letter-spacing:-2px">2027년 전통시장<br>사용분도 공제율이<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">줄어든다?</span></div>
<div class="ox x" style="left:60px;top:640px"></div>
<img class="ch" src="ch/wow-none.svg" style="left:470px;top:620px;width:460px">
<div class="note" style="top:1020px">정답은 <b class="hl" style="font-weight:900">X</b>! 전통시장은<br><b style="font-weight:900">40% 그대로</b>예요.</div>
{FT(4, True, '조특법 제126조의2②1호')}</div>""",
f"""<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">대중교통비 연 120만 원 (가상)</div><div class="h1" style="font-size:62px;margin-top:6px">소득공제</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>2026년분</small><b style="color:#2fa36b;font-size:58px">48만</b></div><div class="op">→</div><div class="bx"><small>2027년 신용</small><b style="color:#ff5c8a;font-size:58px">18만</b></div></div>
<div class="total" style="top:610px"><small>체크카드로 내면</small><b>36만 원</b><span>120만 원 × 30%</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e">교통비는<br><b style="color:#e0463c">체크카드가 유리</b></div>
{FT(5, True, '조특법 제126조의2②')}</div>""",
f"""<div class="c bg-night">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:34px">2027년엔</div><div class="h1" style="margin-top:8px">이렇게 쓰세요</div></div>
<div class="rows" style="top:390px">
 <div class="row"><div class="ic" style="background:#2fa36b">①</div><div class="tx">교통비<br><span style="color:#1f8a57">체크카드·현금영수증</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">책·공연·체육<br><span style="color:#1b5fa8">누구나 30%</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">전통시장<br><span style="color:#c0392b">40% 그대로</span></div></div>
</div>
{FT(6, True, '조특법 제126조의2')}</div>""",
CTA('연말정산 카드 공제,', '<span class="hl">결제수단</span>부터 챙기세요!', '2026.12.25'),
]
