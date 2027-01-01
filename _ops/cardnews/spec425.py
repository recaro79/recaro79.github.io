import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]
CTA = runpy.run_path(os.path.join(_D, 'cta.py'))['CTA']

NUM = 425
SLUG = 'property-in-lieu-of-debt-payment-capital-gains-tax'
CAT = '양도소득세'
DATE = '2027-01-01'
TITLE = '빚 대신 부동산을 넘겨주셨다면 — 대물변제도 "양도"입니다, 갚은 빚이 곧 양도가액이고 가족 사이라면 시가·증여 추정까지 살펴야 합니다'
DESC = '채무의 변제에 갈음하여 부동산의 소유권을 넘기는 대물변제는 유상이전으로 양도소득세 과세대상입니다(소득세법 제88조제1호, 국세청 재일01254-315). 실지거래가액으로 양도차익을 계산할 때는 대물변제된 가액이 실지거래가액입니다(재산세과-174, 2009.1.14.). 특수관계인과의 거래는 부당행위계산(시가와 차이 3억 원 이상 또는 5% 이상)을, 배우자·직계존비속에게 넘기면 상증법 제44조 증여 추정을 확인해야 합니다. 2027-01-01 현행 법령 기준.'
OGDESC = '소득세법 제88조·제95조·제101조, 시행령 제162조·제167조, 상증법 제44조, 국세청 재산세과-174'
TAGS = ['양도소득세', '대물변제', '채무변제', '부당행위계산', '증여추정', '부산세무사']
ALTS = ['대물변제 양도소득세 (표지)', '대물변제 양도소득세 (상담 질문)', '대물변제 O·X 퀴즈', '대물변제 양도세 계산 예시', '가족 간 대물변제 주의 (숫자 타일)', '신고 전 챙길 것 (목록)', '대물변제 양도소득세 (상담 안내)']

