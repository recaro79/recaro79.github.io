import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]
CTA = runpy.run_path(os.path.join(_D, 'cta.py'))['CTA']

NUM = 408
SLUG = 'corporate-foreign-currency-valuation-method'
CAT = '법인세'
DATE = '2026-12-25'
TITLE = '달러 예금·수출 외상매출금이 있는 법인이라면 — 연말 환율로 평가할지(평가손익 인식) 처음 환율 그대로 둘지 신고로 정합니다, 한 번 정하면 5개 사업연도 유지'
DESC = '법인세법 시행령 제76조제2항에 따라 금융회사 등이 아닌 법인은 화폐성 외화자산·부채(달러 예금, 외화 외상매출금·외상매입금, 외화 차입금 등)를 ① 취득일·발생일 현재 매매기준율로 두는 방법 또는 ② 사업연도 종료일 현재 매매기준율로 평가하는 방법 중 신고한 방법으로 평가합니다. ②를 처음 적용하려면 그 사업연도 법인세 신고 때 화폐성외화자산등평가방법신고서를 내야 하고, 신고한 방법은 5개 사업연도가 지나야 바꿀 수 있습니다. 평가차손익과 실제 상환 때의 차손익은 그 사업연도 익금·손금입니다. 2026-12-25 현행 법령 기준.'
OGDESC = '법인세법 시행령 제76조제2항~제7항'
TAGS = ['외화환산', '환율', '수출법인', '법인세', '외화예금', '부산세무사']
ALTS = ['법인 외화자산 평가 (표지)', '법인 외화자산 평가 (상담 질문)', '법인 외화자산 평가 (두 가지 방법)', '법인 외화자산 평가 (O·X 퀴즈)', '법인 외화자산 평가 (계산 예시)', '법인 외화자산 평가 (신고 방법)', '법인 외화자산 평가 (상담 안내)']

