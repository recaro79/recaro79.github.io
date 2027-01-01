import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]
CTA = runpy.run_path(os.path.join(_D, 'cta.py'))['CTA']

NUM = 498
SERIES = '39'
SLUG = 'installment-payment-family-property-as-tax-collateral-no-gift'
CAT = '증여세'
DATE = '2027-01-01'
TITLE = '상속세를 나눠 내려고 가족 집을 담보로 맡기면 증여세가 나올까요? — 연부연납 납세담보 제공은 증여세 과세대상이 아닙니다'
DESC = '상속세·증여세 납부세액이 2천만 원을 넘으면 담보를 제공하고 연부연납(상속세 최장 10년, 증여세 5년 등)을 신청할 수 있습니다(상증법 제71조). 기획재정부는 연부연납 때 특수관계인이 소유한 재산을 납세담보로 제공하는 것은 증여세 과세대상이 아니라고 해석했습니다(재산세제과-158, 2018.2.27., 국세청 서면-2016-법령해석재산-4248). 납세담보는 금전·유가증권·납세보증보험증권·납세보증서·토지·보험에 든 건물 등이고, 세액의 120%(금전·보증보험·은행 보증서는 110%) 이상이어야 합니다(국세징수법 제18조). 2027-01-01 현행 법령 기준.'
OGDESC = '상속세 및 증여세법 제37조②·제71조, 국세징수법 제18조, 기획재정부 재산세제과-158, 국세청 서면-2016-법령해석재산-4248'
TAGS = ['상속세', '증여세', '연부연납', '납세담보', '가족', '부산세무사']
ALTS = ['연부연납 가족 담보 (표지)', '어머니 집 담보 문의 (상담 질문)', '가족 담보는 증여 O·X 퀴즈', '연부연납 순서 (목록)', '핵심 숫자 (숫자 타일)', '담보 가액 예시 (계산 예시)', '상속세 상담 (상담 안내)']

