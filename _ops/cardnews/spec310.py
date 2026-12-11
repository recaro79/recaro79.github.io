import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]

NUM = 310
SLUG = 'comprehensive-tax-one-house-special-cases-2026'
CAT = '종합부동산세'
DATE = '2026-12-11'
TITLE = '집이 두 채여도 종부세는 1주택자처럼 — 이사로 생긴 일시적 2주택(2026.8.4. 이후 조정지역끼리는 2년, 그 밖 3년), 상속주택(5년·지분 40% 이하·지방 3억 원 이하), 지방 저가주택(공시가 4억 원 이하, 부산은 기장군), 9월 16~30일 신청'
DESC = '종합부동산세에서는 일시적 2주택, 상속주택, 지방 저가주택을 함께 가진 경우에도 신청하면 1세대 1주택자로 보아 12억 원 공제 등을 적용합니다. 2026년 10월 1일 시행 개정으로 조정대상지역 종전주택을 가진 1주택자가 2026년 8월 4일 이후 조정대상지역 신규주택을 취득하면 특례 기간이 3년에서 2년으로 줄었습니다. 지방 저가주택은 공시가격 4억 원 이하로 광역시는 소속 군(부산은 기장군)만 해당합니다. 신청은 9월 16~30일입니다. 2026-12-11 현행 법령 기준.'
OGDESC = '종부세법 제8조④⑤, 시행령 제4조의2, 부칙(2026.9.30.) 제2조'
TAGS = ['종부세', '일시적2주택', '상속주택', '지방저가주택', '1세대1주택특례', '부산세무사']
ALTS = ['종부세 1주택 특례 (표지)', '종부세 1주택 특례 (상담 질문)', '종부세 1주택 특례 (세 가지 특례)', '종부세 1주택 특례 (O·X 퀴즈)', '종부세 1주택 특례 (일시적 2주택 기간)', '종부세 1주택 특례 (상속·지방 저가주택)', '종부세 1주택 특례 (상담 안내)']

