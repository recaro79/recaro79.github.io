import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]
CTA = runpy.run_path(os.path.join(_D, 'cta.py'))['CTA']

NUM = 334
SLUG = 'non-business-land-surcharge-2028'
CAT = '양도소득세·법인세'
DATE = '2026-12-25'
TITLE = '농사 안 짓는 땅·놀리는 땅, 2028년부터 세금이 더 무거워집니다 — 비사업용 토지 개인은 기본세율에 +20%p(지금 +10%p)·장기보유특별공제 배제, 법인은 추가 법인세 20%(지금 10%), 2027년 말까지 판 땅은 종전대로'
DESC = '2026년 12월 22일 공포된 개정 소득세법(법률 제22151호)·법인세법(법률 제22148호)으로 2028년 1월 1일 이후 양도하는 비사업용 토지는 개인의 경우 양도소득세율이 기본세율+10%p(16~55%)에서 기본세율+20%p(26~65%)로 오르고 장기보유특별공제가 배제되며, 법인의 경우 토지등 양도소득에 대한 추가 법인세가 10%에서 20%로 오릅니다(미등기 40%는 같음). 2027년 12월 31일까지 양도분은 종전 규정을 적용합니다. 2026-12-25 공포 법령 기준.'
OGDESC = '소득세법 제95조④·제104조①8호, 법인세법 제55조의2①3호(2028.1.1. 시행)'
TAGS = ['양도소득세', '법인세', '비사업용토지', '토지등양도소득', '2027세법개정', '부산세무사']
ALTS = ['비사업용 토지 2028 개정 (표지)', '비사업용 토지 2028 개정 (상담 질문)', '비사업용 토지 2028 개정 (바뀌는 것)', '비사업용 토지 2028 개정 (O·X 퀴즈)', '비사업용 토지 2028 개정 (계산 예시)', '비사업용 토지 2028 개정 (챙길 것)', '비사업용 토지 2028 개정 (상담 안내)']

