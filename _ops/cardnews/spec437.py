import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]
CTA = runpy.run_path(os.path.join(_D, 'cta.py'))['CTA']

NUM = 437
SLUG = 'income-tax-installment-payment-deadline-extension'
CAT = '종합소득세'
DATE = '2027-01-01'
TITLE = '5월 종합소득세, 한꺼번에 내기 어려우시면 — 1천만 원이 넘으면 2개월 나눠 내기, 사업 손실·질병이면 납부기한 연장(최대 9개월)을 신청하세요'
DESC = '종합소득세 납부할 세액이 1천만 원을 넘으면 납부기한이 지난 후 2개월 안에 나눠 낼 수 있습니다(소득세법 제77조). 2천만 원 이하이면 1천만 원을 넘는 금액, 2천만 원을 넘으면 세액의 50% 이하를 나눠 냅니다(시행령 제140조). 재난·도난, 사업의 현저한 손실·부도 우려, 본인·동거가족의 6개월 이상 치료 필요 질병 등으로 낼 수 없으면 납부기한 등 연장(분납 포함)을 신청할 수 있고, 연장 기간은 9개월 이내입니다(국세징수법 제13조, 시행령 제12조). 2027-01-01 현행 법령 기준.'
OGDESC = '소득세법 제77조, 시행령 제140조, 국세징수법 제13조·제15조, 시행령 제11조·제12조'
TAGS = ['종합소득세', '분할납부', '분납', '납부기한연장', '5월신고', '부산세무사']
ALTS = ['종합소득세 분납·납부기한 연장 (표지)', '종합소득세 분납 (상담 질문)', '분납 가능 금액 (숫자 타일)', '분납 O·X 퀴즈', '분납 계산 예시', '납부기한 연장 사유 (목록)', '종합소득세 분납·납부기한 연장 (상담 안내)']

