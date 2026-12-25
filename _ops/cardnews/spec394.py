import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]
CTA = runpy.run_path(os.path.join(_D, 'cta.py'))['CTA']

NUM = 394
SLUG = 'construction-loan-interest-capitalization'
CAT = '법인세'
DATE = '2026-12-25'
TITLE = '공장·사옥을 짓느라 대출을 받으셨다면 — 그 대출 이자는 준공될 때까지 비용이 아니라 건물 값(취득원가)에 더합니다(건설자금이자), 운영자금으로 돌려 쓴 부분과 준공 후 이자는 비용'
DESC = '법인세법 제28조제1항제3호와 시행령 제52조에 따라 사업용 유형·무형자산의 매입·제작·건설에 쓰인 특정차입금의 이자는 준공된 날까지 자본적 지출로 보아 자산 원본에 더하고, 그 차입금의 일시예금 이자수입은 뺍니다. 특정차입금 중 운영자금에 전용한 부분의 이자, 준공 후 남은 차입금의 이자는 손금입니다. 일반차입금 이자는 일정 계산 금액을 자본화할지 선택할 수 있습니다(제28조제2항). 2026-12-25 현행 법령 기준.'
OGDESC = '법인세법 제28조제1항제3호·제2항, 시행령 제52조'
TAGS = ['건설자금이자', '법인세', '공장신축', '사옥', '감가상각', '부산세무사']
ALTS = ['건설자금이자 (표지)', '건설자금이자 (상담 질문)', '건설자금이자 (처리 원칙)', '건설자금이자 (O·X 퀴즈)', '건설자금이자 (계산 예시)', '건설자금이자 (준공일 기준)', '건설자금이자 (상담 안내)']

