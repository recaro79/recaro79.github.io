import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]
CTA = runpy.run_path(os.path.join(_D, 'cta.py'))['CTA']

NUM = 457
SERIES = '29'
SLUG = 'parent-died-before-capital-gains-return-heirs-filing-deduction'
CAT = '상속세'
DATE = '2027-01-01'
TITLE = '부모님이 부동산을 파신 뒤 양도소득세 신고 전에 돌아가셨다면 — 상속인이 사망한 달 말일부터 6개월 안에 신고하시고, 그 양도소득세는 상속세에서 공과금으로 빼 드립니다'
DESC = '피상속인이 토지 등을 양도하고 예정신고기한 이전에 사망한 경우 상속인은 상속개시일이 속하는 달의 말일부터 6개월이 되는 날까지 사망일이 속하는 과세기간의 양도소득세 예정신고를 할 수 있습니다(국세청 법규재산2012-337, 기획재정부 재산세제과-700, 소득세법 제5조②·제74조·제118조). 상속개시일 현재 피상속인에게 납부의무가 성립하여 상속인에게 승계된 조세는 상속재산가액에서 공과금으로 공제되며(상증법 제14조, 시행령 제9조①), 상속인은 상속받은 재산의 한도에서 납부의무를 승계합니다(국세기본법 제24조①). 2027-01-01 현행 법령 기준.'
OGDESC = '소득세법 제5조②·제74조·제105조①·제118조, 상증법 제14조·시행령 제9조①, 국세기본법 제21조·제24조, 국세청 법규재산2012-337·재삼46070-827'
TAGS = ['상속세', '양도소득세', '사망', '공과금공제', '상속인신고', '부산세무사']
ALTS = ['사망 전 양도 양도세 신고 (표지)', '아버지가 상가를 팔고 돌아가심 (상담 질문)', '상속인이 할 일 (목록)', '양도세 공과금 공제 O·X 퀴즈', '신고 기한 (숫자 타일)', '공과금 공제 효과 (계산 예시)', '사망 전 양도 (상담 안내)']

