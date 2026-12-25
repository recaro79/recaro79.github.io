import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]
CTA = runpy.run_path(os.path.join(_D, 'cta.py'))['CTA']

NUM = 377
SLUG = 'corporate-dividend-received-exclusion'
CAT = '법인세'
DATE = '2026-12-25'
TITLE = '가족법인이 다른 회사에서 배당을 받으셨다면 — 지분 50% 이상이면 배당금 100%, 20~50%는 80%, 20% 미만은 30%를 법인세 익금에서 빼 드립니다(수입배당금 익금불산입), 3개월 보유·차입금 이자 차감 규칙'
DESC = '법인세법 제18조의2에 따라 내국법인이 출자한 다른 내국법인(피출자법인)에서 받은 배당금은 출자비율에 따라 50% 이상 100%, 20% 이상 50% 미만 80%, 20% 미만 30%를 익금에 넣지 않습니다. 출자비율은 배당기준일 현재 3개월 이상 계속 보유한 주식으로 계산하고, 배당기준일 전 3개월 안에 산 주식의 배당은 제외됩니다. 법인에 차입금 이자가 있으면 이자 × (해당 주식 장부가액 적수 ÷ 자산총액 적수) × 익금불산입률만큼 줄어듭니다(시행령 제17조의2). 2026-12-25 현행 법령 기준.'
OGDESC = '법인세법 제18조의2, 같은 법 시행령 제17조의2, 법인세법 제55조'
TAGS = ['수입배당금', '익금불산입', '가족법인', '지주회사', '법인세', '부산세무사']
ALTS = ['수입배당금 익금불산입 (표지)', '수입배당금 익금불산입 (상담 질문)', '수입배당금 익금불산입 (지분별 비율)', '수입배당금 익금불산입 (O·X 퀴즈)', '수입배당금 익금불산입 (계산 예시)', '수입배당금 익금불산입 (안 되는 배당)', '수입배당금 익금불산입 (상담 안내)']