BODY = '''<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
<b>"이사하느라 잠깐 집이 두 채가 됐는데 종부세가 다주택자로 나왔습니다"</b>, <b>"시골 부모님 집을 상속받았더니 1주택 혜택이 사라졌어요"</b>라는 상담이 많습니다. 종합부동산세에는 이런 경우에도 <b>1세대 1주택자로 보는 특례</b>가 있습니다. 다만 <b>9월에 신청</b>해야 하고, 올해 10월부터 일시적 2주택 기간이 일부 바뀌었습니다. 오늘은 세 가지 특례를 정리해 드리겠습니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li><b>일시적 2주택·상속주택·지방 저가주택</b>을 함께 가져도 신청하면 종부세에서 <b>1세대 1주택자</b>로 봅니다(공제 9억 원 → 12억 원 등).</li><li>일시적 2주택 기간은 원칙 <b>3년</b>이지만, 조정대상지역 종전주택을 가진 1주택자가 <b>2026년 8월 4일 이후</b> 조정대상지역 신규주택을 취득하면 <b>2년</b>입니다.</li><li>신청은 매년 <b>9월 16일~30일</b>이고, 한 번 신청하면 변동이 없는 한 다음 해부터는 다시 안 해도 됩니다.</li></ol>
<div class="small" style="margin-top:8px">(종합부동산세법 제8조①④⑤, 같은 법 시행령 제4조의2, 부칙(대통령령 제36739호, 2026.9.30.) 제2조 / 2026-12-11 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"해운대 아파트 한 채에 살고 있는데, 기장군 시골집을 상속받았습니다. 종부세가 다주택자로 계산되나요?"</div>

<h2>1. 세 가지 특례</h2>
<div class="tbl"><table>
<tr><th>특례</th><th>요건</th><th>근거</th></tr>
<tr><td><b>일시적 2주택</b></td><td>1세대 1주택자가 종전주택을 팔기 전에 신규주택을 취득해 2주택이 된 경우로서, 과세기준일(6월 1일) 현재 신규주택 취득일부터 아래 기간이 지나지 않은 경우</td><td>시행령 제4조의2①</td></tr>
<tr><td><b>상속주택</b></td><td>상속으로 취득한 주택(상속받은 입주권·분양권으로 완공된 신축주택 포함)으로서 다음 중 하나<br>① 상속개시일부터 <b>5년</b>이 지나지 않음 ② 지분율 <b>40% 이하</b> ③ 지분 상당 공시가격 <b>6억 원</b>(수도권 밖 <b>3억 원</b>) 이하</td><td>시행령 제4조의2②</td></tr>
<tr><td><b>지방 저가주택</b></td><td>공시가격 <b>4억 원 이하</b>이고, 수도권 밖 중 광역시·특별자치시가 아닌 지역, <b>광역시에 소속된 군</b>, 세종시 읍·면 등에 있는 1주택</td><td>시행령 제4조의2③</td></tr>
</table></div>
<p class="small">※ 부산은 광역시이므로 지방 저가주택은 <b>기장군</b>에 있는 주택만 해당하고, 부산 시내 구(區)에 있는 주택은 해당하지 않습니다.</p>

<h2>2. 일시적 2주택 기간 — 2026년 10월 1일부터 달라졌습니다</h2>
<div class="tbl"><table>
<tr><th>상황</th><th>특례 기간(신규주택 취득일부터)</th></tr>
<tr><td>신규주택 취득일 현재 종전주택이 조정대상지역에 있고, 조정대상지역에 있는 신규주택을 취득</td><td><b>2년</b></td></tr>
<tr><td>그 밖의 경우</td><td><b>3년</b></td></tr>
</table></div>
<p>이 2년 규정은 조정대상지역에 종전주택을 가진 1주택자가 <b>2026년 8월 4일 이후</b> 조정대상지역 신규주택을 취득하는 경우부터 적용합니다. <b>2026년 8월 3일 이전에</b> 신규주택(취득할 수 있는 권리 포함)을 취득했거나 매매계약을 체결하고 계약금을 지급한 사실이 증빙으로 확인되면 종전처럼 3년입니다. 조정대상지역 공고 전에 취득하거나 계약·계약금을 지급한 경우도 2년 규정에서 빠집니다.</p>
<p class="small">※ 시행령 제4조의2①, 부칙(2026.9.30.) 제2조. 양도소득세의 일시적 2주택 처분 기한(<a href="/column/04-temporary-two-house.html">칼럼 04</a>)과는 별도로 판단합니다.</p>

<h2>3. 신청 방법</h2>
<ul class="check">
<li>☐ 매년 <b>9월 16일~30일</b>에 관할 세무서에 1세대 1주택자 적용 신청서를 냈다(종부세법 제8조⑤).</li>
<li>☐ 한 번 신청한 뒤 <b>변동이 없으면</b> 다음 해부터는 다시 신청하지 않아도 된다는 점을 알았다(시행령 제4조의2⑤).</li>
<li>☐ 일시적 2주택이라면 <b>종전주택을 언제까지 팔아야 하는지</b> 날짜를 계산했다.</li>
<li>☐ 1세대 1주택자 세액공제(고령자·장기보유)도 함께 확인했다(<a href="/column/154-comprehensive-real-estate-tax-one-house.html">칼럼 154</a>).</li>
</ul>
<p>종부세 특례는 신청해야 적용됩니다. 올해 고지서에서 다주택자로 계산되었다면, 내년 9월 신청을 미리 준비하시고 과거분은 경정청구가 가능한지 함께 살펴보시길 권합니다.</p>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>종부세 고지서·주택 공시가격</td><td>공제·세액</td></tr>
<tr><td>신규주택 매매계약서(계약금 지급일)·등기부등본</td><td>일시적 2주택 기간</td></tr>
<tr><td>상속 관련 서류(상속개시일·지분)</td><td>상속주택 요건</td></tr>
<tr><td>세대원 주택 보유 현황</td><td>1세대 판정</td></tr>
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
<img class="ch" src="ch/wink-thumb.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">종부세 1세대 1주택 특례</div><div class="t">집이 두 채여도<br>1주택자처럼</div><div class="series">부가세·기타 series 23편</div></div>
{FT(1, False)}</div>''',
# 2 대화
f'''<div class="c dk bg-cream">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#a0522d">고객님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:820px"><div class="who">조○○ 님</div><div class="say">기장군 시골집을<br><span class="mk">상속</span>받았어요.<br>종부세 다주택인가요?</div></div>
<div class="bub r" style="right:60px;top:690px;width:660px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">9월에 신청하면<br><span class="hl">1주택자</span>로 봐요</div></div>
<img class="ch" src="ch/smile-doc.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#a0522d">특례 보기 →</div>
{FT(2, False)}</div>''',
# 3 세 가지 특례
f'''<div class="c bg-forest">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">신청하면 1주택자로</div><div class="h1" style="margin-top:8px">세 가지 특례</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#2fa36b">①</div><div class="tx">이사로 생긴<br><span style="color:#1f8a57">일시적 2주택</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">5년 안·지분 40% 이하 등<br><span style="color:#1b5fa8">상속주택</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">공시가 4억 이하<br><span style="color:#c0392b">지방 저가주택</span></div></div>
</div>
{FT(3, True, '종부세법 제8조④, 시행령 제4조의2')}</div>''',
# 4 OX
f'''<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:62px;font-weight:900;line-height:1.3;letter-spacing:-2px">부산 시내 구에 있는<br>공시가 3억 원 집도<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">지방 저가주택?</span></div>
<div class="ox x" style="left:60px;top:600px"></div>
<img class="ch" src="ch/wow-none.svg" style="left:470px;top:580px;width:480px">
<div class="note" style="top:1000px">정답은 <b class="hl" style="font-weight:900">X</b>! 광역시는<br><b style="font-weight:900">소속 군(기장군)</b>만 해당돼요.</div>
{FT(4, True, '종부세법 시행령 제4조의2③')}</div>''',
# 5 일시적 2주택 기간
f'''<div class="c bg-night">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:34px">2026.10.1. 시행</div><div class="h1" style="margin-top:8px">일시적 2주택 기간</div></div>
<div class="rows" style="top:390px">
 <div class="row"><div class="ic" style="background:#e0463c">2년</div><div class="tx">조정지역 → 조정지역<br><span style="color:#c0392b">2026.8.4. 이후 취득</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">3년</div><div class="tx">그 밖의 경우<br><span style="color:#1b5fa8">원칙</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">3년</div><div class="tx">8.3. 이전 취득·계약금<br><span style="color:#1f8a57">종전 규정</span></div></div>
</div>
{FT(5, True, '시행령 제4조의2①, 부칙(2026.9.30.) 제2조')}</div>''',
# 6 신청
f'''<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">신청해야 적용돼요</div><div class="h1" style="font-size:62px;margin-top:6px">언제 신청?</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>신청 기간</small><b style="color:#2fa36b;font-size:56px">9.16.~30.</b></div><div class="op">→</div><div class="bx"><small>공제</small><b style="color:#ff5c8a;font-size:56px">12억 원</b></div></div>
<div class="total" style="top:610px"><small>한 번 신청하면</small><b>변동 없으면 계속</b><span>다음 해부터 재신청 불필요</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e"><b style="color:#e0463c">다주택자</b>는<br>공제 9억 원</div>
{FT(6, True, '종부세법 제8조①⑤, 시행령 제4조의2⑤')}</div>''',
# 7 상담 안내
_S217['CARDS'][6].replace('공익 출연 전에', '내년 9월').replace('<span class="hl">기한</span> 확인!', '<span class="hl">특례</span> 신청!').replace('2026.11.27 현행', '2026.12.11 현행'),
]
