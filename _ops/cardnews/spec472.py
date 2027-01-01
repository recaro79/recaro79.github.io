import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]
CTA = runpy.run_path(os.path.join(_D, 'cta.py'))['CTA']

NUM = 472
SERIES = '65'
SLUG = 'mortgage-interest-deduction-hybrid-rate-refinance-inherited-2026-rulings'
CAT = '종합소득세(연말정산)'
DATE = '2027-01-01'
TITLE = '주택담보대출 이자 연말정산, 2026년 국세청 해석 3가지 — "5년 고정 후 변동" 혼합형은 고정금리가 아니고, 대환하며 고정금리로 바꾸면 2,000만 원 한도, 상속받은 집 대출도 3개월 안 대환하면 공제됩니다'
DESC = '장기주택저당차입금 이자상환액 소득공제에서 고정금리 방식은 상환기간 동안 고정금리(5년 이상 단위 금리 변경 포함)로 지급하는 경우로, 최초 5년 고정 후 6개월 등 짧은 단위로 변동되는 혼합형 대출은 고정금리 방식이 아닙니다(국세청 서면-2026-원천-0356·0260). 요건을 갖춘 대출을 다른 금융회사로 대환하면서 상환기간 15년 이상·고정금리·비거치식으로 바꾸면 연 2,000만 원 한도를 적용하고(사전-2026-법규소득-0078), 상속주택의 대출을 상속인 명의로 이전등기일부터 3개월 안에 대환하면 기존 잔액 한도에서 공제됩니다(서면-2025-법규소득-3692). 2027-01-01 현행 법령 기준.'
OGDESC = '소득세법 제52조⑤⑥, 시행령 제112조⑧⑨⑩, 국세청 서면-2026-원천-0356·0260, 사전-2026-법규소득-0078, 서면-2025-법규소득-3692'
TAGS = ['연말정산', '주택담보대출', '장기주택저당차입금', '이자상환액공제', '고정금리', '부산세무사']
ALTS = ['주담대 이자 공제 해석 (표지)', '혼합형 금리 문의 (상담 질문)', '5년 고정 후 변동은 고정금리 O·X 퀴즈', '해석 3가지 (목록)', '공제 한도 (숫자 타일)', '한도 차이 세금 예시 (계산식)', '연말정산 (상담 안내)']

