import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]
CTA = runpy.run_path(os.path.join(_D, 'cta.py'))['CTA']

NUM = 378
SLUG = 'spouse-share-first-second-inheritance'
CAT = '상속세'
DATE = '2026-12-25'
TITLE = '아버지 재산을 어머니께 얼마나 나눠 드릴까요 — 배우자상속공제는 법정상속분(최대 30억 원)까지, 5억 원 이하로 드리면 공제는 똑같이 5억 원, 어머니 상속(2차 상속) 세금까지 합쳐 비교하세요'
DESC = '상속세 및 증여세법 제19조에 따라 배우자가 실제 상속받은 금액은 법정상속분 한도(최대 30억 원)까지 공제되고, 받은 금액이 없거나 5억 원 미만이면 5억 원을 공제합니다. 배우자상속재산분할기한(신고기한 다음 날부터 9개월)까지 분할·등기해야 합니다. 다만 어머니께 많이 드릴수록 어머니가 돌아가실 때(2차 상속) 상속재산이 커지므로, 1차·2차 상속세를 합쳐 비교해야 합니다. 10년 안에 재상속되면 단기 재상속 세액공제(제30조)가 있습니다. 2026-12-25 현행 법령 기준.'
OGDESC = '상속세 및 증여세법 제19조, 제21조, 제26조, 제30조, 같은 법 시행령 제17조, 민법 제1009조'
TAGS = ['배우자상속공제', '2차상속', '상속재산분할', '단기재상속', '상속세', '부산세무사']
ALTS = ['배우자상속공제와 2차 상속 (표지)', '배우자상속공제와 2차 상속 (상담 질문)', '배우자상속공제와 2차 상속 (공제 규칙)', '배우자상속공제와 2차 상속 (O·X 퀴즈)', '배우자상속공제와 2차 상속 (합산 비교)', '배우자상속공제와 2차 상속 (챙길 것)', '배우자상속공제와 2차 상속 (상담 안내)']