BODY = """<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
부모님께서 집이나 땅을 파시고 얼마 지나지 않아 갑자기 돌아가시는 경우가 있습니다. 경황이 없는 중에 "아버지가 판 상가 양도세는 누가, 언제 신고하느냐", "이미 받은 매매대금에도 상속세가 붙느냐"는 질문을 받곤 합니다. 상속인이 챙기셔야 할 <b>신고 기한</b>과 <b>상속세에서 빼 주는 부분</b>을 정리해 드립니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li>부모님이 부동산을 파시고 <b>양도세 예정신고 전에 돌아가셨다면</b>, 상속인이 <b>사망한 달의 말일부터 6개월 안</b>에 신고하시면 됩니다(국세청 법규재산2012-337, 소득세법 제74조·제118조).</li><li>그 양도소득세는 돌아가신 날 현재 부모님이 낼 세금이므로 상속세를 계산할 때 <b>공과금으로 빼 드립니다</b>(상증법 시행령 제9조①, 재삼46070-827).</li><li>받아 두신 <b>매매대금은 예금 등으로 상속재산</b>에 들어가고, 상속인은 <b>상속받은 재산 한도</b>에서 그 양도세를 나눠 냅니다(국세기본법 제24조).</li></ol>
<div class="small" style="margin-top:8px">(소득세법 제5조②·제74조·제105조·제118조, 상증법 제14조·시행령 제9조, 국세기본법 제21조·제24조 / 2027-01-01 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"아버지께서 작년 9월에 상가 잔금을 받으시고, 한 달 뒤 10월에 갑자기 돌아가셨습니다. 양도세 신고는 11월 말까지였다는데 아직 못 했어요. 벌써 기한이 지난 건가요?"</div>

<h2>1. 법은 이렇게 정하고 있습니다</h2>
<div class="tbl"><table>
<tr><th>조문</th><th>내용</th></tr>
<tr><td>소득세법 제105조①1호</td><td>부동산 양도 시 예정신고 기한: <b>양도일이 속하는 달의 말일부터 2개월</b></td></tr>
<tr><td>소득세법 제5조②</td><td>거주자가 사망하면 그해 과세기간은 <b>1월 1일부터 사망한 날까지</b></td></tr>
<tr><td>소득세법 제74조①, 제118조</td><td>거주자가 사망하면 상속인은 <b>상속개시일이 속하는 달의 말일부터 6개월</b>이 되는 날까지 사망일이 속하는 과세기간의 과세표준을 신고(양도소득세에 준용)</td></tr>
<tr><td>상증법 제14조①, 시행령 제9조①</td><td>상속개시일 현재 <b>피상속인이 납부할 의무가 있는 것으로서 상속인에게 승계된 조세</b> 등 공과금은 상속재산가액에서 공제</td></tr>
<tr><td>국세기본법 제24조①③</td><td>상속인은 피상속인이 낼 국세를 <b>상속으로 받은 재산의 한도</b>에서 상속분에 따라 나누어 연대하여 납부</td></tr>
</table></div>

<h2>2. 국세청·기획재정부는 이렇게 봅니다</h2>
<div class="tbl"><table>
<tr><th>해석</th><th>내용</th></tr>
<tr><td>법규재산2012-337<br>(2013.10.31.)<br>재산세제과-700<br>(2013.10.10.)</td><td>피상속인이 토지 등을 양도하고 <b>예정신고기한 이전에 사망</b>한 경우, 상속인은 <b>상속개시일이 속하는 달의 말일부터 6개월</b>이 되는 날까지 사망일이 속하는 과세기간에 대한 양도소득세 예정신고를 할 수 있음</td></tr>
<tr><td>재삼46070-827<br>(1993.4.2.)</td><td>상속개시일 현재 피상속인에게 <b>납부의무가 성립된 것으로서 상속인에게 승계된 공과금</b>은 상속재산가액에서 공제</td></tr>
<tr><td>재삼01254-2109<br>(1991.7.22.)</td><td>상속개시일 현재 피상속인이 납부해야 할 <b>소득세 등</b>은 상속재산가액에서 공과금으로 공제</td></tr>
</table></div>

<h2>3. 가상 사례로 보면</h2>
<div class="tbl"><table>
<tr><th>일정</th><th>내용</th></tr>
<tr><td>2026.9.10.</td><td>아버지 상가 잔금 수령(양도일). 원래 예정신고 기한 <b>2026.11.30.(월)</b></td></tr>
<tr><td>2026.10.20.</td><td>아버지 사망(상속개시일) — 예정신고 기한 전</td></tr>
<tr><td><b>2027.4.30.(금)</b></td><td>상속인의 <b>양도세 신고 기한</b>(10.31.부터 6개월) = <b>상속세 신고 기한</b>과 같은 날</td></tr>
</table></div>
<p>아버지의 양도소득세가 3,000만 원(지방소득세 별도)이라면 이 금액을 상속세 과세가액에서 <b>공과금으로 공제</b>합니다. 상속세 과세표준이 30% 세율 구간이라면 상속세가 <b>약 900만 원</b>(신고세액공제 전) 줄어드는 효과가 있습니다. 반면 받아 두신 매매대금은 예금 등으로 상속재산에 그대로 포함됩니다.</p>
<p class="small">※ 가상 사례입니다. 신고 기한이 토·일·공휴일이면 다음 날까지입니다(국세기본법 제5조). 지방소득세(양도소득분)도 따로 신고해야 하며, 실제 공제 금액과 세율 구간은 상속재산 규모에 따라 달라집니다.</p>

<h2>4. 이런 점을 꼭 확인하세요</h2>
<ul>
<li>양도세 신고를 할 때 필요한 <b>취득 계약서·필요경비 영수증</b>은 부모님 서류 속에 있습니다. 유품을 정리하시기 전에 먼저 챙겨 두세요.</li>
<li>매매대금을 돌아가시기 전에 인출·송금하셨다면 <b>사용처 입증</b>이 필요할 수 있습니다(<a href="/column/189-pre-death-withdrawal-presumed-inheritance.html">칼럼 189</a>).</li>
<li>잔금을 받기 전에 돌아가신 경우는 계산이 달라집니다(<a href="/column/324-death-during-real-estate-contract-inheritance.html">칼럼 324</a>).</li>
<li>부모님의 그해 사업소득·임대소득 등 <b>종합소득세 신고</b>도 같은 6개월 기한입니다(<a href="/column/98-deceased-income-tax-return.html">칼럼 98</a>).</li>
<li>상속을 포기하거나 한정승인하셨다면 양도세 부담 범위가 달라지니 먼저 상담받으세요(<a href="/column/92-inheritance-renunciation-limited-acceptance-tax.html">칼럼 92</a>).</li>
</ul>

<h2>5. 챙겨 두실 것</h2>
<ul class="check">
<li>☐ 부모님이 판 부동산의 <b>매매계약서·잔금 영수증</b>(양도일 확인)</li>
<li>☐ 그 부동산의 <b>취득 계약서·필요경비 영수증</b></li>
<li>☐ 가족관계증명서·기본증명서(상속인·사망일 확인)</li>
<li>☐ 매매대금이 들어간 <b>부모님 계좌 내역</b></li>
</ul>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>매매·취득 계약서</td><td>양도차익과 양도소득세</td></tr>
<tr><td>부모님 금융거래 내역</td><td>매매대금 잔액, 인출 사용처</td></tr>
<tr><td>상속재산 목록</td><td>상속세 규모와 공과금 공제 효과</td></tr>
</table></div>
""" + _CTA

