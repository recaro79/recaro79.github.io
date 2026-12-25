import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]
CTA = runpy.run_path(os.path.join(_D, 'cta.py'))['CTA']

NUM = 406
SLUG = 'forest-timber-income-tax-free-30m'
CAT = '종합소득세'
DATE = '2026-12-25'
TITLE = '산에 심은 나무를 베어 파신다면 — 조림 5년 이상 임목의 벌채·양도 소득은 연 3,000만 원까지 비과세(2026년 소득분부터, 종전 600만 원), 상속받은 나무는 부모님 조림기간까지 합산'
DESC = '소득세법 제12조제2호마목과 시행령 제9조의3에 따라 조림기간 5년 이상인 임지의 임목을 벌채하거나 양도해 생긴 사업소득은 소득금액 기준 연 3,000만 원 이하의 금액까지 비과세합니다. 2025.12.23. 개정으로 한도가 연 600만 원에서 3,000만 원으로 올랐고 2026.1.1. 이후 발생 소득분부터 적용합니다(부칙 제2조). 조림기간은 직접 조림은 식림 완료일, 매입은 매입일, 증여는 증여일부터 세고, 상속받은 임목은 피상속인의 조림개시일부터 셉니다. 2026-12-25 현행 법령 기준.'
OGDESC = '소득세법 제12조제2호마목, 시행령 제9조의3, 법률 제21221호 부칙 제2조'
TAGS = ['임목벌채', '산림소득', '비과세', '임업인', '종합소득세', '부산세무사']
ALTS = ['임목 벌채 소득 비과세 (표지)', '임목 벌채 소득 비과세 (상담 질문)', '임목 벌채 소득 비과세 (조림기간 계산)', '임목 벌채 소득 비과세 (O·X 퀴즈)', '임목 벌채 소득 비과세 (계산 예시)', '임목 벌채 소득 비과세 (확인할 점)', '임목 벌채 소득 비과세 (상담 안내)']

