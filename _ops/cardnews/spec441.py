import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]
CTA = runpy.run_path(os.path.join(_D, 'cta.py'))['CTA']

NUM = 441
SLUG = 'returned-prior-gift-not-double-added-inheritance'
CAT = '상속세'
DATE = '2027-01-01'
TITLE = '부모님께 받은 돈을 생전에 돌려드렸다면 — 그 돈이 상속재산에 들어가 있으면 "사전증여재산"으로 또 더하지 않습니다(조세심판원)'
DESC = '상속개시일 전 10년 이내 상속인에게 증여한 재산은 상속세 과세가액에 더합니다(상증법 제13조①1호). 그런데 조세심판원은 실질적으로 사전증여재산이 반환된 후 사망하여 그 반환된 재산이 본래의 상속재산에 포함되면, 이를 합산대상 사전증여재산으로 보지 않아 이중으로 산입하지 않아야 하고, 이때 그 부분 증여세액은 상속세에서 공제하지 않는다고 결정했습니다(조심 2019전4581, 2021.4.15.). 2027-01-01 현행 법령 기준.'
OGDESC = '상속세 및 증여세법 제4조④·제13조①·제28조, 조세심판원 조심 2019전4581'
TAGS = ['상속세', '사전증여재산', '증여반환', '이중과세', '조세심판원', '부산세무사']
ALTS = ['사전증여 반환 상속세 (표지)', '사전증여 반환 상속세 (상담 질문)', '사전증여 반환 O·X 퀴즈', '판단 기준 (목록)', '이중 합산 비교 (계산 예시)', '숫자로 보는 사전증여 (숫자 타일)', '사전증여 반환 상속세 (상담 안내)']

