import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]
CTA = runpy.run_path(os.path.join(_D, 'cta.py'))['CTA']

NUM = 381
SLUG = 'disaster-loss-tax-credit-business'
CAT = '종합소득세·법인세'
DATE = '2026-12-25'
TITLE = '불이 나거나 태풍·홍수로 가게·공장 자산을 20% 이상 잃으셨다면 — 잃은 비율만큼 소득세·법인세를 깎아 드립니다(재해손실세액공제, 재해일부터 3개월 안 신청)'
DESC = '소득세법 제58조·법인세법 제58조에 따라 사업자가 천재지변이나 화재 등 재해로 토지를 제외한 사업용 자산총액의 20% 이상을 잃어 납세가 곤란하면, 미납 세액과 재해 연도 세액에 자산상실비율을 곱한 금액(잃은 자산 가액 한도)을 공제합니다. 신청은 신고기한(남은 기간이 3개월 미만이면 재해일부터 3개월) 또는 미납 세액은 재해일부터 3개월 안에 합니다. 2026-12-25 현행 법령 기준.'
OGDESC = '소득세법 제58조, 시행령 제118조, 법인세법 제58조, 시행령 제95조'
TAGS = ['재해손실세액공제', '화재', '태풍피해', '사업자세금', '법인세', '부산세무사']
ALTS = ['재해손실세액공제 (표지)', '재해손실세액공제 (상담 질문)', '재해손실세액공제 (요건)', '재해손실세액공제 (O·X 퀴즈)', '재해손실세액공제 (계산 예시)', '재해손실세액공제 (신청 기한)', '재해손실세액공제 (상담 안내)']