BODY = """<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
직접 농사를 짓지 않는 농지, 건물 없이 놀리는 나대지, 사업에 쓰지 않는 임야처럼 세법이 정한 기간 동안 사업에 쓰지 않은 땅을 <b>비사업용 토지</b>라고 합니다(판정 기준은 <a href="/column/29-non-business-land.html">칼럼 29</a>). 지금도 일반 땅보다 세금이 무거운데, <b>2026년 12월 22일 공포된 개정 소득세법·법인세법</b>으로 <b>2028년 1월 1일 이후 양도분</b>부터는 한층 더 무거워집니다. 처분을 생각하고 계신 땅이 있다면 <b>2027년 안에 파는 것과 그 뒤에 파는 것</b>을 꼭 비교해 보셔야 합니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li><b>개인</b>: 비사업용 토지 양도세율이 기본세율 <b>+10%p(16~55%)</b> → <b>+20%p(26~65%)</b>.</li><li><b>개인</b>: 지금은 받는 <b>장기보유특별공제(최대 30%)</b>를 2028년부터는 <b>받을 수 없습니다</b>.</li><li><b>법인</b>: 비사업용 토지 양도 시 일반 법인세에 더하는 <b>추가 법인세 10% → 20%</b>(미등기 40%는 그대로). 모두 <b>2028년 1월 1일 이후 양도분</b>부터, 그 전 양도분은 종전대로.</li></ol>
<div class="small" style="margin-top:8px">(소득세법 제95조④3호·제104조①8호, 법률 제22151호 부칙 제1조제1호·제11조·제23조 / 법인세법 제55조의2①3호, 법률 제22148호 부칙 제1조·제8조 / 2026-12-25 공포 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"시골에 아버지께 물려받은 논이 있는데, 농사는 안 짓고 있어요. 언제 파는 게 나을까요?"</div>

<h2>1. 무엇이 바뀌나요</h2>
<div class="tbl"><table>
<tr><th>구분</th><th>2027년 12월 31일까지 양도</th><th>2028년 1월 1일 이후 양도</th></tr>
<tr><td>개인 세율</td><td>기본세율 + 10%p (16% ~ 55%)</td><td><b>기본세율 + 20%p (26% ~ 65%)</b></td></tr>
<tr><td>개인 장기보유특별공제</td><td>보유 3년 6% ~ 15년 30%</td><td><b>적용 안 됨</b></td></tr>
<tr><td>법인 추가 법인세</td><td>토지등 양도소득 × 10%</td><td><b>토지등 양도소득 × 20%</b></td></tr>
<tr><td>미등기 (법인)</td><td>40%</td><td>40% (같음)</td></tr>
</table></div>
<p class="small">※ 개인 세율표(새 제104조①8호): 과세표준 1,400만 원 이하 26%, 5,000만 원 이하 35%, 8,800만 원 이하 44%, 1억 5천만 원 이하 55%, 3억 원 이하 58%, 5억 원 이하 60%, 10억 원 이하 62%, 10억 원 초과 65%(누진공제 방식). 지방소득세는 별도입니다. 법인은 일반 법인세(제55조)에 추가 법인세를 더해 냅니다(<a href="/column/118-corporate-land-gain-surcharge.html">칼럼 118</a>).</p>

<h2>2. 계산 예시 (가상 사례 — 개인)</h2>
<p>개인이 <b>10년 보유</b>한 비사업용 토지(등기)를 팔아 양도차익 <b>3억 원</b>이 생겼다고 가정합니다(그해 다른 양도 없음).</p>
<div class="tbl"><table>
<tr><th>구분</th><th>2027년 양도</th><th>2028년 양도</th></tr>
<tr><td>장기보유특별공제</td><td>20% (6,000만 원)</td><td>없음</td></tr>
<tr><td>양도소득금액</td><td>2억 4,000만 원</td><td>3억 원</td></tr>
<tr><td>기본공제</td><td>250만 원</td><td>250만 원</td></tr>
<tr><td>과세표준</td><td>2억 3,750만 원</td><td>2억 9,750만 원</td></tr>
<tr><td>세율</td><td>기본세율 + 10%p</td><td>기본세율 + 20%p</td></tr>
<tr><td>산출세액</td><td><b>9,406만 원</b></td><td><b>1억 5,261만 원</b></td></tr>
<tr><td>지방소득세 포함</td><td>약 1억 347만 원</td><td>약 1억 6,787만 원</td></tr>
</table></div>
<p class="small">※ python으로 계산·검산한 가상 사례입니다. 실제로는 필요경비, 지정지역 추가 세율 등에 따라 달라집니다.</p>
<p>같은 땅인데 <b>해만 바꿔 팔아도</b> 산출세액이 약 <b>5,855만 원</b> 늘어납니다. 법인이라면 양도소득 3억 원에 대한 추가 법인세가 <b>3,000만 원 → 6,000만 원</b>이 됩니다(일반 법인세 별도).</p>

<h2>3. 챙겨 두실 것</h2>
<ul class="check">
<li>☐ 먼저 <b>정말 비사업용 토지인지</b> 판정하세요. 직접 경작 기간, 사업 사용 기간, 상속받은 농지의 예외 등에 따라 사업용으로 볼 수도 있습니다(<a href="/column/29-non-business-land.html">칼럼 29</a>).</li>
<li>☐ 파실 계획이 있으면 <b>2027년 12월 31일까지 양도</b>와 그 뒤 양도의 세금을 비교하세요. 양도일은 원칙적으로 <b>잔금 청산일</b>입니다(등기 접수일이 먼저면 그날).</li>
<li>☐ 농지 대토·수용 등 다른 감면을 받을 수 있는지도 함께 검토하세요(<a href="/column/26-farmland-8year-exemption.html">칼럼 26</a>).</li>
<li>☐ 법인이 가진 땅은 사업연도 단위로 법인세 신고 때 추가 법인세를 계산합니다.</li>
</ul>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>토지 등기부등본·토지이용계획확인서</td><td>취득일·지목·용도지역</td></tr>
<tr><td>농지원부(농업경영체 등록)·경작 증빙</td><td>사업용 기간 판정</td></tr>
<tr><td>취득 계약서·상속 신고서</td><td>취득가액</td></tr>
</table></div>
""" + _CTA