BODY = """<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
부모님께 미리 받은 재산은 돌아가신 날부터 거꾸로 <b>10년 안</b>이면 상속세를 계산할 때 다시 더합니다. 그런데 받은 돈을 나중에 부모님 병원비·요양원 보증금 등으로 <b>돌려드렸고</b>, 그 돈이 부모님 재산으로 남아 <b>상속재산</b>에 잡혔다면 어떻게 될까요? 조세심판원은 <b>두 번 더하면 안 된다</b>고 판단했습니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li>상속인이 10년 안에 받은 증여재산은 상속세 과세가액에 더합니다(상증법 제13조①1호).</li><li>그러나 받은 재산을 <b>실질적으로 반환</b>하고 그 재산이 부모님의 <b>본래 상속재산에 포함</b>되었다면, 그 부분은 <b>사전증여재산으로 다시 더하지 않습니다</b>(조심 2019전4581).</li><li>이때 더하지 않은 부분에 대해 냈던 <b>증여세는 상속세에서 공제하지 않습니다</b>. 반환 사실은 <b>금융거래 내역</b>으로 객관적으로 입증해야 합니다.</li></ol>
<div class="small" style="margin-top:8px">(상속세 및 증여세법 제4조④·제13조①·제28조 / 2027-01-01 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"어머니께 10년 전에 받은 돈 중 일부를 어머니 요양원 보증금으로 제가 대신 냈습니다. 그 보증금은 어머니 상속재산으로 신고했는데, 처음 받은 증여까지 전부 또 더해야 하나요?"</div>

<h2>1. 조세심판원은 이렇게 판단했습니다</h2>
<div class="tbl"><table>
<tr><th>결정</th><th>내용</th></tr>
<tr><td>조심 2019전4581<br>(2021.4.15.)</td><td>배우자에게 증여받은 금액 중 일부로 배우자의 실버타운 입주보증금을 대신 낸 사안. 상속세 과세가액을 산정할 때 <b>실질적으로 사전증여재산이 반환된 후 사망</b>하여 그 반환된 재산이 <b>본래의 상속재산에 포함</b>되어 과세가액에 들어가는 경우, 이를 <b>합산대상 사전증여재산에 해당하지 않는 것</b>으로 보아 <b>이중으로 산입하지 않도록</b> 해석함이 타당하고, 이 경우 합산하지 않은 사전증여재산에 대한 <b>증여세액은 상속세 산출세액에서 공제되지 않는 것</b>으로 봄. 처분청의 경정청구 거부는 잘못</td></tr>
</table></div>
<p class="small">※ 결정문에 인용된 상속세및증여세 집행기준 13-0-6도 "증여한 재산을 증여세 신고기한이 지나 반환받고 사망하여 증여세가 부과된 경우로서 반환받은 재산이 상속재산에 포함되어 상속세가 과세되는 때에는 사전증여재산에 해당하지 않는다"고 정하고 있습니다. 처분청은 증여받은 원래 돈이 그대로 반환된 경우만 해당한다고 주장했지만, 심판원은 반환 사실이 금융거래로 확인된 점을 중시했습니다. 심판례는 개별 사실관계에 따른 판단입니다.</p>

<h2>2. 이렇게 판단합니다</h2>
<div class="tbl"><table>
<tr><th>상황</th><th>상속세 계산</th></tr>
<tr><td>받은 재산을 그대로 가지고 있음</td><td>사전증여재산으로 합산(증여세액은 공제)</td></tr>
<tr><td>받은 재산을 부모님께 반환했고 그 재산이 상속재산에 포함</td><td>상속재산으로만 계산, <b>사전증여로는 다시 합산하지 않음</b>(그 부분 증여세액 공제 없음)</td></tr>
<tr><td>반환했다고 하지만 부모님이 그 돈을 이미 다 쓰셨음</td><td>상속재산에 없으므로 이중 산입 문제가 아니라 사전증여 합산 여부로 판단</td></tr>
</table></div>

<h2>3. 이중 합산 비교 (가상 사례)</h2>
<div class="tbl"><table>
<tr><th>구분</th><th>이중으로 더한 경우</th><th>심판원 판단대로</th></tr>
<tr><td>어머니께 받은 사전증여(8년 전)</td><td>2억 원 합산</td><td>1억 원만 합산(반환분 1억 원 제외)</td></tr>
<tr><td>반환한 1억 원(요양원 보증금, 상속재산)</td><td>1억 원 포함</td><td>1억 원 포함</td></tr>
<tr><td>과세가액에 들어간 금액</td><td>3억 원</td><td><b>2억 원</b></td></tr>
<tr><td>증여세액공제</td><td>2억 원분 증여세</td><td>1억 원분 증여세</td></tr>
</table></div>
<p>같은 1억 원이 과세가액에 <b>두 번 들어가는 것</b>을 막는 것이 핵심입니다. 실제 절세 효과는 상속세율 구간과 공제받지 못하게 되는 증여세액에 따라 달라집니다.</p>
<p class="small">※ 가상 사례입니다. 사전증여 합산은 상증법 제13조①1호, 증여세액공제는 제28조에 따릅니다.</p>

<h2>4. 이런 점을 꼭 확인하세요</h2>
<ul>
<li>반환은 <b>이체 내역</b> 등으로 누구 돈이 어디로 갔는지 분명히 남겨야 합니다. 현금 전달은 입증이 어렵습니다.</li>
<li>금전이 아닌 재산은 증여세 신고기한(3개월) 안에 돌려주면 처음부터 증여가 없던 것으로 보고, 그 후 3개월 안 반환분은 반환에 증여세가 없지만, <b>금전은 이 특례가 없어</b> 반환도 증여가 될 수 있습니다(상증법 제4조④, <a href="/column/25-gift-tax-deadline-return.html">칼럼 25</a>).</li>
<li>이미 상속세를 냈다면 <b>경정청구</b>로 바로잡을 수 있는지 검토하세요(<a href="/column/32-inheritance-tax-after-filing.html">칼럼 32</a>).</li>
<li>사전증여 합산 전반은 <a href="/column/15-prior-gift-inheritance-addition.html">칼럼 15</a>를 참고하세요.</li>
</ul>

<h2>5. 챙겨 두실 것</h2>
<ul class="check">
<li>☐ 당초 <b>증여세 신고서</b>와 증여 금액·날짜</li>
<li>☐ 부모님께 돌려드린 <b>이체 내역</b>(병원비·보증금 대납 영수증 등)</li>
<li>☐ 그 돈이 부모님 재산(보증금·예금)으로 남아 있었다는 자료</li>
<li>☐ 상속세 신고서의 상속재산·사전증여 합산 내역</li>
</ul>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>증여·반환 금융자료</td><td>실질적 반환 입증</td></tr>
<tr><td>상속재산 목록</td><td>반환 재산 포함 여부</td></tr>
<tr><td>상속세 신고서</td><td>경정청구 가능 여부</td></tr>
</table></div>
""" + _CTA