BODY = """<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
상속세가 많이 나오면 한 번에 내기 어려워 <b>연부연납</b>(나눠 내기)을 신청하게 됩니다. 이때 <b>담보</b>가 필요한데, 납세보증보험은 수수료가 들어 <b>어머니 집이나 형제 명의 부동산</b>을 담보로 맡기려는 분이 많습니다. "가족 재산을 공짜로 담보로 쓰면 증여 아니냐"는 걱정, 기획재정부는 <b>증여세 과세대상이 아니다</b>라고 답했습니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li>상속세·증여세가 <b>2천만 원을 넘으면</b> 담보를 제공하고 연부연납을 신청할 수 있습니다(상속세 일반 10년, 증여세 일반 5년).</li><li>연부연납 때 <b>가족(특수관계인) 소유 재산을 납세담보로 제공</b>하는 것은 <b>증여세 과세대상이 아닙니다</b>(재산세제과-158).</li><li>담보는 세액의 <b>120% 이상</b>(금전·납세보증보험·은행 보증서는 110%)이어야 하고, 토지·보험에 든 건물도 담보가 될 수 있습니다.</li></ol>
<div class="small" style="margin-top:8px">(상속세 및 증여세법 제71조, 국세징수법 제18조 / 2027-01-01 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"상속세가 5억 원 나왔는데 나눠 내려니 보증보험 수수료가 부담입니다. 어머니 명의 아파트를 담보로 잡히면 제가 증여받은 게 되나요?"</div>

<h2>1. 법은 이렇게 정하고 있습니다</h2>
<div class="tbl"><table>
<tr><th>조문</th><th>내용</th></tr>
<tr><td>상증법 제71조①</td><td>상속세·증여세 납부세액이 <b>2천만 원을 초과</b>하면 신청을 받아 연부연납 허가. <b>담보 제공 필요</b>. 금전·유가증권·납세보증보험증권·납세보증서(국세징수법 제18조①1~4호)로 담보를 내면 <b>신청일에 허가받은 것으로 봄</b></td></tr>
<tr><td>상증법 제71조②</td><td>기간: 상속세 일반 <b>10년</b>(가업상속 등 20년 또는 10년 거치 후 10년), 증여세 일반 <b>5년</b>(가업승계 과세특례 15년). 각 회분 분할납부 세액은 1천만 원 초과</td></tr>
<tr><td>국세징수법 제18조</td><td>납세담보: 금전, 국채 등 유가증권, 납세보증보험증권, 은행 등의 납세보증서, <b>토지</b>, <b>보험에 든 등기된 건물</b> 등. 가액은 세액의 <b>120% 이상</b>(금전·납세보증보험증권·은행 납세보증서는 110%)</td></tr>
<tr><td>상증법 제37조②</td><td>(참고) 타인 부동산을 무상으로 <b>담보로 이용해 돈을 빌려</b> 이익을 얻으면 증여 — 연부연납 납세담보는 이와 다르게 봄</td></tr>
</table></div>

<h2>2. 기획재정부·국세청은 이렇게 봅니다</h2>
<div class="tbl"><table>
<tr><th>해석</th><th>내용</th></tr>
<tr><td>기획재정부 재산세제과-158<br>(2018.2.27.)</td><td>내국인이 상증법 제71조에 따른 연부연납 시 <b>특수관계인이 소유하는 재산을 납세담보로 제공</b>하는 것은 <b>증여세 과세대상에 해당하지 아니함</b></td></tr>
<tr><td>서면-2016-법령해석재산-4248<br>(2018.3.7.)</td><td>상속세 약 100억 원을 연부연납하면서 보증보험 수수료(약 3억 7천만 원 예상)를 아끼려고 특수관계인 소유 부동산·주식을 무상으로 제공받아 납세담보로 제공하려는 사안 → 위 기획재정부 해석 참조</td></tr>
</table></div>

<h2>3. 담보는 얼마나 필요할까요 (예시)</h2>
<div class="tbl"><table>
<tr><th>담보 종류</th><th>상속세 5억 원 기준 필요 가액</th></tr>
<tr><td>토지·보험에 든 건물(가족 명의 포함)</td><td><b>6억 원 이상</b>(120%)</td></tr>
<tr><td>금전·납세보증보험증권·은행 납세보증서</td><td><b>5억 5천만 원 이상</b>(110%)</td></tr>
</table></div>
<p class="small">※ 담보 가액의 평가 방법은 국세징수법령에 따릅니다. 부동산 담보는 허가 절차를 거칩니다. 연부연납 기간에는 가산금(이자 성격)이 붙습니다.</p>

<h2>4. 이런 점을 꼭 확인하세요</h2>
<ul>
<li>가족이 담보 제공에 <b>동의</b>하고 근저당 설정 서류를 함께 준비해야 합니다. 분납을 못 내면 담보 재산으로 징수될 수 있으니 가족과 충분히 상의하세요.</li>
<li>이 해석은 <b>연부연납 납세담보</b>에 관한 것입니다. 가족 부동산을 담보로 <b>은행 대출</b>을 받는 것은 증여 문제가 따로 생길 수 있습니다(<a href="/column/54-real-estate-free-use-gift.html">칼럼 54</a>).</li>
<li>연부연납 신청 방법과 가산금은 <a href="/column/24-inheritance-tax-installment.html">칼럼 24</a>(상속세), <a href="/column/77-gift-tax-installment.html">칼럼 77</a>(증여세)을 참고하세요.</li>
</ul>

<h2>5. 챙겨 두실 것</h2>
<ul class="check">
<li>☐ 연부연납 신청서(신고기한까지)</li>
<li>☐ 담보 제공 재산 등기부등본·평가 자료</li>
<li>☐ 담보 제공자(가족)의 동의·인감 서류</li>
<li>☐ 건물이면 화재보험 가입 증명</li>
</ul>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>상속세 계산서</td><td>연부연납 대상 세액</td></tr>
<tr><td>담보 재산 목록</td><td>필요 가액(120%)</td></tr>
<tr><td>보증보험 견적</td><td>수수료 비교</td></tr>
</table></div>
""" + _CTA

BASIS = '2027.01.01 현행 법령 기준'
def HD(): return '<div class="ver">2027 Ver.</div><div class="brand"><img src="mark.png">세무법인 인성</div>'
def FT(n, basis=True, law=''): return (f'<div class="basis">{law + " · " if law else ""}{BASIS}</div>' if basis else '') + f'<div class="pg">{n} / 7</div>'