BODY = """<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
수출입을 하거나 달러 예금이 있는 법인은 <b>연말 환율</b>이 오르내릴 때마다 장부상 원화 금액이 달라집니다. 이 차이를 법인세에서 <b>올해 이익·손실로 볼지</b>, 아니면 실제로 돈을 받거나 갚을 때까지 <b>처음 환율 그대로 둘지</b>는 법인이 <b>신고한 방법</b>에 따라 정해집니다. 환율이 크게 움직인 해에는 법인세가 꽤 달라질 수 있습니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li>금융회사가 아닌 법인의 <b>화폐성 외화자산·부채</b>(달러 예금, 외화 외상매출금·매입금, 외화 차입금 등)는 ① <b>취득일·발생일 환율</b> 또는 ② <b>사업연도 종료일 매매기준율</b> 중 신고한 방법으로 평가합니다.</li><li>②를 쓰려면 처음 적용하는 사업연도의 법인세 신고 때 <b>평가방법신고서</b>를 내야 하고, 신고하지 않으면 ①입니다. 신고한 방법은 <b>5개 사업연도</b>가 지나야 바꿀 수 있습니다.</li><li>평가로 생긴 차익·차손, 실제로 <b>받거나 갚을 때</b> 생긴 환차손익은 그 사업연도의 익금·손금입니다.</li></ol>
<div class="small" style="margin-top:8px">(법인세법 시행령 제76조제2항~제7항 / 2026-12-25 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"수출 대금으로 받은 10만 달러를 달러 예금에 넣어 두었는데, 연말 환율이 많이 올랐습니다. 아직 원화로 바꾸지 않았는데 법인세에 이익으로 잡히나요?"</div>

<h2>1. 두 가지 평가 방법</h2>
<div class="tbl"><table>
<tr><th>방법</th><th>내용</th><th>환율 변동의 법인세 반영 시기</th></tr>
<tr><td>① 취득일·발생일 환율법(기본)</td><td>외화자산·부채를 <b>취득일·발생일</b> 매매기준율 그대로 둠</td><td>실제로 <b>상환받거나 상환할 때</b></td></tr>
<tr><td>② 사업연도 종료일 환율법(신고)</td><td>매년 <b>사업연도 종료일</b> 매매기준율로 평가</td><td>매년 말 <b>평가손익</b>으로 반영</td></tr>
</table></div>
<p class="small">※ 화폐성 외화자산·부채의 환위험을 피하려고 보유한 통화선도 등도 같은 방법으로 평가합니다(시행령 제76조②). 금융회사 등은 사업연도 종료일 환율로 평가해야 합니다(같은 조 ①).</p>

<h2>2. 계산 예시 (가상 사례)</h2>
<p>12월 결산 법인이 수출 대금 <b>10만 달러</b>를 받을 당시 환율이 <b>1,300원</b>(장부 1억 3,000만 원)이었고, 사업연도 종료일 매매기준율이 <b>1,450원</b>이라고 가정합니다.</p>
<div class="tbl"><table>
<tr><th>구분</th><th>① 취득일 환율법</th><th>② 종료일 환율법</th></tr>
<tr><td>연말 원화 평가액</td><td>1억 3,000만 원(그대로)</td><td>1억 4,500만 원</td></tr>
<tr><td>올해 익금(평가이익)</td><td>0원</td><td><b>1,500만 원</b></td></tr>
<tr><td>내년에 1,400원에 원화로 바꾸면</td><td>환차익 1,000만 원(내년 익금)</td><td>환차손 500만 원(내년 손금)</td></tr>
</table></div>
<p class="small">※ python으로 계산·검산한 가상 사례입니다. 두 방법 모두 결국 총액(1,000만 원 이익)은 같고, <b>어느 해에 반영되느냐</b>가 달라집니다. 환율이 떨어진 해에는 ②가 평가손실을 먼저 손금으로 잡아 줍니다.</p>

<h2>3. 신고·서류</h2>
<ul>
<li>②를 처음 적용하거나 5개 사업연도 후 방법을 바꾸려면, 그 사업연도 법인세 신고 때 <b>화폐성외화자산등평가방법신고서</b>를 냅니다(시행령 제76조⑥).</li>
<li>평가를 한 법인은 법인세 신고 때 <b>외화자산등평가차손익조정명세서</b>를 냅니다(같은 조 ⑦).</li>
<li>한 번 신고한 방법은 신고한 방법을 적용한 사업연도를 포함해 <b>5개 사업연도가 지난 후</b>에 바꿀 수 있습니다(같은 조 ③).</li>
</ul>

<h2>4. 챙겨 두실 것</h2>
<ul class="check">
<li>☐ 외화 예금·외상매출금·매입금·차입금의 <b>발생일 환율</b>을 기록해 두세요.</li>
<li>☐ 결산일의 <b>매매기준율</b>을 확인하세요.</li>
<li>☐ 환율이 크게 오른 해·내린 해 어느 쪽이 유리한지 <b>평가방법을 미리 검토</b>하세요(5년 유지).</li>
<li>☐ 법인 결산 전 점검은 <a href="/column/286-year-end-corporate-closing-checklist.html">칼럼 286</a>을 보세요.</li>
</ul>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>외화 계좌 잔액·거래내역</td><td>외화자산 금액·발생일</td></tr>
<tr><td>수출입 인보이스·외상 장부</td><td>외화채권·채무</td></tr>
<tr><td>직전 법인세 신고서(평가방법 신고 여부)</td><td>현재 적용 방법</td></tr>
</table></div>
""" + _CTA

BASIS = '2026.12.25 현행 법령 기준'
def HD(): return '<div class="ver">2026 Ver.</div><div class="brand"><img src="mark.png">세무법인 인성</div>'
def FT(n, basis=True, law=''): return (f'<div class="basis">{law + " · " if law else ""}{BASIS}</div>' if basis else '') + f'<div class="pg">{n} / 7</div>'