BODY = """<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
가족법인이나 투자용 법인이 <b>다른 회사 주식을 갖고 있다가 배당을 받는 경우</b>가 많아졌습니다. 이 배당금은 이미 그 회사가 법인세를 낸 이익에서 나온 돈이라, 받는 법인에서 다시 법인세를 그대로 매기면 <b>같은 이익에 두 번 세금</b>이 붙게 됩니다. 그래서 법인세법은 <b>수입배당금 익금불산입</b> 제도로 받은 배당의 일부 또는 전부를 법인 소득에서 빼 줍니다. 얼마나 빼 주는지는 <b>갖고 있는 지분 비율</b>에 따라 달라집니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li>다른 내국법인에서 받은 배당금은 출자비율이 <b>50% 이상이면 100%</b>, <b>20% 이상 50% 미만이면 80%</b>, <b>20% 미만이면 30%</b>를 익금에 넣지 않습니다.</li><li>출자비율은 <b>배당기준일 현재 3개월 이상 계속 보유한 주식</b>으로 따지고, <b>배당기준일 전 3개월 안에 산 주식</b>에서 나온 배당은 혜택이 없습니다.</li><li>법인에 <b>차입금 이자</b>가 있으면 그 이자 중 주식 몫만큼 익금불산입액이 줄어들고, 법인세 신고 때 <b>수입배당금액명세서</b>를 함께 내야 합니다.</li></ol>
<div class="small" style="margin-top:8px">(법인세법 제18조의2, 같은 법 시행령 제17조의2 / 2026-12-25 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"제가 대표로 있는 가족법인이 거래처 회사 지분 30%를 갖고 있는데, 올해 배당을 1억 원 받았습니다. 법인세를 1억 원 전부에 대해 내야 하나요?"</div>

<h2>1. 지분 비율별로 빼 주는 비율</h2>
<div class="tbl"><table>
<tr><th>피출자법인에 대한 출자비율</th><th>익금불산입률</th><th>배당 1억 원 중 익금에서 빼는 금액</th></tr>
<tr><td>50% 이상</td><td><b>100%</b></td><td>1억 원</td></tr>
<tr><td>20% 이상 50% 미만</td><td><b>80%</b></td><td>8,000만 원</td></tr>
<tr><td>20% 미만</td><td><b>30%</b></td><td>3,000만 원</td></tr>
</table></div>
<p class="small">※ 법인세법 제18조의2제1항제1호의 표입니다. 피출자법인별로 각각 계산해 합칩니다. 고유목적사업준비금을 손금에 넣는 비영리법인은 이 제도를 쓰지 않습니다. 외국 자회사에서 받는 배당은 별도 조문(제18조의4)이 적용됩니다.</p>

<h2>2. 지분은 "3개월"을 기준으로 봅니다</h2>
<ul>
<li><b>출자비율</b>은 피출자법인의 <b>배당기준일 현재 3개월 이상 계속 보유하고 있는 주식</b>으로 계산합니다. 같은 종목 일부를 팔았다면 <b>먼저 산 주식을 먼저 판 것</b>으로 봅니다(시행령 제17조의2①).</li>
<li><b>배당기준일 전 3개월 이내에 취득한 주식</b>에서 나온 배당은 익금불산입을 적용하지 않습니다(법 제18조의2②1호).</li>
<li>그래서 배당 직전에 지분을 늘려 비율 구간을 올리는 방식은 효과가 없습니다. 지분을 늘릴 계획이라면 <b>배당기준일보다 3개월 이상 앞서</b> 정리해 두셔야 합니다.</li>
</ul>

<h2>3. 차입금 이자가 있으면 이만큼 줄어듭니다</h2>
<p>빌린 돈으로 주식을 사 두고 이자는 비용으로, 배당은 비과세로 처리하면 이중 혜택이 되기 때문에, 법인이 그해 낸 <b>차입금 이자 중 주식 몫</b>은 익금불산입액에서 뺍니다.</p>
<div class="tbl"><table>
<tr><th>차감금액 계산식(피출자법인별)</th></tr>
<tr><td><b>차입금 이자 × (그 회사 주식 장부가액 적수 ÷ 사업연도 말 재무상태표 자산총액 적수) × 익금불산입률</b></td></tr>
</table></div>
<p class="small">※ 적수는 일별 잔액의 합계입니다. 시행령 제55조에 따라 이미 손금불산입된 금액은 차입금 이자에서 뺍니다(시행령 제17조의2②·③). 차감 후 금액이 0보다 작으면 0으로 봅니다.</p>

<h2>4. 계산 예시 (가상 사례)</h2>
<p>가족법인이 받은 배당금 <b>1억 원</b>, 그 밖의 소득과 합쳐도 법인세 과세표준이 <b>2억 원 이하 구간(세율 10%)</b>에 머문다고 가정하면,</p>
<div class="tbl"><table>
<tr><th>경우</th><th>익금불산입</th><th>과세되는 배당</th><th>늘어나는 법인세</th></tr>
<tr><td>제도가 없다고 가정</td><td>0원</td><td>1억 원</td><td>1,000만 원</td></tr>
<tr><td>지분 60% (차입금 없음)</td><td>1억 원</td><td>0원</td><td><b>0원</b></td></tr>
<tr><td>지분 30% (차입금 없음)</td><td>8,000만 원</td><td>2,000만 원</td><td><b>200만 원</b></td></tr>
<tr><td>지분 10% (차입금 없음)</td><td>3,000만 원</td><td>7,000만 원</td><td><b>700만 원</b></td></tr>
<tr><td>지분 60%, 차입금 이자 2,000만 원, 주식 적수 비율 40%</td><td>1억 − (2,000만 × 40% × 100%) = 9,200만 원</td><td>800만 원</td><td><b>80만 원</b></td></tr>
</table></div>
<p class="small">※ python으로 계산·검산한 가상 사례입니다. 법인세율은 2026년 1월 1일 이후 시작하는 사업연도 기준 과세표준 2억 원 이하 10%(법인세법 제55조①)로 보았고, 지방소득세(법인세의 10% 수준)는 따로 붙습니다. 실제로는 다른 소득·결손금·감면, 소규모 임대 법인 세율 등에 따라 달라집니다.</p>

<h2>5. 이런 배당은 혜택이 없습니다</h2>
<div class="tbl"><table>
<tr><th>제외되는 수입배당금(법 제18조의2②)</th><th>쉽게 말하면</th></tr>
<tr><td>배당기준일 전 3개월 이내 취득 주식의 배당</td><td>배당 직전에 산 주식</td></tr>
<tr><td>배당을 소득공제받는 법인(법인세법 제51조의2, 조특법 제104조의31)에서 받은 배당</td><td>유동화전문회사·투자회사·프로젝트금융투자회사 등 배당할 때 이미 법인세를 안 낸 곳</td></tr>
<tr><td>법인세를 100% 감면받는 사업연도의 일부 감면 법인(조특법 제63조의2·제121조의8·제121조의9) 및 동업기업과세특례 법인에서 받은 배당</td><td>그 회사가 법인세를 내지 않은 이익</td></tr>
<tr><td>법인과세 신탁재산에서 소득공제받은 배당</td><td>신탁 단계에서 법인세가 빠진 배당</td></tr>
<tr><td>재평가적립금(법 위반 감액분)·일부 자본준비금 감액으로 받은 금액, 감자 시 취득가액 초과액 등</td><td>피출자법인 소득에 법인세가 매겨지지 않은 돈</td></tr>
</table></div>

<h2>6. 챙겨 두실 것</h2>
<ul class="check">
<li>☐ 피출자법인별 <b>지분 비율과 취득일</b>을 정리해 두세요(배당기준일 기준 3개월 계산).</li>
<li>☐ 지분을 늘리시려면 <b>배당기준일보다 3개월 이상 먼저</b> 취득하셔야 합니다.</li>
<li>☐ 법인에 <b>차입금</b>이 있으면 주식 장부가액·자산총액의 적수를 계산해 차감액을 확인하세요.</li>
<li>☐ 법인세 신고 때 <b>수입배당금액명세서(별지 제16호의2서식)</b>를 꼭 첨부하세요(시행령 제17조의2⑥).</li>
<li>☐ 대표님 개인이 배당을 받는 경우는 이 제도가 아니라 종합소득세 배당소득 과세가 적용됩니다(<a href="/column/60-financial-income-comprehensive-tax.html">칼럼 60 금융소득 종합과세</a> 참고).</li>
</ul>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>주주명부·주식 취득 계약서</td><td>지분 비율, 취득일(3개월 판단)</td></tr>
<tr><td>배당결의서·배당금 입금 내역</td><td>배당기준일, 배당금액</td></tr>
<tr><td>재무상태표·차입금 명세(이자 내역)</td><td>차입금 이자 차감 계산</td></tr>
<tr><td>피출자법인의 감면 여부</td><td>제외 대상 배당인지 확인</td></tr>
</table></div>
""" + _CTA