CARDS = [
f"""<div class="c bg-night">{HD()}
<div class="bokeh" style="left:90px;top:220px;width:120px;height:120px;background:#d9f2c4;opacity:.3"></div>
<div class="bokeh" style="left:860px;top:260px;width:90px;height:90px;background:#ffe3b0;opacity:.25"></div>
<div class="cv-glow"></div>
<img class="ch" src="ch/wow-magnify.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">연부연납 담보로 가족 재산</div><div class="t">증여세<br>안 나와요</div><div class="series">증여세 절세 series {SERIES}편</div></div>
{FT(1, False)}</div>""",
f"""<div class="c dk bg-mint">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#11684a">고객님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:840px"><div class="who">이○○ 님</div><div class="say">상속세 나눠 내려고<br>어머니 집을 담보로.<br><span class="mk">증여가 되나요?</span></div></div>
<div class="bub r" style="right:60px;top:690px;width:680px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">납세담보 제공은<br><span class="hl">증여 아니에요</span></div></div>
<img class="ch" src="ch/smile-thumb.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#11684a">퀴즈로 확인 →</div>
{FT(2, False)}</div>""",
f"""<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:56px;font-weight:900;line-height:1.3;letter-spacing:-2px">가족 집을 연부연납<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">담보로 쓰면</span><br>증여세가 나온다?</div>
<div class="ox x" style="left:60px;top:640px"></div>
<img class="ch" src="ch/wink-none.svg" style="left:470px;top:620px;width:460px">
<div class="note" style="top:1020px">정답은 <b class="hl" style="font-weight:900">X</b>! 증여세<br><b style="font-weight:900">과세대상이 아니에요</b></div>
{FT(3, True, '기획재정부 재산세제과-158')}</div>""",
f"""<div class="c bg-navy">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">연부연납 이렇게</div><div class="h1" style="margin-top:8px">나눠 내는 순서</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#3a6fd8">①</div><div class="tx">세액 2천만 원 초과<br>신고기한까지 신청</div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">②</div><div class="tx">담보 제공<br>(가족 재산도 가능)</div></div>
 <div class="row"><div class="ic" style="background:#e08a1e">③</div><div class="tx">상속세 일반 10년<br>나눠서 납부</div></div>
</div>
{FT(4, True, '상증법 제71조')}</div>""",
f"""<div class="c bg-forest">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="font-size:34px;color:#fff3b0">연부연납</div><div class="h1" style="margin-top:8px">숫자로 기억</div></div>
<div class="tiles" style="top:390px">
 <div class="tile t-blue"><div class="who">신청 기준</div><div class="amt" style="font-size:50px">2천만 초과</div></div>
 <div class="tile t-green"><div class="who">상속세</div><div class="amt">10년</div></div>
 <div class="tile t-orange"><div class="who">증여세</div><div class="amt">5년</div></div>
 <div class="tile t-violet"><div class="who">부동산 담보</div><div class="amt">120%</div></div>
</div>
<div class="abs" style="left:60px;right:60px;top:1060px;font-size:32px;font-weight:800;color:#fff">보증보험·현금 담보는 110%예요</div>
{FT(5, True, '상증법 제71조, 국세징수법 제18조')}</div>""",
f"""<div class="c dk bg-sky">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#1b5fa8">상속세 5억 원 예시</div><div class="h1" style="font-size:62px;margin-top:6px">담보는 얼마나?</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>부동산 담보</small><b style="font-size:50px">6억 이상</b></div><div class="op">vs</div><div class="bx"><small>보증보험</small><b style="font-size:50px">5.5억 이상</b></div></div>
<div class="total" style="top:610px"><small>가족 부동산 담보</small><b>증여세 없음</b><span>재산세제과-158 · 연부연납 납세담보</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e">은행 대출 담보는<br><b style="color:#e0463c">따로 따져요!</b></div>
{FT(6, True, '국세징수법 제18조②')}</div>""",
CTA('상속세를 나눠 내신다면,', '<span class="hl">담보</span>부터 준비해요!', '2027.01.01').replace('2026 Ver.', '2027 Ver.'),
]