BODY = """<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
가게에 <b>불이 나거나</b>, 태풍·홍수로 <b>공장 설비와 재고가 못 쓰게</b> 되면 다시 일어서는 것만으로도 벅차십니다. 이런 때 세금까지 그대로 내시라고 하면 너무 가혹하겠지요. 그래서 세법에는 재해로 사업용 자산을 많이 잃은 사업자의 세금을 <b>잃은 비율만큼 줄여 주는</b> <b>"재해손실세액공제"</b>가 있습니다. 개인사업자(소득세)와 법인(법인세) 모두 받을 수 있습니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li>천재지변·화재 등 재해로 <b>토지를 뺀 사업용 자산총액의 20% 이상</b>을 잃어 납세가 곤란하면 받을 수 있습니다.</li><li>공제액 = (<b>재해일 현재 미납 세액 + 재해 연도 세액</b>) × <b>자산상실비율</b>이며, <b>잃은 자산 가액</b>을 넘지 못합니다.</li><li>신청은 <b>그 해 신고기한</b>까지(남은 기간이 3개월 미만이면 재해일부터 3개월), 이미 나온 미납 세액은 <b>재해일부터 3개월</b> 안에 합니다.</li></ol>
<div class="small" style="margin-top:8px">(소득세법 제58조, 시행령 제118조, 법인세법 제58조, 시행령 제95조 / 2026-12-25 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"올가을 식당 주방에서 불이 나 집기와 냉장 설비가 다 탔습니다. 내년 5월 종합소득세는 그대로 다 내야 하나요?"</div>

<h2>1. 받을 수 있는 경우</h2>
<div class="tbl"><table>
<tr><th>요건</th><th>개인사업자(소득세)</th><th>법인(법인세)</th></tr>
<tr><td>재해</td><td colspan="2">천재지변이나 그 밖의 재해(화재 등)</td></tr>
<tr><td>상실 비율</td><td colspan="2">자산총액의 <b>20% 이상</b> 상실 + 납세가 곤란하다고 인정</td></tr>
<tr><td>자산총액에 들어가는 것</td><td>① 사업용 자산(토지 제외)<br>② 변상책임이 있는 남의 자산<br>③ 과세표준에 이자·배당소득이 있으면 관련 예금·주식 등</td><td>① 사업용 자산(토지 제외)<br>② 변상책임이 있는 남의 자산</td></tr>
<tr><td>공제 대상 세액</td><td><b>사업소득</b>에 대한 소득세</td><td>법인세(가산세 포함)</td></tr>
<tr><td>근거</td><td>소득세법 제58조①, 시행령 제118조①</td><td>법인세법 제58조①, 시행령 제95조①·③</td></tr>
</table></div>
<p class="small">※ 상실 비율은 <b>재해일 현재 장부가액</b>으로 계산합니다. 장부까지 타 버렸다면 세무서장이 조사·확인한 가액으로 계산합니다(소득세법 시행령 제118조②, 법인세법 시행령 제95조②). 개인은 다른 세액공제(배당세액공제·기장세액공제·외국납부세액공제 등)를 먼저 뺀 세액에 적용합니다(소득세법 제58조②).</p>

<h2>2. 공제액 계산 (가상 사례)</h2>
<p>음식점을 하시는 개인사업자가 화재로 사업용 자산(토지 제외, 장부가액) <b>5억 원</b> 중 <b>2억 원</b>을 잃었다고 가정합니다. 재해일 현재 미납 소득세가 <b>500만 원</b>, 그 해 사업소득 소득세(다른 세액공제 후)가 <b>3,000만 원</b>입니다.</p>
<div class="tbl"><table>
<tr><th>구분</th><th>계산</th><th>금액</th></tr>
<tr><td>자산상실비율</td><td>2억 ÷ 5억</td><td><b>40%</b></td></tr>
<tr><td>미납 소득세 공제</td><td>500만 × 40%</td><td>200만 원</td></tr>
<tr><td>재해 연도 소득세 공제</td><td>3,000만 × 40%</td><td>1,200만 원</td></tr>
<tr><td>합계(한도: 잃은 자산 2억 원)</td><td></td><td><b>1,400만 원</b></td></tr>
</table></div>
<p class="small">※ python으로 계산·검산한 가상 사례입니다. 지방소득세는 별도입니다. 보험금을 받으신 경우 등 구체적인 처리는 상담 때 서류를 보고 판단해 드립니다.</p>

<h2>3. 신청 기한</h2>
<div class="tbl"><table>
<tr><th>대상 세액</th><th>신청 기한</th></tr>
<tr><td>재해일 현재 <b>신고기한이 지나지 않은</b> 세금</td><td>그 <b>신고기한</b>까지. 다만 재해일부터 신고기한까지 <b>3개월 미만</b>이면 <b>재해일부터 3개월</b></td></tr>
<tr><td>재해일 현재 <b>미납된 세금·납부할 세금</b></td><td><b>재해일부터 3개월</b></td></tr>
</table></div>
<p>개인은 신청하지 않아도 공제가 적용되도록 되어 있지만(소득세법 제58조⑥), 놓치지 않으려면 <b>재해손실세액공제신청서</b>를 꼭 내시는 것이 안전합니다. 법인은 세액공제가 확인될 때까지 세무서장이 납부기한을 연장하거나 납부고지를 유예할 수 있습니다(법인세법 시행령 제95조⑥). 여러 사업자가 한꺼번에 피해를 본 <b>집단 재해</b>는 세무서장이 조사·결정한 상실비율을 적용합니다(소득세법 제58조⑦).</p>

<h2>4. 챙겨 두실 것</h2>
<ul class="check">
<li>☐ <b>소방서 화재증명원</b>, 지자체 <b>피해사실확인서</b>를 발급받으세요.</li>
<li>☐ 피해 현장 <b>사진·동영상</b>과 타 버린 설비·재고 목록을 남겨 두세요.</li>
<li>☐ 재해 직전 <b>장부(고정자산 대장·재고 명세)</b>를 세무사 사무실 등에 백업해 두세요.</li>
<li>☐ 재해일부터 <b>3개월</b>을 달력에 표시하세요.</li>
<li>☐ 당장 납부가 어렵다면 재난으로 재산에 심한 손실을 입은 경우의 <b>납부기한 연장(분할 납부 포함)</b> 신청도 함께 검토하세요(국세징수법 제13조).</li>
</ul>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>화재증명원·피해사실확인서</td><td>재해일·재해 내용</td></tr>
<tr><td>재무상태표·고정자산 대장</td><td>재해일 현재 자산총액과 상실 가액</td></tr>
<tr><td>최근 신고서·고지서</td><td>미납 세액과 그 해 예상 세액</td></tr>
<tr><td>보험 계약·보험금 지급 내역</td><td>보상 여부</td></tr>
</table></div>
""" + _CTA