BASIS = '2026.12.25 공포 법령 기준'
def HD(): return '<div class="ver">2026 Ver.</div><div class="brand"><img src="mark.png">세무법인 인성</div>'
def FT(n, basis=True, law=''): return (f'<div class="basis">{law + " · " if law else ""}{BASIS}</div>' if basis else '') + f'<div class="pg">{n} / 7</div>'

CARDS = [
f"""<div class="c bg-forest">{HD()}
<div class="bokeh" style="left:90px;top:220px;width:120px;height:120px;background:#d9ffb0;opacity:.3"></div>
<div class="bokeh" style="left:860px;top:260px;width:90px;height:90px;background:#ffffff;opacity:.25"></div>
<div class="cv-glow"></div>
<img class="ch" src="ch/wow-doc.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">놀리는 땅, 2028년부터</div><div class="t">비사업용 토지<br>세금 더 무거워져요</div><div class="series">세법 개정 series 6편</div></div>
{FT(1, False)}</div>""",
f"""<div class="c dk bg-cream">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#a0522d">고객님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:840px"><div class="who">오○○ 님</div><div class="say">농사 안 짓는 논,<br><span class="mk">언제 파는 게</span><br>나을까요?</div></div>
<div class="bub r" style="right:60px;top:690px;width:680px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">2028년부터는<br><span class="hl">+20%p</span>예요</div></div>
<img class="ch" src="ch/smile-doc.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#a0522d">무엇이 바뀌나? →</div>
{FT(2, False)}</div>""",
f"""<div class="c bg-navy">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">2028.1.1. 양도분부터</div><div class="h1" style="margin-top:8px">바뀌는 3가지</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#2fa36b">①</div><div class="tx">개인 세율<br><span style="color:#1f8a57">+10%p → +20%p</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">장기보유특별공제<br><span style="color:#1b5fa8">배제</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">법인 추가 법인세<br><span style="color:#c0392b">10% → 20%</span></div></div>
</div>
{FT(3, True, '소득세법 제95조④·제104조①, 법인세법 제55조의2')}</div>""",
f"""<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:60px;font-weight:900;line-height:1.3;letter-spacing:-2px">2027년 12월에 잔금 받은 땅도<br>새 세율 +20%p가<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">적용된다?</span></div>
<div class="ox x" style="left:60px;top:640px"></div>
<img class="ch" src="ch/wow-none.svg" style="left:470px;top:620px;width:460px">
<div class="note" style="top:1020px">정답은 <b class="hl" style="font-weight:900">X</b>! 2027년 말까지 양도분은<br><b style="font-weight:900">종전 +10%p·장특공</b> 그대로예요.</div>
{FT(4, True, '소득세법 부칙 제23조')}</div>""",
f"""<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">10년 보유·차익 3억 원 (가상)</div><div class="h1" style="font-size:62px;margin-top:6px">산출세액</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>2027년 양도</small><b style="color:#2fa36b;font-size:54px">9,406만</b></div><div class="op">vs</div><div class="bx"><small>2028년 양도</small><b style="color:#ff5c8a;font-size:50px">1억 5,261만</b></div></div>
<div class="total" style="top:610px"><small>차이</small><b>약 5,855만 원</b><span>지방소득세 별도</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e"><b style="color:#e0463c">법인</b>은 추가 법인세<br>3,000만 → 6,000만 원</div>
{FT(5, True, '소득세법 제55조·제104조')}</div>""",
f"""<div class="c bg-night">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:34px">파시기 전</div><div class="h1" style="margin-top:8px">챙길 것</div></div>
<div class="rows" style="top:390px">
 <div class="row"><div class="ic" style="background:#2fa36b">①</div><div class="tx">비사업용 판정<br><span style="color:#1f8a57">경작·사용 기간</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">양도 시기<br><span style="color:#1b5fa8">2027년 말 잔금</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">다른 감면<br><span style="color:#c0392b">자경·대토 검토</span></div></div>
</div>
{FT(6, True, '소득세법 제104조의3')}</div>""",
CTA('땅 파실 시기,', '<span class="hl">2027년</span> 안에 검토하세요!', '2026.12.25'),
]