BASIS = '2026.12.25 현행 법령 기준'
def HD(): return '<div class="ver">2026 Ver.</div><div class="brand"><img src="mark.png">세무법인 인성</div>'
def FT(n, basis=True, law=''): return (f'<div class="basis">{law + " · " if law else ""}{BASIS}</div>' if basis else '') + f'<div class="pg">{n} / 7</div>'

CARDS = [
f"""<div class="c bg-navy">{HD()}
<div class="bokeh" style="left:90px;top:220px;width:120px;height:120px;background:#ffe3b0;opacity:.25"></div>
<div class="bokeh" style="left:860px;top:260px;width:90px;height:90px;background:#bfe3ff;opacity:.3"></div>
<div class="cv-glow"></div>
<img class="ch" src="ch/smile-piggy.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">법인이 받은 배당금</div><div class="t">지분 50% 이상이면<br>100% 익금 제외</div><div class="series">법인세 절세 series 23편</div></div>
{FT(1, False)}</div>""",
f"""<div class="c dk bg-cream">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#a0522d">대표님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:840px"><div class="who">정○○ 대표님</div><div class="say">가족법인이 지분 30% 회사에서<br>배당 1억 원을 받았어요.<br><span class="mk">전부 법인세 내나요?</span></div></div>
<div class="bub r" style="right:60px;top:690px;width:680px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px"><span class="hl">8,000만 원</span>은<br>익금에서 빠집니다</div></div>
<img class="ch" src="ch/smile-thumb.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#a0522d">비율 보기 →</div>
{FT(2, False)}</div>""",
f"""<div class="c bg-night">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">피출자법인 지분 비율별</div><div class="h1" style="margin-top:8px">익금불산입률</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#2fa36b">50</div><div class="tx">50% 이상<br><span style="color:#1f8a57">배당의 100%</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">20</div><div class="tx">20% 이상 50% 미만<br><span style="color:#1b5fa8">배당의 80%</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">↓</div><div class="tx">20% 미만<br><span style="color:#c0392b">배당의 30%</span></div></div>
</div>
{FT(3, True, '법인세법 제18조의2①')}</div>""",
f"""<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:60px;font-weight:900;line-height:1.3;letter-spacing:-2px">배당기준일 한 달 전에<br>지분을 50%로 늘리면<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">100% 적용된다?</span></div>
<div class="ox x" style="left:60px;top:640px"></div>
<img class="ch" src="ch/wow-none.svg" style="left:470px;top:620px;width:460px">
<div class="note" style="top:1020px">정답은 <b class="hl" style="font-weight:900">X</b>! 배당기준일 현재<br><b style="font-weight:900">3개월 이상 보유한 주식</b>만 셉니다.</div>
{FT(4, True, '법 제18조의2②1호, 시행령 제17조의2①')}</div>""",
f"""<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">배당 1억 원 · 세율 10% 구간 (가상)</div><div class="h1" style="font-size:62px;margin-top:6px">늘어나는 법인세</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>지분 30%</small><b style="color:#2fa36b;font-size:54px">200만</b></div><div class="op">vs</div><div class="bx"><small>지분 10%</small><b style="color:#e0463c;font-size:54px">700만</b></div></div>
<div class="total" style="top:610px"><small>지분 60%·차입금 없음</small><b>법인세 0원</b><span>제도가 없으면 1,000만 원</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e">차입금 이자가 있으면<br><b style="color:#e0463c">주식 몫만큼 줄어요</b></div>
{FT(5, True, '법인세법 제18조의2·제55조')}</div>""",
f"""<div class="c bg-sunset">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:34px">이런 배당은</div><div class="h1" style="margin-top:8px">혜택이 없어요</div></div>
<div class="rows" style="top:390px">
 <div class="row"><div class="ic" style="background:#e0463c">①</div><div class="tx">배당기준일 전<br><span style="color:#c0392b">3개월 안에 산 주식</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">배당을 소득공제받는<br><span style="color:#1b5fa8">유동화·투자회사 등</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">③</div><div class="tx">법인세 100% 감면받는<br><span style="color:#1f8a57">일부 감면 법인</span></div></div>
</div>
{FT(6, True, '법인세법 제18조의2②')}</div>""",
CTA('법인 배당 받으셨다면,', '<span class="hl">지분·보유기간</span> 확인!', '2026.12.25'),
]