BASIS = '2027.01.01 현행 법령 기준'
def HD(): return '<div class="ver">2027 Ver.</div><div class="brand"><img src="mark.png">세무법인 인성</div>'
def FT(n, basis=True, law=''): return (f'<div class="basis">{law + " · " if law else ""}{BASIS}</div>' if basis else '') + f'<div class="pg">{n} / 7</div>'

CARDS = [
f"""<div class="c bg-night">{HD()}
<div class="bokeh" style="left:90px;top:220px;width:120px;height:120px;background:#ffe3b0;opacity:.25"></div>
<div class="bokeh" style="left:860px;top:260px;width:90px;height:90px;background:#cfe8ff;opacity:.3"></div>
<div class="cv-glow"></div>
<img class="ch" src="ch/smile-doc.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">부모님이 판 집, 양도세는?</div><div class="t">상속인이 6개월 안에<br>신고하시면 돼요</div><div class="series">상속세 절세 series {SERIES}편</div></div>
{FT(1, False)}</div>""",
f"""<div class="c dk bg-cream">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#a0522d">고객님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:840px"><div class="who">한○○ 고객님</div><div class="say">아버지가 상가를 파시고<br>신고 전에 돌아가셨어요.<br><span class="mk">기한이 지났나요?</span></div></div>
<div class="bub r" style="right:60px;top:690px;width:680px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">사망한 달 말일부터<br><span class="hl">6개월 안에 신고</span>하세요</div></div>
<img class="ch" src="ch/smile-thumb.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#a0522d">할 일 보기 →</div>
{FT(2, False)}</div>""",
f"""<div class="c bg-forest">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">상속인이 챙길 일</div><div class="h1" style="margin-top:8px">세 가지</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#2fa36b">①</div><div class="tx">부모님 양도세 신고<br><span style="color:#1f8a57">사망한 달 말일 + 6개월</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">그 양도세는 상속세에서<br><span style="color:#1b5fa8">공과금으로 공제</span></div></div>
 <div class="row"><div class="ic" style="background:#f08c2e">③</div><div class="tx">받아 둔 매매대금은<br><span style="color:#c0392b">상속재산에 포함</span></div></div>
</div>
{FT(3, True, '소득세법 제74조·제118조, 상증법 시행령 제9조①')}</div>""",
f"""<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:58px;font-weight:900;line-height:1.3;letter-spacing:-2px">상속인이 대신 낸<br>부모님 양도세,<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">상속세에서 빼 준다?</span></div>
<div class="ox o" style="left:60px;top:640px"></div>
<img class="ch" src="ch/wink-none.svg" style="left:470px;top:620px;width:460px">
<div class="note" style="top:1020px">정답은 <b class="hl" style="font-weight:900">O</b>! 돌아가신 날 현재<br>부모님이 낼 세금은 <b style="font-weight:900">공과금 공제</b></div>
{FT(4, True, '국세청 재삼46070-827')}</div>""",
f"""<div class="c bg-pink">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="font-size:34px;color:#fff3b0">9.10. 잔금, 10.20. 사망 (가상)</div><div class="h1" style="margin-top:8px">신고 기한은?</div></div>
<div class="tiles" style="top:390px">
 <div class="tile t-red"><div class="who">원래 예정신고</div><div class="amt" style="font-size:50px">11.30.</div></div>
 <div class="tile t-green"><div class="who">상속인 신고 기한</div><div class="amt" style="font-size:50px">4.30.</div></div>
 <div class="tile t-blue"><div class="who">상속세 신고 기한</div><div class="amt" style="font-size:50px">4.30.</div></div>
 <div class="tile t-orange"><div class="who">기준</div><div class="amt" style="font-size:44px">10.31.+6개월</div></div>
</div>
<div class="abs" style="left:60px;right:60px;top:1060px;font-size:32px;font-weight:800;color:#fff">2026.10.31.부터 6개월 → 2027.4.30.(금)</div>
{FT(5, True, '국세청 법규재산2012-337')}</div>""",
f"""<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">부모님 양도세 3천만 원 (가상)</div><div class="h1" style="font-size:62px;margin-top:6px">상속세는 얼마 줄까?</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>공과금 공제</small><b style="font-size:54px">3천만</b></div><div class="op">×</div><div class="bx"><small>상속세율 구간</small><b style="font-size:54px">30%</b></div></div>
<div class="total" style="top:610px"><small>줄어드는 상속세(신고세액공제 전)</small><b>약 900만 원</b><span>매매대금은 상속재산에 포함돼요</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e">유품 정리 전에<br><b style="color:#e0463c">취득 서류부터 챙기세요</b></div>
{FT(6, True, '상증법 제14조, 시행령 제9조①')}</div>""",
CTA('부모님이 남기신 세금 신고,', '<span class="hl">기한</span>부터 함께 챙겨요!', '2027.01.01').replace('2026 Ver.', '2027 Ver.'),
]