BODY = """<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
부모님 때부터 가꿔 온 산에서 <b>다 자란 나무를 베어 팔거나</b>, 나무를 서 있는 채로 통째로 파시는 경우가 있습니다. 이 소득은 사업소득이지만, 오랫동안 산을 가꾼 분을 위해 세법은 일정 금액까지 <b>세금을 매기지 않습니다</b>. 2026년부터는 그 한도가 <b>연 600만 원에서 3,000만 원</b>으로 크게 늘었습니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li><b>조림기간 5년 이상</b>인 임지의 임목을 벌채하거나 양도해 생긴 소득은 <b>소득금액 기준 연 3,000만 원까지 비과세</b>입니다(넘는 부분은 과세).</li><li>한도는 <b>2026.1.1. 이후 발생 소득분</b>부터 600만 원에서 3,000만 원으로 올랐습니다.</li><li>조림기간은 직접 심은 나무는 <b>식림 완료일</b>, 산 나무는 <b>매입일</b>, 증여받은 나무는 <b>증여일</b>부터 세고, <b>상속받은 나무</b>는 부모님의 조림개시일부터 이어서 셉니다.</li></ol>
<div class="small" style="margin-top:8px">(소득세법 제12조제2호마목, 시행령 제9조의3, 법률 제21221호 부칙 제2조 / 2026-12-25 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"아버지가 30년 전에 심으신 편백나무 숲을 물려받았는데, 올해 일부를 베어 팔았습니다. 남는 돈이 3천만 원쯤인데 종합소득세를 내야 하나요?"</div>

<h2>1. 조림기간 계산 (시행령 제9조의3①)</h2>
<div class="tbl"><table>
<tr><th>임목을 갖게 된 방법</th><th>조림기간 시작일</th></tr>
<tr><td>직접 조림</td><td><b>식림을 완료한 날</b>(임분 단위)</td></tr>
<tr><td>도급으로 식림</td><td>임목을 <b>인도받은 날</b>(임분 단위)</td></tr>
<tr><td>다른 사람이 조림한 임목을 매입</td><td><b>매입한 날</b></td></tr>
<tr><td>증여받은 임목</td><td><b>증여받은 날</b></td></tr>
<tr><td>상속받은 임목</td><td><b>피상속인</b>의 조림개시일(위 기준)부터</td></tr>
<tr><td>분수계약(산주·비용부담자·조림자 수익 분배) 권리 취득</td><td>권리를 취득한 날</td></tr>
</table></div>
<p class="small">※ 조림기간은 시작일부터 <b>벌채 또는 양도한 날</b>까지입니다. 임분(같은 모습으로 구분되는 숲의 경영 단위)별로 따로 판단합니다(같은 조 ③).</p>

<h2>2. 계산 예시 (가상 사례)</h2>
<p>상속받은 숲(아버지 조림 30년)의 임목을 2026년에 팔아 <b>소득금액(필요경비 차감 후) 4,000만 원</b>이 생겼다고 가정합니다.</p>
<div class="tbl"><table>
<tr><th>구분</th><th>2025년까지 기준(한도 600만 원)</th><th>2026년 소득분부터(한도 3,000만 원)</th></tr>
<tr><td>비과세 금액</td><td>600만 원</td><td><b>3,000만 원</b></td></tr>
<tr><td>과세되는 소득금액</td><td>3,400만 원</td><td><b>1,000만 원</b></td></tr>
</table></div>
<p class="small">※ python으로 계산·검산한 가상 사례입니다. 과세되는 부분은 다른 종합소득과 합산해 5월에 신고합니다. 소득금액은 시행령 제51조·제55조에 따라 계산한 금액입니다(시행령 제9조의3②).</p>

<h2>3. 확인하실 점</h2>
<ul>
<li>조림기간이 <b>5년 미만</b>이면 비과세가 적용되지 않습니다. 매입하거나 증여받은 숲은 그날부터 다시 세는 점에 주의하세요.</li>
<li>임목이 아니라 <b>산(땅) 자체</b>를 파시면 양도소득세 대상이며, 10년 이상 직접 경영한 자경산지는 감면이 있습니다(<a href="/column/227-self-managed-forest-land-tax-reduction.html">칼럼 227</a>).</li>
<li>숲을 자녀에게 물려주실 계획이라면 상속으로 받으면 조림기간이 이어지지만, <b>증여</b>로 받으면 증여일부터 새로 셉니다.</li>
<li>농어촌 관련 다른 비과세·감면은 <a href="/column/383-farm-fishery-tax-relief-permanent-2027.html">칼럼 383</a>을 보세요.</li>
</ul>

<h2>4. 챙겨 두실 것</h2>
<ul class="check">
<li>☐ <b>식림 완료일</b>(조림 사업 완료 서류)·매입·증여·상속 서류를 정리하세요.</li>
<li>☐ 벌채 허가·판매 계약서와 <b>판매대금 입금 내역</b>을 보관하세요.</li>
<li>☐ 벌채·운반 비용 등 <b>필요경비 증빙</b>을 모아 두세요.</li>
<li>☐ 소득금액이 3,000만 원을 넘으면 넘는 부분을 <b>5월에 신고</b>하세요.</li>
</ul>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>조림 완료·임목 취득 서류</td><td>조림기간 5년 여부</td></tr>
<tr><td>벌채 허가·판매 계약서</td><td>수입금액</td></tr>
<tr><td>비용 영수증</td><td>필요경비·소득금액</td></tr>
</table></div>
""" + _CTA

BASIS = '2026.12.25 현행 법령 기준'
def HD(): return '<div class="ver">2026 Ver.</div><div class="brand"><img src="mark.png">세무법인 인성</div>'
def FT(n, basis=True, law=''): return (f'<div class="basis">{law + " · " if law else ""}{BASIS}</div>' if basis else '') + f'<div class="pg">{n} / 7</div>'

