import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]
CTA = runpy.run_path(os.path.join(_D, 'cta.py'))['CTA']

NUM = 451
SERIES = '29'
SLUG = 'wedding-gift-money-belongs-to-parents-gift-tax'
CAT = '증여세'
DATE = '2027-01-01'
TITLE = '결혼 축의금, 누구 돈일까요 — 하객 대부분이 부모님 손님이면 부모님 돈, 부모님이 맡아 두신 축의금을 집값에 보태 주시면 증여세, 본인 하객 몫은 방명록·계좌로 입증하세요'
DESC = '결혼축의금은 하객 대부분이 혼주의 손님이라는 점에서 혼주(부모)에게 귀속된다고 보는 것이 사회통념상 타당하고, 결혼 당사자와의 친분으로 직접 건네진 부분만 당사자 몫으로 봅니다(국심1998서1036, 심사증여2013-0095). 부모가 보관하던 축의금을 자녀의 주택 취득자금으로 주었다면 객관적 증빙이 없는 한 증여세가 과세됩니다. 통상 필요한 축하금·혼수용품은 비과세(상증법 제46조5호, 시행령 제35조④)이고, 혼인일 전후 2년 이내 직계존속 증여는 1억 원 추가 공제(제53조의2)가 있습니다. 2027-01-01 현행 법령 기준.'
OGDESC = '상속세 및 증여세법 제46조5호·제53조·제53조의2·제69조②, 시행령 제35조④, 국심1998서1036, 심사증여2013-0095'
TAGS = ['증여세', '결혼축의금', '혼주', '자금출처', '혼인증여공제', '부산세무사']
ALTS = ['결혼 축의금 증여세 (표지)', '축의금으로 집 사기 (상담 질문)', '축의금은 누구 돈 O·X 퀴즈', '축의금 정리 순서 (목록)', '비과세와 공제 (숫자 타일)', '축의금 증여세 예시 (계산 예시)', '결혼 축의금 (상담 안내)']

