import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]
CTA = runpy.run_path(os.path.join(_D, 'cta.py'))['CTA']

NUM = 438
SLUG = 'apartment-gift-acquisition-tax-value-vs-gift-tax-market-value'
CAT = '증여세'
DATE = '2027-01-01'
TITLE = '아파트를 증여받으실 때 — 취득세 "시가인정액"과 증여세 "시가"는 다릅니다, 취득세 금액으로 증여세를 신고하면 덜 낸 세금과 가산세가 나올 수 있어요'
DESC = '증여세의 유사매매사례가액은 상속세 및 증여세법 시행령 제49조제4항에 따라 같은 단지 안에서 전용면적과 공동주택가격 차이가 5% 이내인 주택의 거래가액 등(신고한 경우 평가기준일 전 6개월부터 신고일까지)으로 정합니다. 국세청은 지방세법 시행령 제14조제5항에 따라 산정한 취득세 시가인정액은 상증법상 시가의 범위에 포함되지 않는다고 회신했습니다(사전-2026-법규재산-0278, 2026.4.20.). 2027-01-01 현행 법령 기준.'
OGDESC = '상속세 및 증여세법 제60조, 시행령 제49조①④, 시행규칙 제15조③, 국세청 사전-2026-법규재산-0278'
TAGS = ['증여세', '아파트증여', '유사매매사례가액', '시가인정액', '취득세', '부산세무사']
ALTS = ['아파트 증여 시가 (표지)', '아파트 증여 시가 (상담 질문)', '증여세 시가 vs 취득세 시가인정액 (목록)', '아파트 증여 시가 O·X 퀴즈', '시가 차이에 따른 증여세 (계산 예시)', '유사매매사례 기준 (숫자 타일)', '아파트 증여 시가 (상담 안내)']

