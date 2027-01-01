import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]
CTA = runpy.run_path(os.path.join(_D, 'cta.py'))['CTA']

NUM = 432
SLUG = 'monthly-deposit-to-child-account-periodic-gift-valuation'
CAT = '증여세'
DATE = '2027-01-01'
TITLE = '자녀 계좌에 매달 일정액을 넣어 주신다면 — 원칙은 넣을 때마다 증여, 정기 입금 약정을 첫 입금 때 신고하면 "정기금"으로 연 3% 할인 평가할 수 있습니다'
DESC = '부모가 자녀 명의 계좌로 예금을 옮기면 옮길 때마다 증여한 것으로 보지만, 일정기간 매월 일정액을 정기적으로 대체하기로 자녀와 약정하고 그 사실을 최초 대체일부터 증여세 신고기한 안에 신고하면 상증법 시행령 제62조(유기정기금)로 평가한 가액을 최초 대체일에 증여한 것으로 보아 과세표준을 계산할 수 있습니다(국세청 서면법규과-1049, 재산세과-165). 유기정기금은 각 연도 정기금액을 연 3%로 할인한 현재가치 합계로 평가합니다(시행규칙 제19조의2③). 2027-01-01 현행 법령 기준.'
OGDESC = '상속세 및 증여세법 제65조·제68조, 시행령 제62조, 시행규칙 제19조의2③, 국세청 서면법규과-1049·재산세과-165'
TAGS = ['증여세', '자녀증여', '정기금', '적립식증여', '유기정기금', '부산세무사']
ALTS = ['자녀 계좌 정기 입금 증여 (표지)', '자녀 계좌 정기 입금 증여 (상담 질문)', '정기금 증여 O·X 퀴즈', '정기금 평가 요건 (목록)', '정기금 평가 계산 예시', '숫자로 보는 정기금 증여 (숫자 타일)', '자녀 계좌 정기 입금 증여 (상담 안내)']