BODY = """<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
아버지께서 돌아가신 뒤 가족이 상속재산을 나눌 때 가장 많이 받는 질문이 <b>"어머니 몫을 얼마로 하면 세금이 가장 적을까요?"</b>입니다. 어머니께 많이 드리면 <b>배우자상속공제</b>가 커져 지금 내는 상속세는 줄어듭니다. 하지만 그 재산은 나중에 어머니가 돌아가실 때 <b>다시 상속세(2차 상속)</b> 대상이 되고, 그때는 배우자상속공제가 없습니다. 그래서 <b>지금 세금과 나중 세금을 합쳐서</b> 보셔야 합니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li>배우자상속공제는 배우자가 <b>실제 상속받은 금액</b>을 <b>법정상속분 한도(최대 30억 원)</b>까지 공제하고, 받은 금액이 없거나 5억 원 미만이면 <b>5억 원</b>을 공제합니다.</li><li><b>배우자상속재산분할기한</b>(상속세 신고기한 다음 날부터 9개월)까지 분할하고 등기·명의개서까지 마쳐야 5억 원을 넘는 공제를 받습니다.</li><li>어머니께 많이 드릴수록 <b>2차 상속세</b>가 커질 수 있습니다. 어머니 본인 재산, 연세·건강, 생활비를 함께 놓고 <b>1차 + 2차 합계</b>로 비교하세요.</li></ol>
<div class="small" style="margin-top:8px">(상속세 및 증여세법 제19조·제21조·제26조·제30조, 같은 법 시행령 제17조 / 2026-12-25 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"아버지가 20억 원을 남기셨습니다. 어머니와 저희 남매 둘이 상속인인데, 세금을 줄이려면 어머니께 전부 드리는 게 좋다고들 하던데 맞나요?"</div>

<h2>1. 배우자상속공제, 이렇게 정해집니다</h2>
<div class="tbl"><table>
<tr><th>구분</th><th>내용</th><th>근거</th></tr>
<tr><td>공제 금액</td><td>배우자가 <b>실제 상속받은 금액</b>(받은 재산에서 넘겨받은 채무·공과금 등을 뺀 금액)</td><td>제19조①, 시행령 제17조</td></tr>
<tr><td>한도 ①</td><td>(상속재산 − 상속인 아닌 사람이 받은 유증 + 10년 안 상속인 사전증여) × <b>배우자 법정상속분</b> − 배우자 사전증여분의 증여세 과세표준</td><td>제19조①1호</td></tr>
<tr><td>한도 ②</td><td><b>30억 원</b> (①과 ② 중 작은 금액)</td><td>제19조①2호</td></tr>
<tr><td>최소 공제</td><td>받은 금액이 없거나 5억 원 미만이면 <b>5억 원</b></td><td>제19조④</td></tr>
<tr><td>분할기한</td><td>상속세 신고기한 다음 날부터 <b>9개월</b>까지 분할 + 등기·등록·명의개서, 분할 사실 신고</td><td>제19조②</td></tr>
</table></div>
<p class="small">※ 배우자 법정상속분은 자녀 몫의 1.5배입니다(민법 제1009조). 자녀 2명이면 1.5 ÷ 3.5 = 3/7입니다. 소송 등 부득이한 사유로 기한 안에 나누지 못하면, 기한까지 그 사유를 신고하고 기한(소송은 종료일) 다음 날부터 6개월 안에 분할·신고하면 됩니다(제19조③).</p>

<h2>2. 1차 + 2차 상속세 합산 비교 (가상 사례)</h2>
<p>아버지 상속재산 <b>20억 원</b>(채무 없음, 부동산), 상속인은 어머니와 성인 자녀 2명, <b>어머니 본인 재산 3억 원</b>, 재산 가치는 그대로이고 어머니가 <b>10년이 지나 돌아가신다</b>고 가정합니다. 1차에는 일괄공제 5억 원 + 배우자상속공제, 2차에는 일괄공제 5억 원만 적용합니다.</p>
<div class="tbl"><table>
<tr><th>어머니 몫</th><th>배우자공제</th><th>1차 상속세</th><th>2차 상속세</th><th>합계</th></tr>
<tr><td>0원 (자녀만 상속)</td><td>5억 원</td><td>2억 4,000만 원</td><td>0원</td><td><b>2억 4,000만 원</b></td></tr>
<tr><td>5억 원</td><td>5억 원</td><td>2억 4,000만 원</td><td>5,000만 원</td><td>2억 9,000만 원</td></tr>
<tr><td>법정상속분 약 8억 5,714만 원</td><td>약 8억 5,714만 원</td><td>약 1억 3,286만 원</td><td>약 1억 3,714만 원</td><td>약 2억 7,000만 원</td></tr>
<tr><td>10억 원</td><td>약 8억 5,714만 원(한도)</td><td>약 1억 3,286만 원</td><td>1억 8,000만 원</td><td>약 3억 1,286만 원</td></tr>
</table></div>
<p class="small">※ python으로 계산·검산한 가상 사례이며 산출세액 기준입니다(신고세액공제 3%, 금융재산·동거주택 공제, 지방세 등 제외). 어머니가 <b>5년 안에</b> 돌아가시면 단기 재상속 세액공제 60%가 적용되어, 법정상속분 안은 합계 약 2억 3,584만 원, 5억 원 안은 약 2억 5,400만 원으로 줄어듭니다(제30조).</p>
<ul>
<li><b>5억 원 이하로 드리는 것</b>은 1차 공제가 늘지 않으면서 2차 상속재산만 늘립니다.</li>
<li><b>법정상속분을 넘겨 드리는 것</b>은 넘는 부분이 공제되지 않아 손해입니다.</li>
<li>어머니 몫을 <b>법정상속분까지</b> 드리면 <b>지금 내는 세금</b>은 약 1억 700만 원 줄지만, 어머니 재산이 생활비로 줄지 않고 오래 남는다면 합계로는 자녀가 받는 편이 더 적을 수 있습니다. 반대로 어머니가 노후 자금으로 쓰시거나, 일찍 재상속되면 결과가 달라집니다.</li>
</ul>

<h2>3. 챙겨 두실 것</h2>
<ul class="check">
<li>☐ 상속세 신고기한(사망일이 속한 달의 말일부터 6개월) 다음 날부터 <b>9개월 안에</b> 분할협의·등기까지 마치세요.</li>
<li>☐ 분할기한이 지난 뒤 다시 나누면 증여세 문제가 생길 수 있습니다(<a href="/column/28-inheritance-division-gift-tax.html">칼럼 28</a> 참고).</li>
<li>☐ 어머니 <b>본인 재산·연세·건강·생활비</b>를 함께 놓고 1차·2차 합계를 비교하세요.</li>
<li>☐ 아버지가 생전에 어머니께 증여한 재산(10년 안)이 있으면 공제 한도에서 빠지는 금액을 확인하세요.</li>
<li>☐ 배우자공제 기본 내용은 <a href="/column/05-inheritance-basic-deductions.html">칼럼 05</a>, 단기 재상속 공제는 <a href="/column/76-short-term-reinheritance-credit.html">칼럼 76</a>에서 보실 수 있습니다.</li>
</ul>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>상속재산·채무 목록</td><td>상속재산가액, 배우자 실제 상속액</td></tr>
<tr><td>가족관계증명서</td><td>상속인 수, 법정상속분</td></tr>
<tr><td>10년 안 사전증여 내역</td><td>공제 한도 계산</td></tr>
<tr><td>어머니 본인 재산 내역</td><td>2차 상속세 예상</td></tr>
</table></div>
""" + _CTA