BODY = """<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
새해가 되면 사장님들이 가장 걱정하시는 것 중 하나가 5월 종합소득세입니다. 세금이 크게 나왔는데 한꺼번에 낼 돈이 부족하다면, 그냥 미루지 마시고 <b>분할납부(분납)</b>나 <b>납부기한 연장</b>을 활용하세요. 기한을 넘기면 하루하루 <b>납부지연가산세</b>가 붙습니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li>납부할 종합소득세가 <b>1천만 원을 넘으면</b> 일부를 납부기한 후 <b>2개월 안</b>에 나눠 낼 수 있습니다(소득세법 제77조).</li><li>나눠 낼 수 있는 금액: 세액 <b>2천만 원 이하</b>면 <b>1천만 원을 넘는 금액</b>, <b>2천만 원 초과</b>면 <b>세액의 50% 이하</b>(시행령 제140조).</li><li>사업의 현저한 손실·부도 우려, 재난·도난, 본인·동거가족의 <b>6개월 이상 치료</b> 질병 등이면 세무서에 <b>납부기한 등 연장(분납 포함)</b>을 신청할 수 있고, 기간은 <b>9개월 이내</b>입니다(국세징수법 제13조, 시행령 제12조①).</li></ol>
<div class="small" style="margin-top:8px">(소득세법 제77조, 시행령 제140조, 국세징수법 제13조·제15조, 시행령 제11조·제12조 / 2027-01-01 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"작년에 매출이 좋아서 종합소득세가 3,000만 원 정도 나올 것 같은데, 5월 말에 한꺼번에 내기가 빠듯합니다. 나눠 낼 방법이 있을까요?"</div>

<h2>1. 분할납부(분납) — 신고할 때 신청</h2>
<div class="tbl"><table>
<tr><th>납부할 세액</th><th>나눠 낼 수 있는 금액</th><th>예시</th></tr>
<tr><td>1천만 원 이하</td><td>분납 불가</td><td>-</td></tr>
<tr><td>1천만 원 초과 ~ 2천만 원 이하</td><td><b>1천만 원을 넘는 금액</b></td><td>1,500만 원 → 5월 1,000만 + 나중 500만</td></tr>
<tr><td>2천만 원 초과</td><td><b>세액의 50% 이하</b></td><td>3,000만 원 → 5월 1,500만 + 나중 1,500만</td></tr>
</table></div>
<p>나중 몫의 기한은 납부기한이 지난 후 <b>2개월 이내</b>입니다. 2027년 5월 신고분이라면 <b>2027.7.31.(토)</b>이 기한인데 토요일이라 <b>8.2.(월)</b>까지 내시면 됩니다(국세기본법 제5조). 성실신고확인 대상자(6.30. 신고)는 8.31.까지입니다. 분납은 <b>신고서에 분납할 세액을 적는 것</b>으로 신청합니다.</p>
<p class="small">※ python으로 분납 가능액을 계산·검산하고 요일을 확인했습니다. 중간예납(11월)·확정신고 추가납부 등에도 같은 분납 규정이 적용됩니다(소득세법 제77조: 제65조·제69조·제76조 세액).</p>

<h2>2. 납부기한 등 연장 — 사정이 어려울 때 세무서에 신청</h2>
<div class="tbl"><table>
<tr><th>연장 사유(국세징수법 제13조①)</th></tr>
<tr><td>1. 재난 또는 도난으로 재산에 심한 손실을 입은 경우</td></tr>
<tr><td>2. 경영하는 사업에 <b>현저한 손실</b>이 생기거나 <b>부도·도산 우려</b>가 있는 경우</td></tr>
<tr><td>3. 본인 또는 동거가족이 질병·중상해로 <b>6개월 이상 치료</b>가 필요하거나 사망하여 상중인 경우</td></tr>
<tr><td>4. 장부가 압수·영치된 경우, 장부 대행 세무사 등이 재해를 입은 경우 등(시행령 제11조)</td></tr>
</table></div>
<ul>
<li><b>기간</b>: 연장한 날의 다음 날부터 <b>9개월 이내</b>, 그 기간 중 분납 금액·기한을 정할 수 있습니다. 특별재난지역·고용재난지역 사업자 등은 최대 2년까지 가능합니다(시행령 제12조).</li>
<li><b>신청</b>: 납부기한 만료일 <b>10일 전까지</b> 신청했는데 세무서가 10일 안에 답하지 않으면 승인된 것으로 봅니다(국세징수법 제13조⑤).</li>
<li><b>담보</b>: 세무서는 납세담보를 요구할 수 있지만, 사업이 중대한 위기에 처해 연장 기한까지 낼 수 있다고 인정되는 경우 등은 요구하지 않습니다(제15조).</li>
</ul>

<h2>3. 이런 점을 꼭 확인하세요</h2>
<ul>
<li>신고는 기한 안에 꼭 하세요. 돈이 없다고 <b>신고까지 안 하면</b> 무신고가산세(20%)가 더 붙습니다(<a href="/column/257-tax-penalty-basics-nonfiling-underreporting.html">칼럼 257</a>).</li>
<li>분납한 나중 몫도 기한을 넘기면 그때부터 납부지연가산세가 붙습니다.</li>
<li>밀린 세금이 오래되면 신용정보 제공·출국금지 등 제재가 있습니다(<a href="/column/276-tax-arrears-sanctions.html">칼럼 276</a>).</li>
<li>지방소득세(소득세의 10%)는 지방자치단체에 따로 냅니다.</li>
</ul>

<h2>4. 챙겨 두실 것</h2>
<ul class="check">
<li>☐ 예상 세액 계산(분납 가능 여부 확인)</li>
<li>☐ 연장 신청 시 사업 손실·질병 등을 보여 줄 <b>증빙 자료</b>(재무제표·진단서 등)</li>
<li>☐ 분납 기한(8.2. 또는 8.31.) 달력 표시</li>
<li>☐ 중간예납 고지서(11월)도 같은 방법으로 분납 검토</li>
</ul>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>작년 매출·경비 자료</td><td>예상 세액, 절세 가능 항목</td></tr>
<tr><td>자금 사정 자료</td><td>분납·연장 신청 여부</td></tr>
<tr><td>체납·고지 내역</td><td>기존 체납 정리</td></tr>
</table></div>
""" + _CTA

BASIS = '2027.01.01 현행 법령 기준'
def HD(): return '<div class="ver">2027 Ver.</div><div class="brand"><img src="mark.png">세무법인 인성</div>'
def FT(n, basis=True, law=''): return (f'<div class="basis">{law + " · " if law else ""}{BASIS}</div>' if basis else '') + f'<div class="pg">{n} / 7</div>'