BODY = """<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
결혼식을 치르고 나면 부모님께서 "축의금은 너희 것이니 집 사는 데 보태라"며 목돈을 건네시는 경우가 많습니다. 그런데 세법에서는 결혼 축의금을 <b>누구의 손님이 낸 돈인지</b>에 따라 주인을 나눕니다. 부모님 손님이 낸 축의금을 자녀에게 주시면 <b>증여</b>가 될 수 있습니다. 조세심판원·국세청 결정례로 정리해 드립니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li>결혼 축의금은 하객 대부분이 <b>혼주(부모님)의 손님</b>이라는 점에서 <b>부모님께 귀속</b>된다고 봅니다. 신랑·신부와의 친분으로 <b>본인에게 직접 건네진 부분</b>만 본인 돈입니다(국심1998서1036, 심사증여2013-0095).</li><li>부모님이 맡아 두셨던 축의금을 자녀 집값·전세금으로 주시면, <b>본인 몫이라는 객관적 증빙</b>(방명록·계좌 흐름)이 없는 한 <b>증여세</b>가 과세됩니다.</li><li>다만 <b>혼인일 전후 2년 안</b>에 부모님께 받은 돈은 일반 공제 5천만 원과 별도로 <b>1억 원을 더 공제</b>받을 수 있으니, 기간 안에 <b>신고</b>하시는 것이 가장 깔끔합니다(상증법 제53조의2).</li></ol>
<div class="small" style="margin-top:8px">(상속세 및 증여세법 제46조5호·제53조·제53조의2, 시행령 제35조④ / 2027-01-01 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"작년 봄에 결혼했는데 축의금을 부모님이 관리하셨어요. 이번에 아파트 잔금을 치르면서 부모님이 축의금 1억 원을 주셨는데, 제 결혼 축의금이니 세금은 없는 거죠?"</div>

<h2>1. 법은 이렇게 정하고 있습니다</h2>
<div class="tbl"><table>
<tr><th>조문</th><th>내용</th></tr>
<tr><td>상증법 제46조5호, 시행령 제35조④3호·4호</td><td>사회통념상 인정되는 <b>기념품·축하금·부의금</b>, <b>혼수용품</b>으로서 통상 필요하다고 인정되는 금품은 비과세. 단, <b>해당 용도에 직접 지출한 것</b>에 한함</td></tr>
<tr><td>상증법 제53조2호</td><td>직계존속에게 받은 증여: 10년간 <b>5천만 원</b>(미성년자 2천만 원) 공제</td></tr>
<tr><td>상증법 제53조의2①</td><td>직계존속에게 <b>혼인일(혼인관계증명서상 신고일) 전후 2년 이내</b>에 받은 증여: 위 공제와 별개로 <b>1억 원</b> 추가 공제(출산 공제와 합쳐 1억 원 한도)</td></tr>
<tr><td>상증법 제69조②</td><td>기한 안에 신고하면 산출세액의 <b>3% 신고세액공제</b></td></tr>
</table></div>

<h2>2. 심판원·국세청은 이렇게 봅니다</h2>
<div class="tbl"><table>
<tr><th>결정</th><th>내용</th></tr>
<tr><td>국심1998서1036<br>(1998.11.13.)</td><td>결혼축하금은 일반적으로 축하객 대부분이 <b>혼주의 축하객</b>인 점에 비추어 <b>혼주에게 귀속</b>된다고 보는 것이 사회통념상 타당. 아버지가 보관하던 축의금으로 자녀 증여세를 냈다는 주장은 금융자료 등 증빙이 없어 받아들이지 않음(기각)</td></tr>
<tr><td>심사증여2013-0095<br>(2014.2.21.)</td><td>축의금 중 <b>결혼 당사자와의 친분으로 직접 건네진 부분을 제외한 나머지는 혼주인 부모에게 귀속</b>(서울고등법원 판결 인용). 방명록(372명)을 냈지만 본인 몫이 명확하지 않고, 아버지 계좌에서 이체된 아파트 잔금에 축의금이 포함되었다는 <b>객관적 증빙이 없어</b> 증여세 과세 정당(기각)</td></tr>
</table></div>

<h2>3. 가상 사례로 보면</h2>
<p>부모님이 관리하시던 축의금 1억 원을 성인 자녀가 아파트 잔금으로 받았고, 그 전 10년간 부모님께 받은 증여는 없다고 가정합니다.</p>
<div class="tbl"><table>
<tr><th>상황</th><th>계산</th><th>증여세</th></tr>
<tr><td>① 혼인신고일 전후 <b>2년 안</b>에 받고 기한 안에 신고</td><td>1억 − 5천만 − 혼인공제(남은 5천만) = 0</td><td><b>0원</b></td></tr>
<tr><td>② 혼인 2년이 <b>지난 뒤</b> 받고 신고(본인 몫 입증 못 함)</td><td>(1억 − 5천만) × 10% = 500만 − 신고공제 3%</td><td><b>485만 원</b></td></tr>
<tr><td>③ ②와 같되 <b>본인 하객 몫 3천만 원</b>을 방명록·계좌로 입증</td><td>(7천만 − 5천만) × 10% = 200만 − 신고공제 3%</td><td><b>194만 원</b></td></tr>
</table></div>
<p class="small">※ 가상 사례입니다. 신고하지 않으면 신고세액공제를 받지 못하고 무신고·납부지연 가산세가 붙습니다. 실제로 본인 몫이 얼마인지는 하객 명단, 축의금 입금 계좌 등 구체적 자료로 판단합니다.</p>

<h2>4. 이런 점을 꼭 확인하세요</h2>
<ul>
<li>결혼식 날 받은 축의금 중 <b>신랑·신부 본인 손님 몫</b>은 그날 바로 <b>본인 명의 계좌</b>에 따로 넣어 두시면 나중에 입증이 쉽습니다. 방명록(하객 명단)도 보관하세요.</li>
<li>부모님 손님 몫은 부모님 돈입니다. 예식 비용을 치르고 남은 돈을 자녀에게 주시면 <b>증여</b>입니다.</li>
<li>비과세되는 축하금·혼수용품도 <b>통상 필요한 범위</b>에서 그 용도에 직접 쓴 것만 해당합니다. 집값·전세금은 혼수용품으로 보기 어렵습니다.</li>
<li>혼인·출산 증여재산공제의 요건과 사후관리는 <a href="/column/02-marriage-birth-gift-deduction.html">칼럼 02</a>·<a href="/column/187-marriage-birth-gift-deduction-cases.html">칼럼 187</a>을, 비과세되는 생활비·교육비는 <a href="/column/35-tax-free-living-expenses-gift.html">칼럼 35</a>를 참고하세요.</li>
<li>집을 살 때는 <b>자금조달계획서</b>에 적은 출처와 실제 자금 흐름이 맞아야 합니다. 축의금을 출처로 적으셨다면 증빙을 함께 준비하세요.</li>
</ul>

<h2>5. 챙겨 두실 것</h2>
<ul class="check">
<li>☐ <b>방명록</b>(하객 명단·금액)과 본인 손님 구분</li>
<li>☐ 본인 몫 축의금을 넣은 <b>본인 명의 계좌</b> 입금 내역</li>
<li>☐ 혼인관계증명서(<b>혼인신고일</b> 확인 — 전후 2년 계산)</li>
<li>☐ 부모님께 받은 돈의 이체 내역과 증여세 신고서(받은 달 말일부터 3개월 안)</li>
</ul>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>방명록·축의금 정리표</td><td>본인 몫과 부모님 몫 구분</td></tr>
<tr><td>계좌 거래내역</td><td>축의금 입금·이체 흐름</td></tr>
<tr><td>혼인관계증명서·매매계약서</td><td>혼인공제 기간, 주택 취득 자금 계획</td></tr>
</table></div>
""" + _CTA

