import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]

NUM = 297
SLUG = 'venture-investment-income-deduction'
CAT = '종합소득세'
DATE = '2026-12-11'
TITLE = '벤처기업에 직접 투자하시면 소득공제 — 3천만 원까지 100%·5천만 원까지 70%·그 초과 30%(조합·펀드는 10%), 종합소득금액의 50% 한도, 2,500만 원 종합한도 제외, 3년 안에 회수하면 추징(2028년 말까지 투자분)'
DESC = '거주자가 벤처기업 등에 직접 투자하거나 개인투자조합을 통해 투자하면 투자금 중 3천만 원 이하분은 100%, 3천만~5천만 원 부분은 70%, 5천만 원 초과분은 30%를 종합소득금액(50% 한도)에서 공제합니다. 벤처투자조합 출자 등은 10%입니다. 직접 투자분은 소득공제 종합한도 2,500만 원에서 빠지며, 투자일부터 3년 안에 지분을 이전·회수하면 공제받은 세액을 추징합니다. 조세특례제한법 제16조·제132조의2 기준. 2026-12-11 현행 법령 기준.'
OGDESC = '조세특례제한법 제16조·제132조의2'
TAGS = ['벤처투자소득공제', '엔젤투자', '개인투자조합', '연말정산', '소득공제', '부산세무사']
ALTS = ['벤처투자 소득공제 (표지)', '벤처투자 소득공제 (상담 질문)', '벤처투자 소득공제 (공제율)', '벤처투자 소득공제 (O·X 퀴즈)', '벤처투자 소득공제 (절세 계산)', '벤처투자 소득공제 (주의할 점)', '벤처투자 소득공제 (상담 안내)']

