import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]
CTA = runpy.run_path(os.path.join(_D, 'cta.py'))['CTA']

NUM = 320
SLUG = 'parents-car-gift-to-child-tax'
CAT = '증여세'
DATE = '2026-12-11'
TITLE = '부모님 차를 자녀 이름으로 넘기신다면 — 증여세는 차량 시가(없으면 재취득가액·장부가액·시가표준액 순)로 계산해 증여재산공제 5천만 원 안이면 0원, 취득세는 승용차 7%·경차 4%, 시가표준액 1억 원 이하는 시가표준액으로 신고 가능'
DESC = '부모님 차를 자녀 명의로 이전하면 증여가 되어 증여세와 취득세를 따져야 합니다. 증여재산가액은 시가가 원칙이고, 시가를 알기 어려우면 다시 취득할 수 있다고 예상되는 가액, 장부가액, 지방세 시가표준액 순으로 평가합니다(상속세 및 증여세법 제60조·제62조, 시행령 제52조①). 성년 자녀는 10년간 5천만 원까지 공제됩니다(제53조). 취득세는 비영업용 승용차 7%, 경차 4%이며(지방세법 제12조①2호), 시가표준액 1억 원 이하 차량은 시가인정액과 시가표준액 중 선택해 신고할 수 있습니다(제10조의2②2호, 시행령 제14조의2). 2026-12-11 현행 법령 기준.'
OGDESC = '상증법 제53조·제60조·제62조, 시행령 제52조①, 지방세법 제7조⑪·제10조의2·제12조①2호, 시행령 제14조의2'
TAGS = ['차량증여', '자동차명의이전', '증여세', '취득세', '증여재산공제', '부산세무사']
ALTS = ['부모님 차 자녀 증여 (표지)', '부모님 차 자녀 증여 (상담 질문)', '부모님 차 자녀 증여 (차값 평가)', '부모님 차 자녀 증여 (O·X 퀴즈)', '부모님 차 자녀 증여 (계산)', '부모님 차 자녀 증여 (취득세 세율)', '부모님 차 자녀 증여 (상담 안내)']