BODY = """<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
새해를 맞아 "아이 이름으로 통장을 만들어 매달 조금씩 넣어 주고 싶다"는 부모님이 많으십니다. 자녀 계좌에 넣는 돈은 원칙적으로 <b>넣을 때마다 증여</b>입니다. 그런데 <b>일정기간 매달 일정액을 넣기로 약정</b>하고 <b>첫 입금 때 한 번에 신고</b>하면, 앞으로 넣을 돈 전체를 <b>연 3%로 할인한 현재가치</b>로 평가받을 수 있다는 국세청 해석이 있습니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li>부모 계좌에서 자녀 계좌로 돈을 옮기면 <b>옮길 때마다 그 금액을 증여</b>한 것으로 봅니다(서면법규과-1049).</li><li>다만 <b>일정기간 매월 일정액</b>을 정기적으로 넣기로 <b>자녀와 약정</b>하고, 그 사실을 <b>최초 입금일부터 증여세 신고기한 안에</b> 신고하면, <b>유기정기금 평가액</b>을 최초 입금일에 증여한 것으로 보아 계산할 수 있습니다.</li><li>유기정기금은 각 연도에 받을 금액을 <b>연 3%</b>로 할인한 현재가치 합계(1년분의 20배 한도)로 평가합니다.</li></ol>
<div class="small" style="margin-top:8px">(상속세 및 증여세법 제65조·제68조, 시행령 제62조1호, 시행규칙 제19조의2③ / 2027-01-01 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"초등학생 아이 이름으로 통장을 만들어 앞으로 10년 동안 매달 50만 원씩 넣어 주려고 합니다. 증여세 신고는 어떻게 하는 게 좋을까요?"</div>

<h2>1. 국세청은 이렇게 답했습니다</h2>
<div class="tbl"><table>
<tr><th>해석</th><th>내용</th></tr>
<tr><td>서면법규과-1049<br>(2014.10.2.)</td><td>부모가 증여 목적으로 부모 계좌에서 자녀 명의 자산관리계좌(랩어카운트)로 예금을 옮기면 <b>옮길 때마다 증여</b>. 다만 일정기간 매월 일정액을 정기적으로 옮기기로 자녀와 약정하고 그 사실을 <b>최초 대체일부터 증여세 신고기한 이내</b>에 신고하면 <b>시행령 제62조로 평가한 가액을 최초 대체일에 증여</b>한 것으로 보아 과세표준을 계산할 수 있음</td></tr>
<tr><td>재산세과-165<br>(2011.3.30.)</td><td>부모가 일정기간 정기금을 받을 권리를 자녀에게 증여하고 최초 지급일부터 신고기한 안에 신고하면 유기정기금 평가방법에 의한 가액을 최초 지급일에 증여한 것으로 볼 수 있음. 정기금의 증여인지 조건부 권리의 증여인지는 구체적으로 확인해 판단</td></tr>
</table></div>
<p class="small">※ 해석은 각 질의의 사실관계를 전제로 합니다. 약정 내용과 실제 입금이 다르면 정기금 증여로 인정받기 어려울 수 있으니 약정서대로 관리하세요.</p>

<h2>2. 두 방법을 비교해 보세요 (가상 사례)</h2>
<p>미성년 자녀에게 <b>매월 50만 원(연 600만 원)씩 10년</b>, 총 6,000만 원을 넣어 주는 경우입니다(그 전 10년 동안 다른 증여 없음).</p>
<div class="tbl"><table>
<tr><th>구분</th><th>입금할 때마다 증여(총액 기준)</th><th>정기금으로 첫 입금 때 신고</th></tr>
<tr><td>증여재산가액</td><td>6,000만 원(10년 합산)</td><td><b>약 5,118만 원</b>(연 600만 원을 연 3%로 10년 할인)</td></tr>
<tr><td>증여재산공제(미성년 자녀)</td><td>2,000만 원</td><td>2,000만 원</td></tr>
<tr><td>과세표준</td><td>4,000만 원</td><td>약 3,118만 원</td></tr>
<tr><td>증여세(10%, 신고세액공제 3% 후)</td><td>약 388만 원</td><td><b>약 302만 원</b></td></tr>
</table></div>
<p>정기금으로 신고하면 약 <b>86만 원</b>을 덜 내고, 무엇보다 <b>처음에 한 번</b> 신고로 정리됩니다. 입금할 때마다 나눠 증여하면 공제 범위 안에서는 세금이 없다가 합계가 공제를 넘는 시점부터 신고가 필요하고, 같은 사람에게 10년 안에 받은 증여는 합산됩니다.</p>
<p class="small">※ python으로 계산·검산한 가상 사례입니다. 각 연도 정기금액을 1~10년차로 나눠 (1.03)ⁿ으로 할인한 단순화 계산이며, 실제 신고는 지급 시기·약정 내용에 맞춰 계산합니다. 증여세율(상증법 제26조·제56조), 미성년자 증여재산공제 2,000만 원(제53조2호), 신고세액공제 3%(제69조②).</p>

<h2>3. 이런 점을 꼭 확인하세요</h2>
<ul>
<li><b>약정서</b>에 기간·매월 금액·입금일·계좌를 분명히 적고 부모·자녀(미성년이면 법정대리인)가 서명해 두세요.</li>
<li>신고기한은 <b>첫 입금일이 속하는 달의 말일부터 3개월</b>입니다. 이 안에 신고하지 않으면 정기금 평가를 적용받기 어렵습니다.</li>
<li>자녀가 그 돈으로 산 주식·펀드가 올라서 생긴 수익은 자녀의 투자 수익입니다. 다만 증여 사실을 신고해 두어야 나중에 자금출처를 설명하기 쉽습니다(<a href="/column/81-borrowed-name-account-gift.html">칼럼 81</a>).</li>
<li>예금·펀드 등 재산별 평가 방법은 <a href="/column/387-financial-assets-gift-valuation-deposit-dollar-fund.html">칼럼 387</a>, 정기금 평가 일반은 <a href="/column/213-annuity-right-valuation-inheritance-gift.html">칼럼 213</a>을 참고하세요.</li>
</ul>

<h2>4. 챙겨 두실 것</h2>
<ul class="check">
<li>☐ <b>정기 증여 약정서</b>(기간·금액·계좌)</li>
<li>☐ 자녀 명의 계좌 개설 자료, 첫 입금 내역</li>
<li>☐ 최근 10년 안에 같은 분에게 받은 증여 내역</li>
<li>☐ 첫 입금일 기준 <b>3개월 안 증여세 신고</b></li>
</ul>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>약정서 초안</td><td>정기금 증여 요건</td></tr>
<tr><td>가족 증여 내역</td><td>10년 합산·공제 잔액</td></tr>
<tr><td>입금 계획</td><td>정기금 평가액 계산</td></tr>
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
<img class="ch" src="ch/smile-piggy.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">아이 통장에 매달 50만 원</div><div class="t">매달 넣는 돈<br>한 번에 신고하기</div><div class="series">증여세 절세 series 25편</div></div>
{FT(1, False)}</div>""",
f"""<div class="c dk bg-cream">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#a0522d">고객님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:840px"><div class="who">서○○ 고객님</div><div class="say">아이 통장에 10년 동안<br>매달 50만 원 넣으려고요.<br><span class="mk">신고는 어떻게?</span></div></div>
<div class="bub r" style="right:60px;top:690px;width:680px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">약정하고 <span class="hl">첫 입금 때</span><br>정기금으로 신고!</div></div>
<img class="ch" src="ch/smile-thumb.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#a0522d">퀴즈 →</div>
{FT(2, False)}</div>""",
f"""<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:60px;font-weight:900;line-height:1.3;letter-spacing:-2px">매달 넣는 돈은<br>무조건 넣을 때마다<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">따로 증여?</span></div>
<div class="ox x" style="left:60px;top:640px"></div>
<img class="ch" src="ch/wow-none.svg" style="left:470px;top:620px;width:460px">
<div class="note" style="top:1020px">정답은 <b class="hl" style="font-weight:900">X</b>! 약정 후 첫 입금 때 신고하면<br><b style="font-weight:900">정기금으로 한 번에 평가</b> 가능</div>
{FT(3, True, '국세청 서면법규과-1049')}</div>""",
f"""<div class="c bg-navy">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">정기금 평가를 받으려면</div><div class="h1" style="margin-top:8px">3가지 요건</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#3d8bff">①</div><div class="tx">기간·매월 금액<br><span style="color:#1b5fa8">약정서 작성</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">②</div><div class="tx">첫 입금일부터<br><span style="color:#1f8a57">3개월 안 신고</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">약정대로<br><span style="color:#c0392b">매달 입금</span></div></div>
</div>
{FT(4, True, '상증법 제68조, 국세청 재산세과-165')}</div>""",
f"""<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">월 50만 원 × 10년, 미성년 자녀 (가상)</div><div class="h1" style="font-size:62px;margin-top:6px">얼마로 평가?</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>넣을 총액</small><b style="font-size:54px">6,000만</b></div><div class="op">→</div><div class="bx"><small>정기금 평가</small><b style="font-size:54px">5,118만</b></div></div>
<div class="total" style="top:610px"><small>증여세</small><b>388만 → 302만 원</b><span>공제 2,000만·신고세액공제 3% 반영</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e">연 3%로 할인한<br><b style="color:#e0463c">현재가치 합계</b></div>
{FT(5, True, '상증법 시행령 제62조1호, 시행규칙 제19조의2③')}</div>""",
f"""<div class="c bg-sunset">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:34px">숫자로 기억하세요</div><div class="h1" style="margin-top:8px">정기금 증여</div></div>
<div class="tiles" style="top:390px">
 <div class="tile t-blue"><div class="who">할인율</div><div class="amt" style="font-size:54px">연 3%</div></div>
 <div class="tile t-green"><div class="who">신고기한</div><div class="amt" style="font-size:54px">3개월</div></div>
 <div class="tile t-red"><div class="who">평가 한도</div><div class="amt" style="font-size:54px">1년분×20</div></div>
 <div class="tile t-green"><div class="who">미성년 공제</div><div class="amt" style="font-size:54px">2,000만</div></div>
</div>
<div class="abs" style="left:60px;right:60px;top:1060px;font-size:32px;font-weight:800;color:#fff">성년 자녀는 공제 5,000만 원(10년)</div>
{FT(6, True, '상증법 제53조, 시행령 제62조')}</div>""",
CTA('자녀 통장에 매달 넣어 주신다면,', '<span class="hl">첫 입금 때</span> 신고하세요!', '2027.01.01').replace('2026 Ver.', '2027 Ver.'),
]