CARDS = [
f"""<div class="c bg-night">{HD()}
<div class="bokeh" style="left:90px;top:220px;width:120px;height:120px;background:#d4f5c4;opacity:.25"></div>
<div class="bokeh" style="left:860px;top:260px;width:90px;height:90px;background:#bfe3ff;opacity:.3"></div>
<div class="cv-glow"></div>
<img class="ch" src="ch/smile-wave.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">산에 심은 나무를 팔면</div><div class="t">연 3,000만 원까지<br>비과세</div><div class="series">종합소득세 절세 series 53편</div></div>
{FT(1, False)}</div>""",
f"""<div class="c dk bg-cream">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#a0522d">고객님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:840px"><div class="who">윤○○ 고객님</div><div class="say">아버지가 심은 편백나무를<br>베어 팔았어요.<br><span class="mk">소득세 내나요?</span></div></div>
<div class="bub r" style="right:60px;top:690px;width:680px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">조림 5년 이상이면<br><span class="hl">3천만 원까지 비과세</span></div></div>
<img class="ch" src="ch/smile-thumb.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#a0522d">조림기간 →</div>
{FT(2, False)}</div>""",
f"""<div class="c bg-navy">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">5년은 언제부터?</div><div class="h1" style="margin-top:8px">조림기간 계산</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#2fa36b">①</div><div class="tx">직접 심은 나무<br><span style="color:#1f8a57">식림 완료일부터</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">산 나무·증여받은 나무<br><span style="color:#1b5fa8">매입일·증여일부터</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">상속받은 나무<br><span style="color:#c0392b">부모님 조림개시일부터</span></div></div>
</div>
{FT(3, True, '소득세법 시행령 제9조의3①')}</div>""",
f"""<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:60px;font-weight:900;line-height:1.3;letter-spacing:-2px">증여받은 숲도<br>부모님 조림기간을<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">이어서 센다?</span></div>
<div class="ox x" style="left:60px;top:640px"></div>
<img class="ch" src="ch/wow-none.svg" style="left:470px;top:620px;width:460px">
<div class="note" style="top:1020px">정답은 <b class="hl" style="font-weight:900">X</b>! 증여는 증여일부터,<br><b style="font-weight:900">상속만 이어서</b> 셉니다.</div>
{FT(4, True, '소득세법 시행령 제9조의3①4호·5호')}</div>""",
f"""<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">벌채 소득금액 4,000만 원 (가상)</div><div class="h1" style="font-size:62px;margin-top:6px">과세 소득</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>2025년까지</small><b style="font-size:54px">3,400만</b></div><div class="op">→</div><div class="bx"><small>2026년부터</small><b style="color:#2fa36b;font-size:54px">1,000만</b></div></div>
<div class="total" style="top:610px"><small>비과세 한도</small><b>600만→3천만</b><span>2026.1.1. 이후 발생 소득분</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e">넘는 부분은<br><b style="color:#e0463c">5월 종합소득세 신고</b></div>
{FT(5, True, '소득세법 제12조2호마목, 부칙 제2조')}</div>""",
f"""<div class="c bg-sunset">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:34px">알아 두세요</div><div class="h1" style="margin-top:8px">확인할 점</div></div>
<div class="rows" style="top:390px">
 <div class="row"><div class="ic" style="background:#3d8bff">①</div><div class="tx">조림 5년 미만<br><span style="color:#1b5fa8">비과세 안 됨</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">②</div><div class="tx">산(땅)을 팔면<br><span style="color:#1f8a57">양도소득세</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">물려줄 땐<br><span style="color:#c0392b">상속 vs 증여 차이</span></div></div>
</div>
<div class="abs" style="left:60px;right:60px;top:1060px;font-size:34px;font-weight:800;color:#fff">식림·벌채 서류를 꼭 보관하세요!</div>
{FT(6, True, '소득세법 제12조2호마목')}</div>""",
CTA('숲에서 나무를 파신다면,', '<span class="hl">비과세 한도</span> 확인!', '2026.12.25'),
]