BODY = """<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
사업을 하시다 보면 "돈으로 갚기 어려워서 가지고 있던 땅(상가)을 대신 넘겨 드렸다"는 경우가 생깁니다. 돈이 한 푼도 들어오지 않았으니 세금이 없을 것 같지만, 세법은 이것을 <b>부동산을 팔고 그 대금으로 빚을 갚은 것</b>과 똑같이 봅니다. 이것을 <b>대물변제</b>라고 하며, <b>양도소득세 신고 대상</b>입니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li>빚(채무)을 갚는 대신 부동산 소유권을 넘기는 <b>대물변제</b>는 유상이전이므로 <b>양도</b>입니다(소득세법 제88조제1호, 국세청 재일01254-315).</li><li>양도가액은 <b>대물변제된 가액</b>, 즉 그 부동산으로 갚은 것으로 한 <b>채무액</b>입니다(국세청 재산세과-174, 2009.1.14.).</li><li>가족·특수관계인에게 넘길 때는 <b>시가와의 차이</b>(부당행위계산)와, 배우자·직계존비속이라면 <b>증여 추정</b>(상증법 제44조)까지 확인하셔야 합니다.</li></ol>
<div class="small" style="margin-top:8px">(소득세법 제88조·제101조, 시행령 제162조·제167조, 상속세 및 증여세법 제44조 / 2027-01-01 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"거래처에 갚아야 할 돈 2억 원이 있었는데, 현금이 없어 10년 전 1억 원에 산 상가를 대신 넘겨주기로 했습니다. 받은 돈이 없는데도 양도세를 내야 하나요?"</div>

<h2>1. 국세청은 이렇게 봅니다</h2>
<div class="tbl"><table>
<tr><th>해석</th><th>내용</th></tr>
<tr><td>재일01254-315(1992.2.7.)</td><td>타인에 대한 채무변제에 갈음하여 소유 부동산이 대물변제되는 경우에도 <b>유상이전</b>에 해당하여 <b>양도소득세가 과세</b></td></tr>
<tr><td>재산세과-174(2009.1.14.)</td><td>채무액 또는 위자료에 갈음하여 부동산으로 대물변제하면 양도에 해당하며, 실지거래가액으로 양도차익을 계산할 때 <b>대물변제된 가액이 실지거래된 가액</b></td></tr>
<tr><td>조심2010중3383(2010.12.27.)</td><td>차용금을 갚지 못해 토지를 대물변제로 넘긴 사안에서 <b>차용금 원금에 이자상당액을 더한 금액</b>을 양도가액으로 본 처분이 정당하다고 결정(이자까지 함께 소멸시키기로 한 경우)</td></tr>
<tr><td>재일46014-2572(1996.11.22.)</td><td>대물변제하는 부동산의 양도·취득시기는 <b>소유권이전등기 접수일</b></td></tr>
<tr><td>서면4팀-1816(2006.6.16.)</td><td>이혼 시 <b>재산분할</b>로 넘기는 것은 양도가 아니지만, <b>위자료 지급에 갈음</b>해 부동산으로 대물변제하면 양도</td></tr>
</table></div>
<p class="small">※ 소득세법 제88조제1호는 "양도"를 등기와 관계없이 매도·교환·현물출자 등으로 자산을 <b>유상으로 사실상 이전</b>하는 것으로 정합니다. 대금을 청산한 날이 분명하지 않으면 등기접수일을 양도시기로 봅니다(시행령 제162조①1호). 이혼 재산분할은 <a href="/column/91-divorce-property-division-tax.html">칼럼 91</a>을 참고하세요.</p>

<h2>2. 세금은 이렇게 계산합니다 (가상 사례)</h2>
<p>사연처럼 <b>10년 전 1억 원</b>에 취득한 상가(건물·토지)로 <b>채무 2억 원</b>을 대물변제한 경우입니다(필요경비는 없다고 가정).</p>
<div class="tbl"><table>
<tr><th>구분</th><th>금액</th></tr>
<tr><td>양도가액(대물변제된 채무액)</td><td>2억 원</td></tr>
<tr><td>취득가액</td><td>1억 원</td></tr>
<tr><td>양도차익</td><td>1억 원</td></tr>
<tr><td>장기보유 특별공제(10년 이상 11년 미만 20%)</td><td>2,000만 원</td></tr>
<tr><td>양도소득금액</td><td>8,000만 원</td></tr>
<tr><td>양도소득 기본공제</td><td>250만 원</td></tr>
<tr><td>과세표준</td><td>7,750만 원</td></tr>
<tr><td>산출세액(624만 원 + 5,000만 원 초과분 × 24%)</td><td><b>1,284만 원</b>(지방소득세 별도)</td></tr>
</table></div>
<p>돈은 한 푼도 받지 않았지만 <b>2억 원에 판 것</b>과 같게 계산됩니다. 세금을 낼 현금이 따로 필요하다는 점을 미리 준비하셔야 합니다.</p>
<p class="small">※ python으로 계산·검산한 가상 사례입니다. 장기보유 특별공제 표1(소득세법 제95조②), 기본세율(제55조①)을 적용했습니다. 비사업용 토지·주택 등은 세율·공제가 달라집니다.</p>

<h2>3. 가족에게 넘기신다면 더 조심하세요</h2>
<div class="tbl"><table>
<tr><th>확인할 것</th><th>내용</th><th>근거</th></tr>
<tr><td>시가보다 적은 채무로 넘긴 경우</td><td>특수관계인에게 시가보다 낮게 양도하고 차이가 <b>3억 원 이상이거나 시가의 5% 이상</b>이면 <b>시가</b>로 양도가액을 다시 계산</td><td>소득세법 제101조, 시행령 제167조③④</td></tr>
<tr><td>배우자·자녀·부모에게 넘긴 경우</td><td>배우자·직계존비속에게 양도한 재산은 <b>증여받은 것으로 추정</b>. 실제로 빚이 있었고 그 빚을 갚은 것임을 <b>대가관계로 명백히</b> 밝혀야 함</td><td>상증법 제44조①③5호</td></tr>
</table></div>
<p class="small">※ 가족 간 매매와 증여 추정은 <a href="/column/105-family-sale-gift-presumption.html">칼럼 105</a>, 특수관계인 저가 양도는 <a href="/column/18-related-party-low-price-sale.html">칼럼 18</a>을 참고하세요.</p>

<h2>4. 이런 점을 꼭 확인하세요</h2>
<ul>
<li>원래 빚이 있었다는 증거(<b>차용증·이체 내역·거래 원장</b>)와 대물변제 <b>약정서</b>를 꼭 남기세요.</li>
<li>넘기는 부동산의 <b>시가</b>(감정가·유사 매매가)가 채무액과 크게 다르면 문제가 될 수 있습니다.</li>
<li>양도일이 속하는 달의 말일부터 <b>2개월 안에 예정신고</b>를 해야 합니다(<a href="/column/50-capital-gains-preliminary-return.html">칼럼 50</a>).</li>
<li>넘기는 것이 <b>1세대1주택</b>이라면 일반 매매와 마찬가지로 비과세 요건을 따져 볼 수 있습니다.</li>
</ul>

<h2>5. 챙겨 두실 것</h2>
<ul class="check">
<li>☐ 채무를 증명하는 <b>차용증·계약서·이체 내역</b></li>
<li>☐ <b>대물변제 약정서</b>(채무액·대상 부동산·소멸하는 채무 범위)</li>
<li>☐ 부동산 <b>취득 계약서</b>와 필요경비 영수증</li>
<li>☐ 시가를 확인할 <b>감정평가서</b>나 주변 매매 사례</li>
</ul>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>채무 관련 서류</td><td>채무의 실재와 금액</td></tr>
<tr><td>등기부등본·취득 계약서</td><td>취득가액·보유기간</td></tr>
<tr><td>상대방과의 관계</td><td>특수관계·증여 추정 해당 여부</td></tr>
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
<div class="cv-txt"><div class="kick">돈은 안 받았는데 세금이?</div><div class="t">빚 대신 넘긴 부동산<br>양도세 냅니다</div><div class="series">양도세 절세 series 54편</div></div>
{FT(1, False)}</div>""",
f"""<div class="c dk bg-cream">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#a0522d">고객님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:840px"><div class="who">정○○ 고객님</div><div class="say">빚 2억 대신<br>상가를 넘겨줬어요.<br><span class="mk">받은 돈이 없는데요?</span></div></div>
<div class="bub r" style="right:60px;top:690px;width:680px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">세법상 <span class="hl">2억에 판 것</span>과<br>똑같이 봐요</div></div>
<img class="ch" src="ch/smile-thumb.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#a0522d">퀴즈 →</div>
{FT(2, False)}</div>""",
f"""<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:60px;font-weight:900;line-height:1.3;letter-spacing:-2px">현금을 안 받았으니<br>대물변제는<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">양도가 아니다?</span></div>
<div class="ox x" style="left:60px;top:640px"></div>
<img class="ch" src="ch/wow-none.svg" style="left:470px;top:620px;width:460px">
<div class="note" style="top:1020px">정답은 <b class="hl" style="font-weight:900">X</b>! 빚이 없어진 것이<br><b style="font-weight:900">대가라서 유상 양도예요.</b></div>
{FT(3, True, '소득세법 제88조1호, 국세청 재일01254-315')}</div>""",
f"""<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">10년 전 1억 상가로 빚 2억 변제 (가상)</div><div class="h1" style="font-size:62px;margin-top:6px">양도세는?</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>양도가액(채무액)</small><b style="font-size:54px">2억</b></div><div class="op">−</div><div class="bx"><small>취득가액</small><b style="font-size:54px">1억</b></div></div>
<div class="total" style="top:610px"><small>산출세액</small><b>1,284만 원</b><span>장특공 20%·기본공제 250만 원 반영</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e">세금 낼 현금을<br><b style="color:#e0463c">따로 준비하세요</b></div>
{FT(4, True, '소득세법 제55조·제95조, 국세청 재산세과-174')}</div>""",
f"""<div class="c bg-navy">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">가족에게 넘긴다면</div><div class="h1" style="margin-top:8px">두 가지 주의</div></div>
<div class="tiles" style="top:390px">
 <div class="tile t-red"><div class="who">시가와 차이</div><div class="amt" style="font-size:52px">3억·5%</div></div>
 <div class="tile t-blue"><div class="who">배우자·자녀·부모</div><div class="amt" style="font-size:52px">증여 추정</div></div>
</div>
<div class="abs" style="left:60px;right:60px;top:700px;font-size:36px;font-weight:700;color:#fff;line-height:1.5">차이가 크면 <span class="hl">시가로 다시 계산</span><br>빚이 진짜였다는 <span class="hl">증거</span>가 필요해요</div>
<img class="ch" src="ch/wink-doc.svg" style="right:30px;top:850px;width:360px">
{FT(5, True, '소득세법 시행령 제167조, 상증법 제44조')}</div>""",
f"""<div class="c bg-sunset">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:34px">넘기기 전에</div><div class="h1" style="margin-top:8px">챙기실 것</div></div>
<div class="rows" style="top:390px">
 <div class="row"><div class="ic" style="background:#3d8bff">①</div><div class="tx">차용증·이체 내역<br><span style="color:#1b5fa8">빚의 증거</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">②</div><div class="tx">대물변제<br><span style="color:#1f8a57">약정서</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">2개월 안<br><span style="color:#c0392b">양도세 예정신고</span></div></div>
</div>
<div class="abs" style="left:60px;right:60px;top:1060px;font-size:34px;font-weight:800;color:#fff">양도시기는 등기접수일!</div>
{FT(6, True, '소득세법 시행령 제162조, 국세청 재일46014-2572')}</div>""",
CTA('빚 대신 부동산을 넘기신다면,', '<span class="hl">양도세</span>부터 확인!', '2027.01.01').replace('2026 Ver.', '2027 Ver.'),
]