BODY = '''<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
"아버지가 새 차를 사시면서 타던 차를 저한테 주신다고 합니다. 명의만 바꾸면 되나요?" 사회 초년생 자녀에게 부모님 차를 물려주는 일은 흔합니다. 그런데 차량도 <b>재산</b>이라 이름을 바꾸면 <b>증여</b>가 되고, 명의 이전 때 <b>취득세</b>도 냅니다. 오늘은 차량을 가족에게 넘길 때 세금을 어떻게 계산하는지 정리해 드리겠습니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li>차량 증여가액은 <b>시가</b>가 원칙이고, 알기 어려우면 <b>다시 살 때 예상 가격 → 장부가액 → 지방세 시가표준액</b> 순으로 평가합니다.</li><li>성년 자녀는 부모님께 받은 재산을 10년간 합쳐 <b>5천만 원(미성년 2천만 원)</b>까지 공제받으므로, 그 안이면 <b>증여세는 0원</b>입니다.</li><li><b>취득세</b>는 따로 냅니다. 비영업용 승용차 <b>7%</b>, 경차 <b>4%</b>이며, 시가표준액 <b>1억 원 이하</b> 차량은 시가표준액으로 신고할 수 있습니다.</li></ol>
<div class="small" style="margin-top:8px">(상속세 및 증여세법 제53조·제60조·제62조, 같은 법 시행령 제52조①, 지방세법 제7조⑪·제10조의2·제12조①2호, 같은 법 시행령 제14조의2 / 2026-12-11 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"아버지가 5년 타신 승용차(시가표준액 1,500만 원 정도)를 제 이름으로 바꾸려고 합니다. 세금이 얼마나 나올까요?"</div>

<h2>1. 증여세 — 차값은 이렇게 평가합니다</h2>
<div class="tbl"><table>
<tr><th>순서</th><th>평가 방법</th><th>근거</th></tr>
<tr><td>원칙</td><td>증여일 현재 <b>시가</b>(불특정 다수 사이에 거래되는 통상적인 가격)</td><td>상증법 제60조①②</td></tr>
<tr><td>① 시가를 알기 어려우면</td><td>그 차를 처분할 경우 <b>다시 취득할 수 있다고 예상되는 가액</b></td><td>시행령 제52조①</td></tr>
<tr><td>② ①이 확인되지 않으면</td><td><b>장부가액</b>(취득가액 − 감가상각비)</td><td>시행령 제52조①</td></tr>
<tr><td>③ ②도 없으면</td><td>지방세 <b>시가표준액</b></td><td>시행령 제52조①</td></tr>
</table></div>
<p>증여재산공제는 받는 사람 기준으로 10년간 합산합니다. 부모님(직계존속)께 받는 경우 성년 자녀 <b>5천만 원</b>, 미성년 자녀 <b>2천만 원</b>, 배우자에게 받으면 <b>6억 원</b>입니다(상증법 제53조, 자세한 내용은 <a href="/column/03-gift-deduction-10year-rule.html">칼럼 03</a>). 이미 10년 안에 다른 증여를 받으셨다면 그 금액과 합산해 공제가 남았는지 확인하셔야 합니다.</p>

<h2>2. 취득세 — 명의 이전 때 냅니다</h2>
<div class="tbl"><table>
<tr><th>차종</th><th>취득세율</th><th>근거</th></tr>
<tr><td>비영업용 승용자동차</td><td><b>7%</b></td><td>지방세법 제12조①2호가목</td></tr>
<tr><td>경자동차</td><td><b>4%</b></td><td>같은 목 단서</td></tr>
<tr><td>그 밖의 비영업용 자동차(승합·화물 등)</td><td>5%(경차 4%)</td><td>제12조①2호다목</td></tr>
</table></div>
<ul>
<li><b>과세표준</b>: 무상취득은 시가인정액이 원칙이지만, 시가표준액 <b>1억 원 이하</b> 차량은 <b>시가인정액과 시가표준액 중 납세자가 정한 가액</b>으로 신고할 수 있습니다(지방세법 제10조의2②2호, 시행령 제14조의2).</li>
<li>부모·자녀 사이 이전은 대가를 낸 사실이 증명되지 않으면 <b>증여</b>로 봅니다(제7조⑪). 차량 세율은 매매든 증여든 같아 취득세 차이는 크지 않지만, 증여세 판단과 자금 흐름 증빙을 위해 <b>어떤 원인으로 이전하는지</b> 분명히 해 두는 것이 좋습니다.</li>
</ul>

<h2>3. 계산 예시</h2>
<p>성년 자녀가 아버지께 시가표준액 1,500만 원의 승용차를 받고, 10년 안에 부모님께 받은 다른 증여는 없다고 가정합니다(증여가액도 1,500만 원으로 평가된다고 가정).</p>
<div class="tbl"><table>
<tr><th>구분</th><th>계산</th><th>금액(원)</th></tr>
<tr><td>증여세</td><td>1,500만 원 − 증여재산공제 5,000만 원 → 과세표준 0</td><td><b>0</b></td></tr>
<tr><td>취득세(승용차)</td><td>1,500만 원 × 7%</td><td><b>1,050,000</b></td></tr>
<tr><td>참고: 경차라면</td><td>1,500만 원 × 4%</td><td>600,000</td></tr>
</table></div>
<p class="small">※ 이해를 돕기 위해 구성한 가상 사례이며 python으로 계산·검산했습니다. 취득세 본세 기준이며, 명의 이전 때 함께 내는 비용은 지자체 안내에 따라 별도로 확인하세요.</p>

<h2>4. 확인해 두실 점</h2>
<ul class="check">
<li>☐ 자녀가 <b>10년 안에</b> 부모님께 받은 다른 증여가 있는지 확인했다(공제 잔액).</li>
<li>☐ 차량의 <b>시가</b>(중고 시세)와 <b>시가표준액</b>을 확인했다.</li>
<li>☐ 증여인지 매매인지 정하고, 매매라면 <b>대금 이체 기록</b>을 남긴다.</li>
<li>☐ 공제 범위 안이라 낼 세금이 없더라도, 나중을 위해 <b>증여세 신고</b>로 기록을 남길지 검토했다(<a href="/column/25-gift-tax-deadline-return.html">칼럼 25</a>).</li>
</ul>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>자동차등록증</td><td>차종·연식·시가표준액</td></tr>
<tr><td>최근 10년 증여 내역</td><td>증여재산공제 잔액</td></tr>
<tr><td>중고차 시세 자료</td><td>시가 판단</td></tr>
</table></div>
''' + _CTA