CARDS = [
f"""<div class="c bg-orange">{HD()}
<div class="bokeh" style="left:90px;top:220px;width:120px;height:120px;background:#fff3b0;opacity:.3"></div>
<div class="bokeh" style="left:860px;top:260px;width:90px;height:90px;background:#ffe0e0;opacity:.3"></div>
<div class="cv-glow"></div>
<img class="ch" src="ch/smile-calc.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">5월 종합소득세가 부담된다면</div><div class="t">나눠 내고<br>미뤄 내세요</div><div class="series">종합소득세 절세 series 60편</div></div>
{FT(1, False)}</div>""",
f"""<div class="c dk bg-cream">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#a0522d">사장님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:840px"><div class="who">배○○ 사장님</div><div class="say">종합소득세가 3천만 원!<br>5월에 한꺼번에는<br><span class="mk">힘든데요…</span></div></div>
<div class="bub r" style="right:60px;top:690px;width:680px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">절반 <span class="hl">1,500만 원</span>은<br>8월 초에 내셔도 돼요</div></div>
<img class="ch" src="ch/smile-thumb.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#a0522d">분납 기준 →</div>
{FT(2, False)}</div>""",
f"""<div class="c bg-sunset">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:34px">세액별로</div><div class="h1" style="margin-top:8px">나눠 낼 수 있는 금액</div></div>
<div class="tiles" style="top:390px">
 <div class="tile t-red"><div class="who">1천만 원 이하</div><div class="amt" style="font-size:54px">분납 불가</div></div>
 <div class="tile t-blue"><div class="who">2천만 원 이하</div><div class="amt" style="font-size:48px">1천만 초과분</div></div>
 <div class="tile t-green"><div class="who">2천만 원 초과</div><div class="amt" style="font-size:54px">50% 이하</div></div>
 <div class="tile t-green"><div class="who">나중 몫 기한</div><div class="amt" style="font-size:54px">+2개월</div></div>
</div>
<div class="abs" style="left:60px;right:60px;top:1060px;font-size:32px;font-weight:800;color:#fff">신고서에 분납 세액을 적으면 끝!</div>
{FT(3, True, '소득세법 제77조, 시행령 제140조')}</div>""",
f"""<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:60px;font-weight:900;line-height:1.3;letter-spacing:-2px">낼 돈이 없으면<br>신고도 나중에<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">하면 된다?</span></div>
<div class="ox x" style="left:60px;top:640px"></div>
<img class="ch" src="ch/wow-none.svg" style="left:470px;top:620px;width:460px">
<div class="note" style="top:1020px">정답은 <b class="hl" style="font-weight:900">X</b>! 신고는 기한 안에 하고<br><b style="font-weight:900">분납·연장을 신청하세요</b></div>
{FT(4, True, '국세기본법 제47조의2')}</div>""",
f"""<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">종합소득세 3,000만 원 (2027년 5월 신고)</div><div class="h1" style="font-size:62px;margin-top:6px">언제 얼마?</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>5월 31일</small><b style="font-size:54px">1,500만</b></div><div class="op">+</div><div class="bx"><small>8월 2일(월)</small><b style="font-size:54px">1,500만</b></div></div>
<div class="total" style="top:610px"><small>분납 가능액</small><b>1,500만 원</b><span>2천만 원 초과 → 세액의 50% 이하</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e">7.31.이 토요일이라<br><b style="color:#e0463c">8.2.까지</b></div>
{FT(5, True, '소득세법 시행령 제140조, 국세기본법 제5조')}</div>""",
f"""<div class="c bg-navy">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">이런 사정이면</div><div class="h1" style="margin-top:8px">납부기한 연장</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#e0463c">①</div><div class="tx">사업 현저한 손실<br><span style="color:#c0392b">부도·도산 우려</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">본인·가족 질병<br><span style="color:#1b5fa8">6개월 이상 치료</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">③</div><div class="tx">재난·도난 피해<br><span style="color:#1f8a57">최대 9개월 연장</span></div></div>
</div>
{FT(6, True, '국세징수법 제13조, 시행령 제12조')}</div>""",
CTA('종합소득세가 부담되신다면,', '<span class="hl">분납·연장</span>부터 확인!', '2027.01.01').replace('2026 Ver.', '2027 Ver.'),
]