BODY = """<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
법인이 <b>공장이나 사옥을 짓거나 큰 설비를 들이려고</b> 은행에서 시설자금 대출을 받는 경우가 많습니다. 매달 나가는 이자를 그해 비용으로 처리하고 싶으시겠지만, 세법은 <b>건설에 쓰인 대출의 이자를 준공될 때까지는 건물·설비 값에 더하도록</b> 합니다. 이것을 <b>건설자금이자</b>라고 하고, 나중에 <b>감가상각</b>을 통해 나눠서 비용이 됩니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li>사업용 유형·무형자산의 <b>매입·제작·건설에 쓰인 대출(특정차입금)</b>의 이자는 <b>준공된 날까지</b> 비용이 아니라 <b>자산 원가</b>에 더합니다. 대출금을 잠시 예금해 받은 이자는 뺍니다.</li><li>그 대출 중 <b>운영자금으로 돌려 쓴 부분</b>의 이자와 <b>준공 후</b> 남은 대출의 이자는 그해 <b>비용(손금)</b>입니다.</li><li>건설에 쓴 <b>일반차입금</b> 이자도 일정 계산식에 따른 금액을 자산에 더할지 <b>선택</b>할 수 있습니다.</li></ol>
<div class="small" style="margin-top:8px">(법인세법 제28조제1항제3호·제2항, 시행령 제52조 / 2026-12-25 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"올해 공장 신축 자금으로 10억 원을 대출받아 이자를 5,000만 원 냈습니다. 공장은 내년 봄에 완공되는데, 올해 이자를 비용으로 넣어도 되나요?"</div>

<h2>1. 처리 원칙</h2>
<div class="tbl"><table>
<tr><th>구분</th><th>처리</th><th>근거</th></tr>
<tr><td>건설 등에 쓰인 <b>특정차입금</b> 이자</td><td>준공된 날까지 <b>자본적 지출</b>(자산 원본에 가산)</td><td>시행령 제52조①②</td></tr>
<tr><td>특정차입금의 일시예금 <b>이자수입</b></td><td>원본에 더할 금액에서 <b>차감</b></td><td>시행령 제52조② 단서</td></tr>
<tr><td>특정차입금 중 <b>운영자금 전용</b> 부분 이자</td><td><b>손금</b></td><td>시행령 제52조③</td></tr>
<tr><td>연체이자를 원본에 더한 경우</td><td>더한 금액은 그해 자본적 지출, 그 원본에 붙는 이자는 손금</td><td>시행령 제52조④</td></tr>
<tr><td><b>준공 후</b> 남은 특정차입금 이자</td><td><b>손금</b></td><td>시행령 제52조⑤</td></tr>
<tr><td>건설에 쓴 <b>일반차입금</b> 이자</td><td>계산식에 따른 금액을 자본화할지 <b>선택</b></td><td>법인세법 제28조②, 시행령 제52조⑦</td></tr>
</table></div>
<p class="small">※ 건설 등에 쓰였는지가 분명하지 않은 차입금은 특정차입금에서 빠집니다(시행령 제52조①).</p>

<h2>2. "준공된 날"은 언제인가요?</h2>
<ul>
<li><b>토지 매입</b>: 대금을 청산한 날(그 전에 사업에 쓰면 사용 시작일)</li>
<li><b>건축물</b>: 「소득세법 시행령」 제162조의 취득일과 <b>실제로 쓰기 시작한 날</b> 중 빠른 날</li>
<li><b>그 밖의 설비 등</b>: 실제로 쓰기 시작한 날</li>
</ul>
<p class="small">(시행령 제52조⑥) 목적물이 <b>전부 준공된 날</b>을 기준으로 합니다(같은 조 ⑤ 후단).</p>

<h2>3. 계산 예시 (가상 사례)</h2>
<p>공장 신축용 특정차입금 <b>10억 원</b>(연 5%)의 올해 이자 <b>5,000만 원</b>을 냈고, 대출금 일부를 잠시 예금해 이자 <b>200만 원</b>을 받았으며, 공장은 내년에 준공된다고 가정합니다(전용·연체 없음, 과세표준 2억 원 이하 구간).</p>
<div class="tbl"><table>
<tr><th>구분</th><th>금액</th></tr>
<tr><td>올해 지급이자</td><td>5,000만 원</td></tr>
<tr><td>일시예금 이자수입 차감</td><td>− 200만 원</td></tr>
<tr><td>공장 원가에 더할 건설자금이자</td><td><b>4,800만 원</b></td></tr>
<tr><td>장부에 이자비용으로 넣었다면</td><td>4,800만 원 <b>손금불산입</b>(유보) → 올해 법인세 약 <b>480만 원</b> 증가</td></tr>
<tr><td>나중에</td><td>공장 취득원가에 포함되어 <b>감가상각</b>으로 나눠 손금</td></tr>
</table></div>
<p class="small">※ python으로 계산·검산한 가상 사례입니다. 세금이 없어지는 것이 아니라 <b>비용이 되는 시기가 늦춰지는 것</b>입니다. 지방소득세는 별도입니다.</p>

<h2>4. 챙겨 두실 것</h2>
<ul class="check">
<li>☐ 시설자금 대출은 <b>약정서에 용도(공장 신축 등)</b>가 드러나게 받아 두세요.</li>
<li>☐ 대출금 사용처를 <b>건설용·운영자금용</b>으로 나눠 기록하세요. 전용분 이자는 비용입니다.</li>
<li>☐ <b>사용승인일·실제 사용 시작일</b>을 확인해 준공일을 정하세요.</li>
<li>☐ 일반차입금 이자의 자본화 선택은 <b>세무조정 전에</b> 유불리를 비교하세요.</li>
<li>☐ 감가상각 방법·내용연수는 <a href="/column/40-corporate-depreciation.html">칼럼 40</a>을 보세요.</li>
</ul>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>대출 약정서·이자 내역</td><td>특정차입금 여부·이자</td></tr>
<tr><td>공사 계약서·기성 지급 내역</td><td>건설 지출 시기</td></tr>
<tr><td>사용승인서·준공 자료</td><td>준공된 날</td></tr>
</table></div>
""" + _CTA

BASIS = '2026.12.25 현행 법령 기준'
def HD(): return '<div class="ver">2026 Ver.</div><div class="brand"><img src="mark.png">세무법인 인성</div>'
def FT(n, basis=True, law=''): return (f'<div class="basis">{law + " · " if law else ""}{BASIS}</div>' if basis else '') + f'<div class="pg">{n} / 7</div>'