BASIS = '2026.12.25 현행 법령 기준'
def HD(): return '<div class="ver">2026 Ver.</div><div class="brand"><img src="mark.png">세무법인 인성</div>'
def FT(n, basis=True, law=''): return (f'<div class="basis">{law + " · " if law else ""}{BASIS}</div>' if basis else '') + f'<div class="pg">{n} / 7</div>'

CARDS = [
f"""<div class="c bg-night">{HD()}
<div class="bokeh" style="left:90px;top:220px;width:120px;height:120px;background:#ffc59e;opacity:.25"></div>
<div class="bokeh" style="left:860px;top:260px;width:90px;height:90px;background:#bfe3ff;opacity:.3"></div>
<div class="cv-glow"></div>
<img class="ch" src="ch/smile-doc.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">화재·태풍으로 자산을 잃었다면</div><div class="t">잃은 비율만큼<br>세금을 깎아 드려요</div><div class="series">종합소득세 절세 series 47편</div></div>
{FT(1, False)}</div>""",
f"""<div class="c dk bg-cream">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#a0522d">고객님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:840px"><div class="who">이○○ 사장님</div><div class="say">식당에 불이 나<br>설비가 다 탔어요.<br><span class="mk">세금은 그대로 내나요?</span></div></div>
<div class="bub r" style="right:60px;top:690px;width:680px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">20% 이상 잃으셨다면<br><span class="hl">재해손실세액공제</span></div></div>
<img class="ch" src="ch/smile-thumb.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#a0522d">요건 보기 →</div>
{FT(2, False)}</div>""",
f"""<div class="c bg-navy">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">개인사업자·법인 모두</div><div class="h1" style="margin-top:8px">받을 수 있는 경우</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#e0463c">①</div><div class="tx">천재지변·화재 등<br><span style="color:#c0392b">재해</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">토지 뺀 사업용 자산<br><span style="color:#1b5fa8">20% 이상 상실</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">③</div><div class="tx">납세가 곤란하다고<br><span style="color:#1f8a57">인정</span></div></div>
</div>
{FT(3, True, '소득세법·법인세법 제58조①')}</div>""",
f"""<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:60px;font-weight:900;line-height:1.3;letter-spacing:-2px">가게 땅값도<br>자산총액에<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">들어간다?</span></div>
<div class="ox x" style="left:60px;top:640px"></div>
<img class="ch" src="ch/wow-none.svg" style="left:470px;top:620px;width:460px">
<div class="note" style="top:1020px">정답은 <b class="hl" style="font-weight:900">X</b>! 자산 가액에서<br><b style="font-weight:900">토지는 빼고</b> 계산합니다.</div>
{FT(4, True, '소득세법 제58조① 후단')}</div>""",
f"""<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">자산 5억 중 2억 상실 (가상)</div><div class="h1" style="font-size:62px;margin-top:6px">공제액 계산</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>세액 합계</small><b style="font-size:54px">3,500만</b></div><div class="op">×</div><div class="bx"><small>상실비율</small><b style="color:#e0463c;font-size:54px">40%</b></div></div>
<div class="total" style="top:610px"><small>재해손실세액공제</small><b>1,400만 원</b><span>미납 500만 + 그 해 세액 3,000만</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e">한도는<br><b style="color:#e0463c">잃은 자산 가액</b></div>
{FT(5, True, '소득세법 제58조①·②')}</div>""",
f"""<div class="c bg-sunset">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:34px">놓치지 마세요</div><div class="h1" style="margin-top:8px">신청 기한</div></div>
<div class="rows" style="top:390px">
 <div class="row"><div class="ic" style="background:#3d8bff">①</div><div class="tx">그 해 세금<br><span style="color:#1b5fa8">신고기한까지</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">②</div><div class="tx">남은 기간 3개월 미만<br><span style="color:#1f8a57">재해일부터 3개월</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">밀린 세금<br><span style="color:#c0392b">재해일부터 3개월</span></div></div>
</div>
<div class="abs" style="left:60px;right:60px;top:1060px;font-size:34px;font-weight:800;color:#fff">화재증명원·피해 사진 꼭 챙기세요!</div>
{FT(6, True, '소득세법 시행령 제118조③')}</div>""",
CTA('재해를 당하셨다면,', '<span class="hl">3개월 안</span> 신청!', '2026.12.25'),
]