CARDS = [
f"""<div class="c bg-night">{HD()}
<div class="bokeh" style="left:90px;top:220px;width:120px;height:120px;background:#bfe3ff;opacity:.25"></div>
<div class="bokeh" style="left:860px;top:260px;width:90px;height:90px;background:#ffe3b0;opacity:.3"></div>
<div class="cv-glow"></div>
<img class="ch" src="ch/smile-calc.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">달러 예금·외상매출금 있는 법인</div><div class="t">연말 환율 평가,<br>신고로 정해요</div><div class="series">법인세 절세 series 27편</div></div>
{FT(1, False)}</div>""",
f"""<div class="c dk bg-cream">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#a0522d">대표님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:840px"><div class="who">박○○ 대표님</div><div class="say">10만 달러를 그대로 두었는데<br>연말 환율이 올랐어요.<br><span class="mk">이익으로 잡히나요?</span></div></div>
<div class="bub r" style="right:60px;top:690px;width:680px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">신고한 <span class="hl">평가방법</span>에<br>따라 달라요</div></div>
<img class="ch" src="ch/smile-thumb.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#a0522d">두 방법 →</div>
{FT(2, False)}</div>""",
f"""<div class="c bg-navy">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">화폐성 외화자산·부채</div><div class="h1" style="margin-top:8px">두 가지 방법</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#3d8bff">①</div><div class="tx">취득일 환율 유지<br><span style="color:#1b5fa8">(신고 없으면 기본)</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">②</div><div class="tx">사업연도 종료일<br><span style="color:#c0392b">매매기준율 평가</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">③</div><div class="tx">한 번 정하면<br><span style="color:#1f8a57">5개 사업연도 유지</span></div></div>
</div>
{FT(3, True, '법인세법 시행령 제76조②③')}</div>""",
f"""<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:60px;font-weight:900;line-height:1.3;letter-spacing:-2px">신고하지 않아도<br>연말 환율로<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">평가한다?</span></div>
<div class="ox x" style="left:60px;top:640px"></div>
<img class="ch" src="ch/wow-none.svg" style="left:470px;top:620px;width:460px">
<div class="note" style="top:1020px">정답은 <b class="hl" style="font-weight:900">X</b>! 신고 전에는<br><b style="font-weight:900">취득일 환율 방법</b>이 적용돼요.</div>
{FT(4, True, '법인세법 시행령 제76조② 단서')}</div>""",
f"""<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">10만 달러, 1,300원 → 연말 1,450원 (가상)</div><div class="h1" style="font-size:62px;margin-top:6px">올해 익금</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>① 취득일 환율</small><b style="font-size:54px">0원</b></div><div class="op">vs</div><div class="bx"><small>② 종료일 환율</small><b style="color:#e0463c;font-size:54px">1,500만</b></div></div>
<div class="total" style="top:610px"><small>총액은 같고</small><b>반영 시기만 달라요</b><span>상환 때 차액 정산</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e">환율이 내린 해엔<br><b style="color:#2fa36b">②가 손실 먼저 인정</b></div>
{FT(5, True, '법인세법 시행령 제76조④⑤')}</div>""",
f"""<div class="c bg-sunset">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:34px">법인세 신고 때</div><div class="h1" style="margin-top:8px">내야 할 서류</div></div>
<div class="rows" style="top:390px">
 <div class="row"><div class="ic" style="background:#3d8bff">①</div><div class="tx">②를 처음 쓸 때<br><span style="color:#1b5fa8">평가방법신고서</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">②</div><div class="tx">평가했다면<br><span style="color:#1f8a57">평가차손익조정명세서</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">바꾸려면<br><span style="color:#c0392b">5개 사업연도 후</span></div></div>
</div>
<div class="abs" style="left:60px;right:60px;top:1060px;font-size:34px;font-weight:800;color:#fff">결산 전에 방법부터 검토하세요!</div>
{FT(6, True, '법인세법 시행령 제76조③⑥⑦')}</div>""",
CTA('외화 거래가 있는 법인이라면,', '<span class="hl">평가방법</span> 확인!', '2026.12.25'),
]