BASIS = '2027.01.01 현행 법령 기준'
def HD(): return '<div class="ver">2027 Ver.</div><div class="brand"><img src="mark.png">세무법인 인성</div>'
def FT(n, basis=True, law=''): return (f'<div class="basis">{law + " · " if law else ""}{BASIS}</div>' if basis else '') + f'<div class="pg">{n} / 7</div>'

CARDS = [
f"""<div class="c bg-pink">{HD()}
<div class="bokeh" style="left:90px;top:220px;width:120px;height:120px;background:#fff0f5;opacity:.35"></div>
<div class="bokeh" style="left:860px;top:260px;width:90px;height:90px;background:#ffe3b0;opacity:.35"></div>
<div class="cv-glow"></div>
<img class="ch" src="ch/wink-piggy.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">결혼 축의금, 누구 돈일까?</div><div class="t">부모님 손님 축의금은<br>부모님 돈이에요</div><div class="series">증여세 절세 series {SERIES}편</div></div>
{FT(1, False)}</div>""",
f"""<div class="c dk bg-lilac">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#5b3fb0">고객님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:840px"><div class="who">이○○ 고객님</div><div class="say">부모님이 맡아 두신<br>제 축의금 1억으로 집 샀어요.<br><span class="mk">세금 없죠?</span></div></div>
<div class="bub r" style="right:60px;top:690px;width:680px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">부모님 손님 몫이면<br><span class="hl">증여가 될 수 있어요</span></div></div>
<img class="ch" src="ch/wow-none.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#5b3fb0">퀴즈로 확인 →</div>
{FT(2, False)}</div>""",
f"""<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:58px;font-weight:900;line-height:1.3;letter-spacing:-2px">결혼식 축의금은<br>전부 신랑·신부의<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">돈이다?</span></div>
<div class="ox x" style="left:60px;top:640px"></div>
<img class="ch" src="ch/smile-magnify.svg" style="left:470px;top:620px;width:460px">
<div class="note" style="top:1020px">정답은 <b class="hl" style="font-weight:900">X</b>! 하객 대부분이 부모님 손님이면<br><b style="font-weight:900">혼주(부모님) 돈</b>으로 봐요</div>
{FT(3, True, '국심1998서1036, 심사증여2013-0095')}</div>""",
f"""<div class="c bg-navy">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">결혼식 날부터</div><div class="h1" style="margin-top:8px">이렇게 정리하세요</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#2fa36b">①</div><div class="tx">방명록으로<br><span style="color:#1f8a57">본인 손님·부모님 손님 구분</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">본인 몫은 바로<br><span style="color:#1b5fa8">본인 명의 계좌에 입금</span></div></div>
 <div class="row"><div class="ic" style="background:#f08c2e">③</div><div class="tx">부모님이 보태 주시면<br><span style="color:#c0392b">혼인 2년 안에 증여 신고</span></div></div>
</div>
{FT(4, True, '상증법 제53조의2')}</div>""",
f"""<div class="c bg-sunset">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:34px">부모님께 받을 때</div><div class="h1" style="margin-top:8px">숫자로 보면</div></div>
<div class="tiles" style="top:390px">
 <div class="tile t-green"><div class="who">기본 공제(10년)</div><div class="amt" style="font-size:54px">5천만</div></div>
 <div class="tile t-blue"><div class="who">혼인 공제(전후 2년)</div><div class="amt" style="font-size:54px">+1억</div></div>
 <div class="tile t-orange"><div class="who">신고세액공제</div><div class="amt" style="font-size:54px">3%</div></div>
 <div class="tile t-violet"><div class="who">축하금·혼수용품</div><div class="amt" style="font-size:54px">비과세</div></div>
</div>
<div class="abs" style="left:60px;right:60px;top:1060px;font-size:32px;font-weight:800;color:#fff">축하금·혼수용품은 통상 필요한 범위에서 직접 쓴 것만</div>
{FT(5, True, '상증법 제46조5호·제53조·제69조②, 시행령 제35조④')}</div>""",
f"""<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">부모님 관리 축의금 1억 (가상)</div><div class="h1" style="font-size:62px;margin-top:6px">혼인 2년 지나면?</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>1억 − 공제 5천만</small><b style="font-size:54px">5천만</b></div><div class="op">×</div><div class="bx"><small>세율</small><b style="font-size:54px">10%</b></div></div>
<div class="total" style="top:610px"><small>신고세액공제 3% 반영</small><b>증여세 485만 원</b><span>혼인 전후 2년 안에 받아 신고하면 0원</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e">본인 몫 3천만 입증 시<br><b style="color:#e0463c">194만 원으로 줄어요</b></div>
{FT(6, True, '상증법 제53조·제53조의2·제69조②')}</div>""",
CTA('결혼 축의금으로 집을 사신다면,', '<span class="hl">증여 신고 시기</span>부터 챙기세요!', '2027.01.01').replace('2026 Ver.', '2027 Ver.'),
]
