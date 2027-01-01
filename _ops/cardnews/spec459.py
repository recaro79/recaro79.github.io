import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]
CTA = runpy.run_path(os.path.join(_D, 'cta.py'))['CTA']

NUM = 459
SERIES = '31'
SLUG = 'parents-lease-deposit-to-child-house-gift-presumption'
CAT = '증여세'
DATE = '2027-01-01'
TITLE = '자녀 집에 부모님이 전세로 들어가며 보증금을 주신다면 — 실제 거주·시세에 맞는 보증금·계약서·임대소득 신고가 갖춰져야 보증금으로 인정, 형식적인 계약서는 증여로 봅니다'
DESC = '자녀가 집을 사면서 부모에게 받은 돈을 전세보증금이라고 주장하더라도, 실제 거주 시점과 계약 시점이 맞지 않고 재계약·송금 방식이 통상적이지 않으며 주택임대소득 신고도 없다면 증여세를 회피하려고 친족 간에 임의로 작성한 계약서로 보아 증여세가 과세됩니다(조세심판원 조심 2021서3167). 재산 취득자금이나 채무 상환자금을 자력으로 마련했다고 보기 어려우면 증여로 추정합니다(상증법 제45조①②, 시행령 제34조). 2027-01-01 현행 법령 기준.'
OGDESC = '상속세 및 증여세법 제45조①②③·제37조·제53조, 시행령 제34조, 조심 2021서3167, 서면-2020-상속증여-0324'
TAGS = ['증여세', '전세보증금', '가족간임대차', '자금출처', '증여추정', '부산세무사']
ALTS = ['가족 간 전세보증금 (표지)', '부모님 전세 입주 (상담 질문)', '보증금 인정 요건 (목록)', '계약서만 있으면 된다 O·X 퀴즈', '증여추정 기준 (숫자 타일)', '보증금 부인 시 증여세 (계산 예시)', '가족 간 임대차 (상담 안내)']