BODY = '''<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
지인이 창업한 회사나 유망한 스타트업에 투자를 고민하시는 분들이 늘고 있습니다. <b>"벤처기업에 투자하면 세금 혜택이 크다던데, 얼마나 되나요?"</b> 요건을 갖춘 벤처기업 등에 직접 투자하시면 <b>투자금 3천만 원까지는 100%</b>를 소득에서 빼 드립니다. 오늘은 벤처투자 소득공제를 정리해 드리겠습니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li>벤처기업 등에 <b>직접 투자</b>(개인투자조합 경유·온라인소액투자 포함)하면 투자금의 <b>3천만 원까지 100%, 5천만 원까지 70%, 그 초과 30%</b>를 소득공제합니다. 벤처투자조합 출자 등은 <b>10%</b>입니다.</li><li>공제는 <b>종합소득금액의 50%</b>가 한도이고, 직접 투자분은 <b>소득공제 종합한도(2,500만 원)</b>에서 빠집니다.</li><li>투자일부터 <b>3년 안에 지분을 이전·회수</b>하면 공제받은 세액을 추징합니다. 현행 법률상 <b>2028년 12월 31일까지</b> 투자분이 대상입니다.</li></ol>
<div class="small" style="margin-top:8px">(조세특례제한법 제16조·제132조의2 / 2026-12-11 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"후배가 창업한 벤처기업에 3천만 원을 투자하려고 합니다. 세금이 얼마나 줄어드나요?"</div>

<h2>1. 투자 방식별 공제율</h2>
<div class="tbl"><table>
<tr><th>투자 방식</th><th>공제율</th></tr>
<tr><td>「벤처기업육성에 관한 특별법」에 따라 <b>벤처기업등에 직접 투자</b>(제4호)</td><td rowspan="3">3천만 원 이하분 <b>100%</b><br>3천만~5천만 원 부분 <b>70%</b><br>5천만 원 초과분 <b>30%</b></td></tr>
<tr><td><b>개인투자조합</b>에 출자한 금액을 조합이 벤처기업등에 투자(제3호)</td></tr>
<tr><td>온라인소액투자중개(크라우드펀딩)로 창업 7년 이내 중소기업 지분증권에 투자(제6호)</td></tr>
<tr><td>벤처투자조합·신기술사업투자조합 등 출자, 벤처기업투자신탁 수익증권, 창업·벤처전문 사모펀드 투자(제1·2·5호)</td><td>투자금의 <b>10%</b></td></tr>
</table></div>
<p class="small">※ 다른 사람의 출자지분·투자지분이나 수익증권을 사들이는 방식(양수)은 공제 대상이 아닙니다(제16조① 단서).</p>

<h2>2. 한도와 공제 시기</h2>
<div class="tbl"><table>
<tr><th>구분</th><th>내용</th><th>근거</th></tr>
<tr><td>공제 한도</td><td>해당 과세연도 <b>종합소득금액의 50%</b></td><td>제16조①</td></tr>
<tr><td>종합한도</td><td>직접 투자(제3·4·6호)는 소득공제 종합한도 2,500만 원 계산에서 <b>제외</b>, 조합·펀드 출자(제1·2·5호)는 포함</td><td>제132조의2①3호</td></tr>
<tr><td>공제 시기</td><td>투자일이 속하는 연도. 다만 투자 연도부터 투자 후 2년이 되는 날이 속하는 연도 중 <b>1개 연도를 골라</b> 공제시기 변경 신청 가능</td><td>제16조①</td></tr>
<tr><td>투자 후 벤처 확인</td><td>투자 당시 벤처기업등이 아니었더라도 투자일부터 2년이 되는 날이 속하는 연도까지 해당하게 되면 공제</td><td>제16조③</td></tr>
<tr><td>추징</td><td>투자일부터 <b>3년이 지나기 전</b> 지분을 이전·회수하면 공제받은 세액 추징(사망 등 예외)</td><td>제16조②</td></tr>
</table></div>

<h2>3. 얼마나 줄어들까요 — 계산 예시</h2>
<p>과세표준이 <b>7천만 원</b>이고 종합소득금액이 <b>8천만 원</b>인 직장인 김○○ 님(가칭)이 벤처기업에 직접 <b>3천만 원</b>을 투자한 경우입니다.</p>
<div class="tbl"><table>
<tr><th>구분</th><th>투자 전</th><th>3천만 원 투자 후</th></tr>
<tr><td>소득공제</td><td>—</td><td>3천만 원 × 100% = 30,000,000원</td></tr>
<tr><td>과세표준</td><td>70,000,000원</td><td>40,000,000원</td></tr>
<tr><td>산출세액</td><td>11,040,000원</td><td>4,740,000원</td></tr>
<tr><td>절세액(지방소득세 포함)</td><td colspan="2"><b>6,300,000원 + 630,000원 = 6,930,000원</b></td></tr>
</table></div>
<p>같은 분이 <b>5천만 원</b>을 투자하면 공제액은 3천만 원 + 2천만 원 × 70% = <b>4,400만 원</b>이지만, 종합소득금액 8천만 원의 50%인 <b>4천만 원</b>까지만 공제됩니다.</p>
<p class="small">※ 이해를 돕기 위해 구성한 가상 사례이며, 세액공제는 따로 반영하지 않았습니다. python으로 계산·검산했습니다.</p>

<h2>4. 투자 전에 꼭 확인하세요</h2>
<ul class="check">
<li>☐ 투자 대상이 <b>벤처기업 확인</b>을 받았는지(또는 법에서 정한 창업 초기 기업인지) 확인했다.</li>
<li>☐ 신주를 직접 인수하는 투자인지, 남의 지분을 사는 <b>양수</b>인지 구분했다.</li>
<li>☐ <b>3년 안에 팔거나 돌려받으면 추징</b>된다는 점과, 투자 원금 손실 위험이 있다는 점을 알았다.</li>
<li>☐ 소득이 많은 해에 공제받도록 <b>공제시기 변경 신청</b>을 검토했다.</li>
<li>☐ 연말정산이나 5월 종합소득세 신고 때 제출할 <b>투자 확인 서류</b>를 받아 두었다.</li>
</ul>
<p>벤처투자 소득공제는 세금 혜택이 큰 만큼 투자 위험도 함께 따져야 합니다. 투자 전에 공제 요건과 시기를 함께 점검해 드리겠습니다.</p>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>투자 계약서·주식 인수 내역</td><td>투자 방식·투자일·금액</td></tr>
<tr><td>투자 대상 기업의 벤처기업 확인서 등</td><td>공제 대상 여부</td></tr>
<tr><td>최근 원천징수영수증·종합소득세 신고서</td><td>종합소득금액·절세액</td></tr>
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
<img class="ch" src="ch/smile-thumb.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">벤처기업 직접 투자</div><div class="t">3천만 원까지<br>100% 소득공제</div><div class="series">종합소득세 절세 series 33편</div></div>
{FT(1, False)}</div>''',
# 2 대화
f'''<div class="c dk bg-cream">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#a0522d">직장인의 질문</div>
<div class="bub" style="left:60px;top:240px;width:820px"><div class="who">김○○ 님</div><div class="say">벤처기업에<br><span class="mk">3천만 원</span> 투자하면<br>세금이 줄어드나요?</div></div>
<div class="bub r" style="right:60px;top:690px;width:660px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">과세표준 7천만 원이면<br><span class="hl">약 693만 원</span> 절세</div></div>
<img class="ch" src="ch/smile-doc.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#a0522d">공제율 보기 →</div>
{FT(2, False)}</div>''',
# 3 공제율
f'''<div class="c bg-forest">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">직접 투자 기준</div><div class="h1" style="margin-top:8px">공제율</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#2fa36b">100</div><div class="tx">3천만 원 이하분<br><span style="color:#1f8a57">전액 공제</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">70</div><div class="tx">3천만~5천만 원<br><span style="color:#1b5fa8">70% 공제</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">30</div><div class="tx">5천만 원 초과<br><span style="color:#c0392b">조합·펀드 출자는 10%</span></div></div>
</div>
{FT(3, True, '조세특례제한법 제16조①')}</div>''',
# 4 OX
f'''<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:62px;font-weight:900;line-height:1.3;letter-spacing:-2px">공제받고 1년 뒤<br>주식을 팔아도<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">괜찮다?</span></div>
<div class="ox x" style="left:60px;top:600px"></div>
<img class="ch" src="ch/wow-none.svg" style="left:470px;top:580px;width:480px">
<div class="note" style="top:1000px">정답은 <b class="hl" style="font-weight:900">X</b>! 투자일부터 <b style="font-weight:900">3년 안에</b><br>이전·회수하면 추징돼요.</div>
{FT(4, True, '조세특례제한법 제16조②')}</div>''',
# 5 계산
f'''<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">과세표준 7천만 원 · 3천만 원 투자 (가상)</div><div class="h1" style="font-size:62px;margin-top:6px">절세 효과</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>투자 전</small><b style="color:#ff5c8a;font-size:60px">1,104만</b></div><div class="op">→</div><div class="bx"><small>투자 후</small><b style="color:#2fa36b;font-size:60px">474만</b></div></div>
<div class="total" style="top:610px"><small>지방소득세 포함</small><b>693만 원 절세</b><span>종합소득금액 50% 한도 안</span></div>
<img class="ch" src="ch/smile-piggy.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e"><b style="color:#e0463c">5천만 원</b> 투자 시<br>공제 4,400만 원 계산,<br>한도 4천만 원까지</div>
{FT(5, True, '조세특례제한법 제16조①, 소득세법 제55조')}</div>''',
# 6 주의할 점
f'''<div class="c bg-night">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:34px">투자 전에 확인</div><div class="h1" style="margin-top:8px">주의할 점</div></div>
<div class="rows" style="top:390px">
 <div class="row"><div class="ic" style="background:#e0463c">①</div><div class="tx">남의 지분 매입(양수)<br><span style="color:#c0392b">공제 안 됨</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">직접 투자분은<br><span style="color:#1b5fa8">2,500만 종합한도 제외</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">③</div><div class="tx">2년 안 1개 연도<br><span style="color:#1f8a57">공제시기 선택 가능</span></div></div>
</div>
{FT(6, True, '조세특례제한법 제16조①, 제132조의2①3호')}</div>''',
# 7 상담 안내
_S217['CARDS'][6].replace('공익 출연 전에', '투자 전에').replace('<span class="hl">기한</span> 확인!', '<span class="hl">요건</span> 확인!').replace('2026.11.27 현행', '2026.12.11 현행'),
]