BASIS = '2027.01.01 현행 법령 기준'
def HD(): return '<div class="ver">2027 Ver.</div><div class="brand"><img src="mark.png">세무법인 인성</div>'
def FT(n, basis=True, law=''): return (f'<div class="basis">{law + " · " if law else ""}{BASIS}</div>' if basis else '') + f'<div class="pg">{n} / 7</div>'

CARDS = [
f"""<div class="c bg-forest">{HD()}
<div class="bokeh" style="left:90px;top:220px;width:120px;height:120px;background:#ffe3b0;opacity:.25"></div>
<div class="bokeh" style="left:860px;top:260px;width:90px;height:90px;background:#d9f2c4;opacity:.3"></div>
<div class="cv-glow"></div>
<img class="ch" src="ch/smile-magnify.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">받은 돈을 생전에 돌려드렸다면</div><div class="t">상속세에<br>두 번 안 더해요</div><div class="series">상속세 절세 series 25편</div></div>
{FT(1, False)}</div>""",
f"""<div class="c dk bg-cream">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#a0522d">고객님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:840px"><div class="who">최○○ 고객님</div><div class="say">받은 돈 일부로 어머니<br>요양원 보증금을 냈어요.<br><span class="mk">또 더해야 하나요?</span></div></div>
<div class="bub r" style="right:60px;top:690px;width:680px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">상속재산에 있다면<br><span class="hl">한 번만</span> 더해요</div></div>
<img class="ch" src="ch/smile-thumb.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#a0522d">퀴즈 →</div>
{FT(2, False)}</div>""",
f"""<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:60px;font-weight:900;line-height:1.3;letter-spacing:-2px">돌려드린 돈도<br>사전증여로 또<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">합산한다?</span></div>
<div class="ox x" style="left:60px;top:640px"></div>
<img class="ch" src="ch/wow-none.svg" style="left:470px;top:620px;width:460px">
<div class="note" style="top:1020px">정답은 <b class="hl" style="font-weight:900">X</b>! 상속재산에 들어갔다면<br><b style="font-weight:900">이중으로 넣지 않아요</b></div>
{FT(3, True, '조세심판원 조심 2019전4581')}</div>""",
f"""<div class="c bg-navy">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">이렇게</div><div class="h1" style="margin-top:8px">판단해요</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#3d8bff">①</div><div class="tx">그대로 보유<br><span style="color:#1b5fa8">사전증여 합산</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">②</div><div class="tx">반환 + 상속재산 포함<br><span style="color:#1f8a57">다시 합산 안 함</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">그 부분 증여세<br><span style="color:#c0392b">상속세에서 공제 안 함</span></div></div>
</div>
{FT(4, True, '상증법 제13조①·제28조')}</div>""",
f"""<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">사전증여 2억 중 1억 반환 (가상)</div><div class="h1" style="font-size:62px;margin-top:6px">과세가액은?</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>이중 합산</small><b style="font-size:54px">3억</b></div><div class="op">→</div><div class="bx"><small>바르게</small><b style="font-size:54px">2억</b></div></div>
<div class="total" style="top:610px"><small>두 번 들어갈 뻔한 금액</small><b>1억 원</b><span>반환분 증여세액은 공제 대상에서 빠져요</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e">이체 내역으로<br><b style="color:#e0463c">반환을 입증</b></div>
{FT(5, True, '조심 2019전4581')}</div>""",
f"""<div class="c bg-sunset">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:34px">숫자로 기억하세요</div><div class="h1" style="margin-top:8px">사전증여 합산</div></div>
<div class="tiles" style="top:390px">
 <div class="tile t-blue"><div class="who">상속인 합산 기간</div><div class="amt" style="font-size:54px">10년</div></div>
 <div class="tile t-green"><div class="who">상속인 외</div><div class="amt" style="font-size:54px">5년</div></div>
 <div class="tile t-red"><div class="who">금전 반환</div><div class="amt" style="font-size:50px">반환 특례 없음</div></div>
 <div class="tile t-green"><div class="who">바로잡기</div><div class="amt" style="font-size:54px">경정청구</div></div>
</div>
<div class="abs" style="left:60px;right:60px;top:1060px;font-size:32px;font-weight:800;color:#fff">반환 자료는 꼭 남겨 두세요</div>
{FT(6, True, '상증법 제4조④·제13조①')}</div>""",
CTA('미리 받은 재산이 있으시다면,', '<span class="hl">반환 내역</span>까지 확인!', '2027.01.01').replace('2026 Ver.', '2027 Ver.'),
]