BODY = """<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
자녀가 집을 살 때 부모님이 그 집에 <b>전세로 들어가시면서 보증금</b>을 내 주시는 방법을 문의하시는 분이 많습니다. 보증금은 나중에 돌려줘야 하는 돈이니 증여가 아니라고 생각하기 쉽지만, 가족 사이의 임대차는 세무서가 <b>실제로 임대차가 맞는지</b>를 꼼꼼히 봅니다. 형식만 갖춘 계약서는 증여로 과세된 심판례가 있어 정리해 드립니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li>자녀 집을 살 때 부모님께 받은 돈이 <b>진짜 전세보증금</b>이라면 증여가 아니라 자녀의 채무입니다. 그러나 <b>실제 거주, 시세에 맞는 금액, 통상적인 계약·송금, 임대소득 신고</b>가 맞아야 인정됩니다.</li><li>거주 시점이 계약과 다르고 재계약·송금이 관행과 다르며 임대소득 신고도 없던 사안에서 심판원은 <b>증여세를 피하려고 친족 간에 임의로 작성한 계약서</b>로 보아 과세를 유지했습니다(조심 2021서3167).</li><li>나중에 보증금을 돌려줄 때 자녀가 <b>자력으로 갚았다고 보기 어려우면</b> 그 상환자금도 증여로 추정될 수 있습니다(상증법 제45조②, 서면-2020-상속증여-0324).</li></ol>
<div class="small" style="margin-top:8px">(상속세 및 증여세법 제45조, 시행령 제34조 / 2027-01-01 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"딸이 5억 원짜리 아파트를 사는데, 저희 부부가 그 집에 전세로 들어가면서 보증금 3억 원을 주려고 합니다. 계약서만 잘 쓰면 증여세는 없는 거죠?"</div>

<h2>1. 법은 이렇게 정하고 있습니다</h2>
<div class="tbl"><table>
<tr><th>조문</th><th>내용</th></tr>
<tr><td>상증법 제45조①</td><td>직업·연령·소득·재산 상태로 볼 때 재산을 <b>자력으로 취득했다고 보기 어려우면</b> 취득자금을 증여받은 것으로 <b>추정</b></td></tr>
<tr><td>상증법 제45조②</td><td>채무를 <b>자력으로 상환했다고 보기 어려우면</b> 상환자금을 증여받은 것으로 추정</td></tr>
<tr><td>시행령 제34조①</td><td>신고·과세된 소득, 신고·과세된 상속·수증재산, 재산 처분대가·<b>부채를 부담하고 받은 금전</b> 등으로 입증한 금액이 부족한 경우에 적용. 다만 <b>입증 못 한 금액이 취득가액의 20%와 2억 원 중 적은 금액에 못 미치면</b> 제외</td></tr>
<tr><td>상증법 제45조③</td><td>자금 출처를 <b>충분히 소명</b>하면 증여추정을 하지 않음</td></tr>
</table></div>

<h2>2. 심판원·국세청은 이렇게 봅니다</h2>
<div class="tbl"><table>
<tr><th>결정·해석</th><th>내용</th></tr>
<tr><td>조심 2021서3167<br>(2022.1.6.)</td><td>부모에게 받은 돈을 부모에게 세 준 집의 전세보증금이라고 주장했으나, ① 임대 시작일보다 <b>부모의 전입이 4년 이상 늦고</b> ② 만기가 한참 지난 뒤 보증금을 올리는 등 <b>재계약이 통상적이지 않으며</b> ③ 보증금을 <b>몇 달에 걸쳐 나눠 송금</b>했고 ④ 증액·송금 시점이 <b>자녀의 부동산 취득 시점과 일치</b>하며 ⑤ <b>주택임대소득 신고도 없었던</b> 점 등으로 보아 <b>증여세 회피용으로 친족 간에 임의로 작성한 문서</b>로 판단(기각)</td></tr>
<tr><td>서면-2020-상속증여-0324<br>(2020.12.14.)</td><td>부모와 자녀 간 임대차 질의에 대해, 채무자가 채무를 <b>자력으로 상환했다고 보기 어려우면</b> 상환한 때에 그 상환자금을 증여받은 것으로 추정하며, 해당 여부는 사실판단할 사항이라고 회신</td></tr>
</table></div>

<h2>3. 가상 사례로 보면</h2>
<div class="tbl"><table>
<tr><th>상황</th><th>세무 처리</th></tr>
<tr><td>부모님이 <b>실제로 이사</b>해 사시고, 주변 시세에 맞는 보증금 3억 원을 계약일에 맞춰 <b>한 번에 송금</b>, 확정일자·전입신고를 갖춤</td><td>자녀의 <b>보증금 채무</b>로 보아 취득자금 출처로 인정될 수 있음</td></tr>
<tr><td>부모님은 따로 사시면서 <b>계약서만</b> 쓰고 3억 원을 보냄</td><td>보증금 부인 → <b>3억 원 증여</b></td></tr>
</table></div>
<p>두 번째 경우, 성인 자녀가 그 전 10년간 부모님께 받은 증여가 없다면 증여세는 (3억 − 공제 5천만) = 2억5천만 원에 대해 <b>1천만 원 + 1억5천만 원 × 20% = 4,000만 원</b>입니다. 기한 안에 신고하지 않았다면 신고세액공제(3%)도 없고 <b>무신고·납부지연 가산세</b>까지 붙습니다.</p>
<p class="small">※ 가상 사례입니다. 혼인일 전후 2년 안이라면 혼인 증여재산공제(1억 원)를 받을 수 있는 등 실제 세액은 사정에 따라 달라집니다.</p>

<h2>4. 이런 점을 꼭 확인하세요</h2>
<ul>
<li>부모님이 <b>실제로 전입하고 거주</b>하셔야 합니다. 관리비·공과금 납부 내역이 거주 증빙이 됩니다.</li>
<li>보증금은 <b>주변 시세</b>에 맞아야 하고, 계약서 날짜에 맞춰 송금하시는 것이 좋습니다. 시세보다 훨씬 많은 보증금은 그 차액이 문제될 수 있습니다.</li>
<li>자녀가 주택 수·보증금 규모에 따라 <b>주택임대소득 신고 대상</b>이 될 수 있습니다(<a href="/column/23-housing-rental-income-tax.html">칼럼 23</a>).</li>
<li>보증금을 나중에 돌려드릴 때 <b>자녀 본인 소득</b>으로 갚았다는 기록을 남기세요. 그렇지 않으면 상환자금이 증여로 추정될 수 있습니다.</li>
<li>반대로 부모님이 <b>보증금 없이</b> 자녀 집에 사시거나 자녀가 부모님 건물을 무상으로 쓰는 경우는 <a href="/column/54-real-estate-free-use-gift.html">칼럼 54</a>, 부모님께 돈을 빌리는 경우는 <a href="/column/30-source-of-funds-family-loan.html">칼럼 30</a>을 참고하세요.</li>
</ul>

<h2>5. 챙겨 두실 것</h2>
<ul class="check">
<li>☐ 임대차계약서(확정일자), 부모님 <b>전입신고</b> 내역</li>
<li>☐ 보증금 <b>송금 내역</b>(계약일·잔금일과 일치 여부)</li>
<li>☐ 주변 전세 <b>시세 자료</b>(실거래가 등)</li>
<li>☐ 관리비·공과금 납부 내역(실제 거주 확인)</li>
</ul>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>매매계약서·자금조달계획서</td><td>취득자금 구성과 보증금 비중</td></tr>
<tr><td>임대차계약서·송금 내역</td><td>계약 관행·시세 부합 여부</td></tr>
<tr><td>자녀 소득 자료</td><td>보증금 반환 능력, 자금출처 인정 범위</td></tr>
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
<div class="cv-txt"><div class="kick">자녀 집에 부모님이 전세로?</div><div class="t">계약서만으로는<br>보증금 인정 안 돼요</div><div class="series">증여세 절세 series {SERIES}편</div></div>
{FT(1, False)}</div>""",
f"""<div class="c dk bg-sky">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#1b5fa8">고객님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:840px"><div class="who">윤○○ 고객님</div><div class="say">딸 집에 전세로 들어가며<br>보증금 3억을 주려고요.<br><span class="mk">증여세 없죠?</span></div></div>
<div class="bub r" style="right:60px;top:690px;width:680px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">실제로 사셔야<br><span class="hl">보증금으로 인정돼요</span></div></div>
<img class="ch" src="ch/wow-none.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#1b5fa8">요건 보기 →</div>
{FT(2, False)}</div>""",
f"""<div class="c bg-navy">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">가족 간 전세</div><div class="h1" style="margin-top:8px">이것이 갖춰져야 해요</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#2fa36b">①</div><div class="tx">부모님 실제 전입·거주<br><span style="color:#1f8a57">관리비 내역도 증빙</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">시세에 맞는 보증금<br><span style="color:#1b5fa8">계약일에 맞춘 송금</span></div></div>
 <div class="row"><div class="ic" style="background:#f08c2e">③</div><div class="tx">자녀 임대소득 신고<br><span style="color:#c0392b">대상이면 빠짐없이</span></div></div>
</div>
{FT(3, True, '조세심판원 조심 2021서3167')}</div>""",
f"""<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:58px;font-weight:900;line-height:1.3;letter-spacing:-2px">가족끼리 쓴<br>전세계약서만 있으면<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">증여가 아니다?</span></div>
<div class="ox x" style="left:60px;top:640px"></div>
<img class="ch" src="ch/wink-none.svg" style="left:470px;top:620px;width:460px">
<div class="note" style="top:1020px">정답은 <b class="hl" style="font-weight:900">X</b>! 실제와 다르면<br><b style="font-weight:900">임의로 작성한 문서</b>로 봐요</div>
{FT(4, True, '조세심판원 조심 2021서3167')}</div>""",
f"""<div class="c bg-sunset">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:34px">재산 취득자금 증여추정</div><div class="h1" style="margin-top:8px">숫자로 보면</div></div>
<div class="tiles" style="top:390px">
 <div class="tile t-orange"><div class="who">입증 못 한 금액</div><div class="amt" style="font-size:50px">20%</div></div>
 <div class="tile t-blue"><div class="who">또는</div><div class="amt" style="font-size:50px">2억</div></div>
 <div class="tile t-green"><div class="who">둘 중 적은 금액 미만</div><div class="amt" style="font-size:50px">추정 제외</div></div>
 <div class="tile t-red"><div class="who">보증금 상환 때</div><div class="amt" style="font-size:50px">다시 확인</div></div>
</div>
<div class="abs" style="left:60px;right:60px;top:1060px;font-size:32px;font-weight:800;color:#fff">출처를 충분히 소명하면 증여추정 안 해요</div>
{FT(5, True, '상증법 제45조, 시행령 제34조①')}</div>""",
f"""<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">보증금 3억 원이 부인되면 (가상)</div><div class="h1" style="font-size:62px;margin-top:6px">증여세는?</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>3억 − 공제 5천만</small><b style="font-size:50px">2억5천만</b></div><div class="op">→</div><div class="bx"><small>세율 10~20%</small><b style="font-size:50px">4,000만</b></div></div>
<div class="total" style="top:610px"><small>신고 안 했다면 가산세까지</small><b>증여세 4,000만 원</b><span>1천만 + 1억5천만 × 20%</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e">반환할 때도<br><b style="color:#e0463c">자녀 소득으로 갚아야</b></div>
{FT(6, True, '상증법 제26조·제53조·제56조')}</div>""",
CTA('가족 간 전세계약을 하신다면,', '<span class="hl">계약 전</span>에 먼저 점검하세요!', '2027.01.01').replace('2026 Ver.', '2027 Ver.'),
]