BODY = """<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
아파트를 증여받으면 <b>증여세</b>(세무서)와 <b>취득세</b>(구청)를 함께 내야 합니다. 증여로 받는 부동산의 취득세도 원칙적으로 "시가인정액"(지방세법 제10조의2)으로 매기다 보니, 취득세 고지 금액을 그대로 증여세 신고에 쓰시는 분들이 계십니다. 그런데 국세청은 2026년 4월, <b>지방세법상 시가인정액은 증여세 시가가 아니다</b>라고 분명히 했습니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li>증여세의 시가는 <b>상증법</b>으로 정합니다. 아파트는 보통 <b>같은 단지·비슷한 면적·공동주택가격 5% 이내</b> 주택의 거래가액(유사매매사례가액)이 시가가 됩니다(시행령 제49조④, 시행규칙 제15조③).</li><li>지방세법에 따라 산정한 <b>취득세 시가인정액은 증여세 시가의 범위에 포함되지 않습니다</b>. 두 금액이 우연히 같을 수는 있지만 취득세 금액이 곧 증여세 시가는 아닙니다(사전-2026-법규재산-0278).</li><li>증여세를 신고하면 <b>평가기준일 전 6개월부터 신고일까지</b> 계약된 유사 거래만 유사매매사례가액으로 봅니다.</li></ol>
<div class="small" style="margin-top:8px">(상속세 및 증여세법 제60조, 시행령 제49조①②④, 시행규칙 제15조③ / 2027-01-01 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"어머니께 아파트를 증여받았는데 구청 취득세 신고 때 시가인정액이 2억 7천만 원으로 나왔습니다. 증여세도 이 금액으로 신고하면 되나요? 홈택스에는 같은 단지 거래가 3억 원으로 보이던데요."</div>

<h2>1. 국세청은 이렇게 답했습니다</h2>
<div class="tbl"><table>
<tr><th>해석</th><th>내용</th></tr>
<tr><td>사전-2026-법규재산-0278<br>(2026.4.20.)</td><td>모친에게 공동주택을 부담부증여받은 사안(홈택스 유사매매사례가액 2.3억 원, 취득세 시가인정액 약 2억 원)에서, 상증법 시행령 제49조④에 따라 시가를 산정할 때 <b>지방세법 시행령 제14조⑤의 유사부동산 시가인정액은 시가의 범위에 포함되지 않음</b>. 각 법령에 따라 산정한 금액이 우연히 같을 수는 있으나 지방세법상 시가인정액이 바로 상증법상 시가가 되는 것은 아님</td></tr>
</table></div>

<h2>2. 증여세 "유사매매사례가액"은 이렇게 찾습니다</h2>
<div class="tbl"><table>
<tr><th>요건(공동주택, 시행규칙 제15조③1호)</th><th>내용</th></tr>
<tr><td>같은 단지</td><td>평가대상 주택과 <b>동일한 공동주택단지</b> 안에 있을 것</td></tr>
<tr><td>면적</td><td>주거전용면적 차이가 <b>5% 이내</b></td></tr>
<tr><td>공시가격</td><td>공동주택가격 차이가 <b>5% 이내</b>(여러 채면 공동주택가격 차이가 가장 작은 주택)</td></tr>
<tr><td>기간</td><td>증여일 전 6개월 ~ 증여일 후 3개월(신고한 경우 <b>신고일까지</b>), 매매계약일 기준. 가장 가까운 날의 가액 적용(시행령 제49조①②④)</td></tr>
</table></div>
<p class="small">※ 해당 아파트 자체의 매매·감정·수용·경매 가액이 있으면 그것이 우선합니다(시행령 제49조② 단서). 평가 순서 전반은 <a href="/column/41-gift-property-valuation.html">칼럼 41</a>, 증여 취득세는 <a href="/column/51-house-gift-acquisition-tax.html">칼럼 51</a>을 참고하세요.</p>

<h2>3. 금액 차이에 따른 증여세 (가상 사례)</h2>
<p>성년 자녀가 어머니께 아파트를 증여받은 경우(다른 증여 없음)입니다.</p>
<div class="tbl"><table>
<tr><th>구분</th><th>증여세 시가(유사매매사례 3억)</th><th>취득세 시가인정액(2.7억)으로 신고</th></tr>
<tr><td>증여재산가액</td><td>3억 원</td><td>2억 7,000만 원</td></tr>
<tr><td>증여재산공제</td><td>5,000만 원</td><td>5,000만 원</td></tr>
<tr><td>과세표준</td><td>2억 5,000만 원</td><td>2억 2,000만 원</td></tr>
<tr><td>증여세(신고세액공제 3% 후)</td><td><b>3,880만 원</b></td><td>3,298만 원</td></tr>
</table></div>
<p>취득세 금액으로 신고하면 <b>582만 원</b>을 덜 신고한 셈이 되어, 나중에 세무서가 시가로 다시 계산하면 그 세액에 <b>과소신고가산세·납부지연가산세</b>가 붙을 수 있습니다.</p>
<p class="small">※ python으로 계산·검산한 가상 사례입니다. 증여세율(상증법 제26조·제56조), 증여재산공제 5,000만 원(제53조2호), 신고세액공제 3%(제69조②).</p>

<h2>4. 이런 점을 꼭 확인하세요</h2>
<ul>
<li>홈택스 <b>「상속·증여재산 평가하기」</b>에서 보이는 유사매매사례도 위 요건(단지·면적·공시가격 5%)에 맞는지 직접 확인하세요.</li>
<li>시세보다 낮게 평가받고 싶다면 감정평가를 받을 수 있지만, 기준금액에 미달하면 세무서가 다른 감정기관에 다시 감정합니다(시행령 제49조①2호).</li>
<li>신고 후에 계약된 거래는 유사매매사례가액에 넣지 않지만, 그 아파트 자체 거래나 평가심의위원회 심의 대상이 되는 경우는 따로 검토가 필요합니다.</li>
</ul>

<h2>5. 챙겨 두실 것</h2>
<ul class="check">
<li>☐ 증여 <b>등기접수일</b>(평가기준일) 확인</li>
<li>☐ 같은 단지 <b>실거래 내역</b>(계약일·전용면적·공동주택가격)</li>
<li>☐ 취득세 신고서·고지서(시가인정액) — 증여세와 따로 검토</li>
<li>☐ 부담부증여라면 대출·전세보증금 승계 서류</li>
</ul>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>등기부등본</td><td>증여일, 전용면적</td></tr>
<tr><td>단지 실거래가·공동주택가격</td><td>유사매매사례가액 해당 여부</td></tr>
<tr><td>감정평가 견적</td><td>감정가 신고 유불리</td></tr>
</table></div>
""" + _CTA

BASIS = '2027.01.01 현행 법령 기준'
def HD(): return '<div class="ver">2027 Ver.</div><div class="brand"><img src="mark.png">세무법인 인성</div>'
def FT(n, basis=True, law=''): return (f'<div class="basis">{law + " · " if law else ""}{BASIS}</div>' if basis else '') + f'<div class="pg">{n} / 7</div>'