BASIS = '2026.12.25 현행 법령 기준'
def HD(): return '<div class="ver">2026 Ver.</div><div class="brand"><img src="mark.png">세무법인 인성</div>'
def FT(n, basis=True, law=''): return (f'<div class="basis">{law + " · " if law else ""}{BASIS}</div>' if basis else '') + f'<div class="pg">{n} / 7</div>'

CARDS = [
f"""<div class="c bg-sunset">{HD()}
<div class="bokeh" style="left:90px;top:220px;width:120px;height:120px;background:#ffe3b0;opacity:.3"></div>
<div class="bokeh" style="left:860px;top:260px;width:90px;height:90px;background:#ffd0e0;opacity:.35"></div>
<div class="cv-glow"></div>
<img class="ch" src="ch/wink-doc.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">배우자상속공제와 2차 상속</div><div class="t">어머니 몫,<br>얼마가 좋을까요?</div><div class="series">상속세 절세 series 17편</div></div>
{FT(1, False)}</div>""",
f"""<div class="c dk bg-cream">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#a0522d">고객님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:840px"><div class="who">한○○ 고객님</div><div class="say">아버지 재산 20억 원,<br>어머니께 다 드리면<br><span class="mk">세금이 제일 적나요?</span></div></div>
<div class="bub r" style="right:60px;top:690px;width:680px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px"><span class="hl">2차 상속</span>까지<br>합쳐 보셔야 해요</div></div>
<img class="ch" src="ch/smile-thumb.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#a0522d">공제 규칙 →</div>
{FT(2, False)}</div>""",
f"""<div class="c bg-navy">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">배우자가 실제 받은 금액</div><div class="h1" style="margin-top:8px">배우자상속공제</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#2fa36b">↑</div><div class="tx">한도: 법정상속분<br><span style="color:#1f8a57">최대 30억 원</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">5</div><div class="tx">5억 원 미만이면<br><span style="color:#1b5fa8">5억 원 공제</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">9</div><div class="tx">분할·등기 기한<br><span style="color:#c0392b">신고기한 후 9개월</span></div></div>
</div>
{FT(3, True, '상증법 제19조')}</div>""",
f"""<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:60px;font-weight:900;line-height:1.3;letter-spacing:-2px">어머니께 3억 원을 드리면<br>배우자공제는<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">3억 원이다?</span></div>
<div class="ox x" style="left:60px;top:640px"></div>
<img class="ch" src="ch/wow-none.svg" style="left:470px;top:620px;width:460px">
<div class="note" style="top:1020px">정답은 <b class="hl" style="font-weight:900">X</b>! 5억 원 미만이면<br><b style="font-weight:900">5억 원을 공제</b>해 드려요.</div>
{FT(4, True, '상증법 제19조④')}</div>""",
f"""<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">20억 원 · 어머니 재산 3억 (가상)</div><div class="h1" style="font-size:62px;margin-top:6px">1차 + 2차 합계</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>자녀만 상속</small><b style="color:#2fa36b;font-size:54px">2.4억</b></div><div class="op">vs</div><div class="bx"><small>법정상속분</small><b style="color:#e0463c;font-size:54px">약 2.7억</b></div></div>
<div class="total" style="top:610px"><small>지금 내는 세금만 보면</small><b>1.33억 vs 2.4억</b><span>법정상속분 안이 지금은 적어요</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e">어머니 생활비·연세에 따라<br><b style="color:#e0463c">결과가 달라져요</b></div>
{FT(5, True, '상증법 제19조·제26조')}</div>""",
f"""<div class="c bg-night">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:34px">나누기 전에</div><div class="h1" style="margin-top:8px">이것만 확인</div></div>
<div class="rows" style="top:390px">
 <div class="row"><div class="ic" style="background:#2fa36b">①</div><div class="tx">법정상속분 넘게는<br><span style="color:#1f8a57">공제 안 돼요</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">어머니 재산·생활비로<br><span style="color:#1b5fa8">2차 상속세 예상</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">10년 안 재상속은<br><span style="color:#c0392b">단기재상속 공제</span></div></div>
</div>
{FT(6, True, '상증법 제19조·제30조')}</div>""",
CTA('상속재산 나누기 전에,', '<span class="hl">1차·2차 합계</span> 비교!', '2026.12.25'),
]