BASIS = '2026.12.11 현행 법령 기준'
def HD(): return '<div class="ver">2026 Ver.</div><div class="brand"><img src="mark.png">세무법인 인성</div>'
def FT(n, basis=True, law=''): return (f'<div class="basis">{law + " · " if law else ""}{BASIS}</div>' if basis else '') + f'<div class="pg">{n} / 7</div>'

CARDS = [
f'''<div class="c bg-sunset">{HD()}
<div class="bokeh" style="left:90px;top:220px;width:120px;height:120px;background:#ffffff;opacity:.4"></div>
<div class="bokeh" style="left:860px;top:260px;width:90px;height:90px;background:#ffe3b0;opacity:.4"></div>
<div class="cv-glow"></div>
<img class="ch" src="ch/wink-thumb.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">부모님 차를 자녀에게</div><div class="t">명의 이전,<br>세금은 얼마?</div><div class="series">증여세 절세 series 18편</div></div>
{FT(1, False)}</div>''',
f'''<div class="c dk bg-cream">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#a0522d">고객님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:840px"><div class="who">최○○ 님</div><div class="say">아버지 차를<br>제 명의로 바꾸면<br><span class="mk">증여세</span> 내나요?</div></div>
<div class="bub r" style="right:60px;top:690px;width:680px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">공제 안이면 0원,<br><span class="hl">취득세</span>는 따로 내요</div></div>
<img class="ch" src="ch/smile-doc.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#a0522d">차값 평가 →</div>
{FT(2, False)}</div>''',
f'''<div class="c bg-forest">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">시가가 없으면 이 순서로</div><div class="h1" style="margin-top:8px">차값 평가</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#2fa36b">①</div><div class="tx">다시 살 때<br><span style="color:#1f8a57">예상 가격</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">장부가액<br><span style="color:#1b5fa8">취득가 − 감가상각</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">지방세<br><span style="color:#c0392b">시가표준액</span></div></div>
</div>
{FT(3, True, '상증법 제60조, 시행령 제52조①')}</div>''',
f'''<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:62px;font-weight:900;line-height:1.3;letter-spacing:-2px">증여세가 0원이면<br>취득세도<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">안 낸다?</span></div>
<div class="ox x" style="left:60px;top:640px"></div>
<img class="ch" src="ch/wow-none.svg" style="left:470px;top:620px;width:460px">
<div class="note" style="top:1020px">정답은 <b class="hl" style="font-weight:900">X</b>! 증여세와 별개로<br>명의 이전 때 <b style="font-weight:900">취득세</b>를 내요.</div>
{FT(4, True, '지방세법 제7조·제12조')}</div>''',
f'''<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">시가표준액 1,500만 원 승용차 (가상)</div><div class="h1" style="font-size:62px;margin-top:6px">세금 계산</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>증여세</small><b style="color:#2fa36b;font-size:60px">0원</b></div><div class="op">+</div><div class="bx"><small>취득세 7%</small><b style="color:#ff5c8a;font-size:60px">105만</b></div></div>
<div class="total" style="top:610px"><small>성년 자녀 공제 5천만 원 안</small><b>취득세만 105만 원</b><span>경차라면 4% = 60만 원</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e"><b style="color:#e0463c">10년 안 다른 증여</b>가<br>있으면 합산해서<br>공제 잔액 확인</div>
{FT(5, True, '상증법 제53조, 지방세법 제12조①2호')}</div>''',
f'''<div class="c bg-night">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:34px">차종별로 달라요</div><div class="h1" style="margin-top:8px">취득세 세율</div></div>
<div class="rows" style="top:390px">
 <div class="row"><div class="ic" style="background:#2fa36b">①</div><div class="tx">비영업용 승용차<br><span style="color:#1f8a57">7%</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">경차<br><span style="color:#1b5fa8">4%</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">시가표준액 1억 이하<br><span style="color:#c0392b">시가표준액 신고 가능</span></div></div>
</div>
{FT(6, True, '지방세법 제10조의2②2호·제12조①2호')}</div>''',
CTA('명의 이전 전에', '<span class="hl">공제 잔액</span> 확인!'),
]