CARDS = [
f"""<div class="c bg-night">{HD()}
<div class="bokeh" style="left:90px;top:220px;width:120px;height:120px;background:#ffe3b0;opacity:.25"></div>
<div class="bokeh" style="left:860px;top:260px;width:90px;height:90px;background:#bfe3ff;opacity:.3"></div>
<div class="cv-glow"></div>
<img class="ch" src="ch/wow-magnify.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">아파트 증여, 취득세 금액 그대로?</div><div class="t">증여세 시가는<br>따로 있어요</div><div class="series">증여세 절세 series 27편</div></div>
{FT(1, False)}</div>""",
f"""<div class="c dk bg-cream">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#a0522d">고객님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:840px"><div class="who">한○○ 고객님</div><div class="say">취득세 시가인정액 2.7억,<br>홈택스 유사 거래는 3억.<br><span class="mk">뭘로 신고하죠?</span></div></div>
<div class="bub r" style="right:60px;top:690px;width:680px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">증여세는<br><span class="hl">상증법 시가</span>로!</div></div>
<img class="ch" src="ch/smile-thumb.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#a0522d">차이점 →</div>
{FT(2, False)}</div>""",
f"""<div class="c bg-navy">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">같은 "시가"라도</div><div class="h1" style="margin-top:8px">법이 달라요</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#3d8bff">①</div><div class="tx">증여세(세무서)<br><span style="color:#1b5fa8">상증법 시가</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">②</div><div class="tx">취득세(구청)<br><span style="color:#1f8a57">지방세 시가인정액</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">취득세 금액은<br><span style="color:#c0392b">증여세 시가 아님</span></div></div>
</div>
{FT(3, True, '국세청 사전-2026-법규재산-0278')}</div>""",
f"""<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:60px;font-weight:900;line-height:1.3;letter-spacing:-2px">구청에서 정한<br>시가인정액으로<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">증여세 신고 OK?</span></div>
<div class="ox x" style="left:60px;top:640px"></div>
<img class="ch" src="ch/wow-none.svg" style="left:470px;top:620px;width:460px">
<div class="note" style="top:1020px">정답은 <b class="hl" style="font-weight:900">X</b>! 증여세는 상증법으로<br><b style="font-weight:900">시가를 따로 찾아야 해요</b></div>
{FT(4, True, '상증법 시행령 제49조④')}</div>""",
f"""<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">유사매매 3억 vs 시가인정액 2.7억 (가상)</div><div class="h1" style="font-size:62px;margin-top:6px">증여세 차이</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>3억 기준</small><b style="font-size:54px">3,880만</b></div><div class="op">vs</div><div class="bx"><small>2.7억 기준</small><b style="font-size:54px">3,298만</b></div></div>
<div class="total" style="top:610px"><small>덜 신고한 세액</small><b>582만 원</b><span>+ 과소신고·납부지연 가산세 위험</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e">성년 자녀<br><b style="color:#e0463c">공제 5천만 원</b></div>
{FT(5, True, '상증법 제26·53·56·69조')}</div>""",
f"""<div class="c bg-sunset">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:34px">아파트 유사매매사례</div><div class="h1" style="margin-top:8px">4가지 기준</div></div>
<div class="tiles" style="top:390px">
 <div class="tile t-blue"><div class="who">위치</div><div class="amt" style="font-size:54px">같은 단지</div></div>
 <div class="tile t-green"><div class="who">전용면적 차이</div><div class="amt" style="font-size:54px">5% 이내</div></div>
 <div class="tile t-green"><div class="who">공동주택가격 차이</div><div class="amt" style="font-size:54px">5% 이내</div></div>
 <div class="tile t-red"><div class="who">기간</div><div class="amt" style="font-size:48px">전 6개월~신고일</div></div>
</div>
<div class="abs" style="left:60px;right:60px;top:1060px;font-size:32px;font-weight:800;color:#fff">계약일 기준, 가장 가까운 거래 적용</div>
{FT(6, True, '상증법 시행규칙 제15조③, 시행령 제49조②')}</div>""",
CTA('아파트를 증여받으신다면,', '<span class="hl">증여세 시가</span>부터 확인!', '2027.01.01').replace('2026 Ver.', '2027 Ver.'),
]