BODY = """<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
1월은 연말정산 준비 시기입니다. 집을 사면서 받은 주택담보대출 이자는 요건을 갖추면 근로소득에서 공제되는데, <b>금리 방식·상환 방식</b>에 따라 한도가 800만 원에서 2,000만 원까지 달라집니다. 2026년에 국세청이 실무에서 헷갈리던 부분에 대해 잇따라 답을 냈습니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li><b>"5년 고정 후 6개월 변동"</b> 같은 혼합형 대출은 소득공제상 <b>고정금리 방식이 아닙니다</b>. 고정 기간 5년 동안도 마찬가지입니다(국세청 서면-2026-원천-0356).</li><li>요건을 갖춘 대출을 다른 은행으로 <b>대환하면서</b> 상환기간 15년 이상·<b>고정금리·비거치식 분할상환</b>으로 바꾸면 <b>연 2,000만 원</b> 한도를 적용합니다(사전-2026-법규소득-0078).</li><li>부모님 대출이 있는 집을 <b>상속</b>받아 이전등기일부터 <b>3개월 안에</b> 내 명의 대출로 대환하면, <b>기존 대출 잔액 한도</b>에서 공제받을 수 있습니다(서면-2025-법규소득-3692).</li></ol>
<div class="small" style="margin-top:8px">(소득세법 제52조⑤⑥, 시행령 제112조⑧⑨⑩ / 2027-01-01 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"은행에서 '5년 고정금리'라고 해서 대출을 받았는데, 작년 연말정산 때 한도가 1,800만 원에서 800만 원으로 줄었어요. 고정금리 아닌가요?"</div>

<h2>1. 법은 이렇게 정하고 있습니다</h2>
<div class="tbl"><table>
<tr><th>구분(상환기간·방식)</th><th>연 공제 한도</th></tr>
<tr><td>15년 이상 + <b>고정금리 그리고 비거치식</b></td><td><b>2,000만 원</b></td></tr>
<tr><td>15년 이상 + 고정금리 <b>또는</b> 비거치식</td><td>1,800만 원</td></tr>
<tr><td>15년 이상 + 그 밖의 방식</td><td>800만 원</td></tr>
<tr><td>10년 이상 + 고정금리 또는 비거치식</td><td>600만 원</td></tr>
</table></div>
<div class="tbl"><table>
<tr><th>조문</th><th>내용</th></tr>
<tr><td>소득세법 제52조⑤</td><td>무주택 또는 1주택 세대의 세대주 근로자, 취득 당시 <b>기준시가 6억 원 이하</b> 주택, 그 주택에 저당권 설정(상속 등으로 승계받은 차입금 포함)</td></tr>
<tr><td>시행령 제112조⑨</td><td>고정금리: 차입금의 <b>70% 이상</b>에 대해 상환기간 동안 고정금리(<b>5년 이상 단위로 금리를 바꾸는 경우 포함</b>)로 이자 지급 / 비거치식: 거치기간 1년 이내, 매년 일정액 이상 상환</td></tr>
<tr><td>시행령 제112조⑧⑩</td><td>소유권이전등기일부터 <b>3개월 안</b>에 차입, 채무자가 주택 소유자. 다른 금융회사로 이전(대환)하면 상환기간 15년 이상이어야 하고 <b>기존 잔액 한도</b>로 인정</td></tr>
</table></div>

<h2>2. 국세청은 이렇게 봅니다</h2>
<div class="tbl"><table>
<tr><th>해석</th><th>내용</th></tr>
<tr><td>서면-2026-원천-0356<br>(2026.4.14.)<br>서면-2026-원천-0260<br>(2026.6.8.)</td><td>최초 5년 고정 후 6개월 단위로 변동되는 혼합형 대출은 <b>고정금리 방식에 포함되지 않음</b>. "5년 이상 단위로 금리 변경"은 횟수와 관계없이 <b>5년 이상 일정 금리를 유지</b>하는 경우</td></tr>
<tr><td>사전-2026-법규소득-0078<br>(2026.3.20.)</td><td>요건을 갖춘 대출(혼합금리·비거치식)을 다른 금융회사로 대환하면서 <b>고정금리·비거치식</b>, 상환기간 15년 이상으로 바꾼 경우 <b>연 2,000만 원</b> 한도 적용</td></tr>
<tr><td>서면-2025-법규소득-3692<br>(2026.7.16.)</td><td>아버지의 장기주택저당차입금이 있는 주택을 상속받고, 이전등기일부터 <b>3개월 안에</b> 상속인 명의 대출로 대환해 저당권을 설정한 경우 — 상속인이 공제 요건을 갖추고 취득 당시 기준시가 6억 원 이하이면 <b>기존 잔액 한도</b>에서 공제 가능(피상속인이 공제를 못 받았어도 가능)</td></tr>
</table></div>

<h2>3. 얼마나 차이 날까요 (가상 사례)</h2>
<p>15년 이상 대출, 거치식(이자만 내는 기간 1년 초과)이고 한 해 이자 1,500만 원, 한계세율 24%인 직장인의 경우입니다.</p>
<div class="tbl"><table>
<tr><th>구분</th><th>혼합형(5년 고정 후 변동)</th><th>고정금리(5년 단위 변경 포함)</th></tr>
<tr><td>공제 한도</td><td>800만 원</td><td>1,800만 원</td></tr>
<tr><td>공제액</td><td>800만 원</td><td>1,500만 원</td></tr>
<tr><td><b>줄어드는 세금</b>(지방소득세 포함)</td><td>약 211만 원</td><td><b>약 396만 원</b></td></tr>
</table></div>
<p>같은 이자를 내도 금리 방식 하나로 <b>약 185만 원</b> 차이가 납니다.</p>
<p class="small">※ 가상 사례입니다. 공제 한도는 주택청약종합저축 소득공제 등과 합한 금액 기준이고, 실제 절세액은 과세표준 구간에 따라 달라집니다.</p>

<h2>4. 이런 점을 꼭 확인하세요</h2>
<ul>
<li>은행 상품명이 "고정금리"여도 <b>5년 뒤 짧은 주기로 변동</b>되면 세법상 고정금리가 아닙니다. 대출 약정서의 금리 변경 주기를 확인하세요.</li>
<li>대환할 때는 <b>상환기간 15년 이상</b>이 필요하고, 공제는 <b>기존 대출 잔액까지</b>만 됩니다.</li>
<li>상속받은 집은 <b>이전등기 후 3개월</b> 안에 대환해야 하고, 연말 현재 무주택·1주택 세대주 요건도 갖춰야 합니다.</li>
<li>기본 요건은 <a href="/column/191-mortgage-interest-deduction-year-end.html">칼럼 191</a>을 참고하세요.</li>
</ul>

<h2>5. 챙겨 두실 것</h2>
<ul class="check">
<li>☐ 대출 약정서(상환기간, 금리 변경 주기, 고정금리 비율, 거치기간)</li>
<li>☐ 장기주택저당차입금 이자상환증명서</li>
<li>☐ 주택 등기사항증명서(이전등기일), 취득 당시 기준시가</li>
<li>☐ 대환했다면 기존 대출 상환 내역·잔액 증명</li>
</ul>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>대출 약정서</td><td>고정금리·비거치식 해당 여부, 한도</td></tr>
<tr><td>주민등록등본</td><td>세대주·세대원 주택 수</td></tr>
<tr><td>원천징수영수증</td><td>과세표준 구간, 절세액</td></tr>
</table></div>
""" + _CTA