CARDS = [
f"""<div class="c bg-night">{HD()}
<div class="bokeh" style="left:90px;top:220px;width:120px;height:120px;background:#ffe3b0;opacity:.25"></div>
<div class="bokeh" style="left:860px;top:260px;width:90px;height:90px;background:#bfe3ff;opacity:.3"></div>
<div class="cv-glow"></div>
<img class="ch" src="ch/smile-calc.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">공장·사옥 신축 대출 이자</div><div class="t">준공까지는<br>건물 값에 더해요</div><div class="series">법인세 절세 series 25편</div></div>
{FT(1, False)}</div>""",
f"""<div class="c dk bg-cream">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#a0522d">대표님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:840px"><div class="who">권○○ 대표님</div><div class="say">공장 신축 대출 이자<br>5,000만 원을 냈어요.<br><span class="mk">올해 비용 되나요?</span></div></div>
<div class="bub r" style="right:60px;top:690px;width:680px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">준공 전이면<br><span class="hl">공장 원가</span>에 더해요</div></div>
<img class="ch" src="ch/smile-thumb.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#a0522d">원칙 보기 →</div>
{FT(2, False)}</div>""",
f"""<div class="c bg-navy">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">건설자금이자</div><div class="h1" style="margin-top:8px">처리 원칙</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#e0463c">①</div><div class="tx">건설용 대출 이자<br><span style="color:#c0392b">준공까지 자산 가산</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">②</div><div class="tx">운영자금 전용분<br><span style="color:#1f8a57">그해 비용</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">③</div><div class="tx">준공 후 이자<br><span style="color:#1b5fa8">그해 비용</span></div></div>
</div>
{FT(3, True, '법인세법 시행령 제52조②③⑤')}</div>""",
f"""<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:60px;font-weight:900;line-height:1.3;letter-spacing:-2px">건설자금이자는<br>영영 비용으로<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">인정되지 않는다?</span></div>
<div class="ox x" style="left:60px;top:640px"></div>
<img class="ch" src="ch/wow-none.svg" style="left:470px;top:620px;width:460px">
<div class="note" style="top:1020px">정답은 <b class="hl" style="font-weight:900">X</b>! 자산 원가에 들어가<br><b style="font-weight:900">감가상각으로 나눠 비용</b>이 돼요.</div>
{FT(4, True, '법인세법 시행령 제52조②')}</div>""",
f"""<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">대출 10억, 이자 5천만, 예금이자 200만 (가상)</div><div class="h1" style="font-size:62px;margin-top:6px">계산 예시</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>지급이자</small><b style="font-size:54px">5,000만</b></div><div class="op">−</div><div class="bx"><small>예금이자</small><b style="font-size:54px">200만</b></div></div>
<div class="total" style="top:610px"><small>공장 원가에 더할 금액</small><b>4,800만 원</b><span>올해 법인세 약 480만 원 증가(10% 구간)</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e">세금이 없어지는 게 아니라<br><b style="color:#e0463c">비용 시기가 늦춰져요</b></div>
{FT(5, True, '법인세법 제28조①3호, 제55조')}</div>""",
f"""<div class="c bg-sunset">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:34px">언제까지 자산에 넣나</div><div class="h1" style="margin-top:8px">준공된 날</div></div>
<div class="rows" style="top:390px">
 <div class="row"><div class="ic" style="background:#3d8bff">①</div><div class="tx">토지<br><span style="color:#1b5fa8">대금 청산일</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">②</div><div class="tx">건축물: 취득일과<br><span style="color:#1f8a57">사용 시작일 중 빠른 날</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">설비 등<br><span style="color:#c0392b">사용 시작일</span></div></div>
</div>
<div class="abs" style="left:60px;right:60px;top:1060px;font-size:34px;font-weight:800;color:#fff">대출금 사용처를 나눠 기록하세요!</div>
{FT(6, True, '법인세법 시행령 제52조⑥')}</div>""",
CTA('시설자금 대출 받으셨다면,', '<span class="hl">이자 처리</span> 확인!', '2026.12.25'),
]