BASIS = '2027.01.01 현행 법령 기준'
def HD(): return '<div class="ver">2027 Ver.</div><div class="brand"><img src="mark.png">세무법인 인성</div>'
def FT(n, basis=True, law=''): return (f'<div class="basis">{law + " · " if law else ""}{BASIS}</div>' if basis else '') + f'<div class="pg">{n} / 7</div>'

CARDS = [
f"""<div class="c bg-night">{HD()}
<div class="bokeh" style="left:90px;top:220px;width:120px;height:120px;background:#c4e0f2;opacity:.3"></div>
<div class="bokeh" style="left:860px;top:260px;width:90px;height:90px;background:#ffe3b0;opacity:.25"></div>
<div class="cv-glow"></div>
<img class="ch" src="ch/wow-doc.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">주택담보대출 이자 연말정산</div><div class="t">"5년 고정"은<br>고정금리가 아니에요</div><div class="series">종합소득세 절세 series {SERIES}편</div></div>
{FT(1, False)}</div>""",
f"""<div class="c dk bg-mint">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#11684a">고객님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:840px"><div class="who">임○○ 고객님</div><div class="say">5년 고정금리 대출인데<br>공제 한도가<br><span class="mk">800만 원으로 줄었어요</span></div></div>
<div class="bub r" style="right:60px;top:690px;width:680px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">5년 뒤 변동이면<br><span class="hl">세법상 고정 X</span></div></div>
<img class="ch" src="ch/smile-thumb.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#11684a">퀴즈로 확인 →</div>
{FT(2, False)}</div>""",
f"""<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:56px;font-weight:900;line-height:1.3;letter-spacing:-2px">5년 고정 후<br>6개월마다 변동 대출도<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">첫 5년은 고정금리</span>?</div>
<div class="ox x" style="left:60px;top:640px"></div>
<img class="ch" src="ch/wink-none.svg" style="left:470px;top:620px;width:460px">
<div class="note" style="top:1020px">정답은 <b class="hl" style="font-weight:900">X</b>! 상환기간 전체가<br><b style="font-weight:900">고정(5년 단위)</b>이어야 해요</div>
{FT(3, True, '서면-2026-원천-0356')}</div>""",
f"""<div class="c bg-navy">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">2026년 국세청 해석</div><div class="h1" style="margin-top:8px">꼭 알아둘 3가지</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#e0463c">①</div><div class="tx">혼합형 금리<br><span style="color:#c0392b">고정금리 아님</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">②</div><div class="tx">대환하며 고정·비거치로<br><span style="color:#1f8a57">2,000만 원 한도</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">③</div><div class="tx">상속주택 대출 대환<br><span style="color:#1b5fa8">3개월 안 · 잔액 한도</span></div></div>
</div>
{FT(4, True, '사전-2026-법규소득-0078, 서면-2025-법규소득-3692')}</div>""",
f"""<div class="c bg-sunset">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="font-size:34px;color:#fff3b0">15년 이상 대출 공제 한도</div><div class="h1" style="margin-top:8px">숫자로 기억</div></div>
<div class="tiles" style="top:390px">
 <div class="tile t-blue"><div class="who">고정 + 비거치</div><div class="amt" style="font-size:50px">2,000만</div></div>
 <div class="tile t-green"><div class="who">고정 또는 비거치</div><div class="amt" style="font-size:50px">1,800만</div></div>
 <div class="tile t-orange"><div class="who">그 밖의 방식</div><div class="amt" style="font-size:50px">800만</div></div>
 <div class="tile t-violet"><div class="who">고정금리 비율</div><div class="amt" style="font-size:50px">70% 이상</div></div>
</div>
<div class="abs" style="left:60px;right:60px;top:1060px;font-size:32px;font-weight:800;color:#fff">취득 당시 기준시가 6억 원 이하 주택</div>
{FT(5, True, '소득세법 제52조⑥, 시행령 제112조⑨')}</div>""",
f"""<div class="c dk bg-sky">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#1b5fa8">이자 1,500만 원 · 세율 24% (가상)</div><div class="h1" style="font-size:62px;margin-top:6px">한도 차이는?</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>혼합형</small><b style="font-size:50px">800만</b></div><div class="op">vs</div><div class="bx"><small>고정금리</small><b style="font-size:50px">1,500만</b></div></div>
<div class="total" style="top:610px"><small>더 줄어드는 세금</small><b>약 185만 원</b><span>지방소득세 포함 · 15년 이상 거치식 가정</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e">대출 약정서의<br><b style="color:#e0463c">금리 변경 주기 확인!</b></div>
{FT(6, True, '소득세법 제52조⑤⑥·제55조①')}</div>""",
CTA('주택담보대출이 있으시다면,', '<span class="hl">금리 방식</span>부터 확인해요!', '2027.01.01').replace('2026 Ver.', '2027 Ver.'),
]
