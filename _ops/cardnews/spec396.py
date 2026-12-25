import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]
CTA = runpy.run_path(os.path.join(_D, 'cta.py'))['CTA']

NUM = 396
SLUG = 'unemployment-parental-leave-benefits-tax-free'
CAT = '종합소득세'
DATE = '2026-12-25'
TITLE = '실업급여·육아휴직급여·출산전후휴가급여는 세금이 없습니다 — 고용보험 급여와 산재보상은 비과세, 연말정산 총급여에도 안 들어가고 이 급여만 받은 배우자는 기본공제 대상이 될 수 있습니다'
DESC = '소득세법 제12조제3호마목에 따라 고용보험법에 따른 실업급여, 육아휴직 급여, 육아기 근로시간 단축 급여, 출산전후휴가 급여 등과 공무원 등의 육아휴직수당은 비과세이고, 같은 호 다목에 따라 산업재해보상보험법상 요양·휴업·장해·유족급여 등도 비과세입니다. 비과세소득은 소득금액에 포함되지 않으므로, 이 급여만 받은 배우자·가족은 기본공제 소득요건(연 소득금액 100만 원 이하, 2027년 귀속부터 300만 원 이하)을 판단할 때 빠집니다. 2026-12-25 현행 법령 기준.'
OGDESC = '소득세법 제12조제3호다목·마목, 제50조'
TAGS = ['실업급여', '육아휴직급여', '출산휴가', '비과세소득', '연말정산', '부산세무사']
ALTS = ['고용보험 급여 비과세 (표지)', '고용보험 급여 비과세 (상담 질문)', '고용보험 급여 비과세 (비과세 급여)', '고용보험 급여 비과세 (O·X 퀴즈)', '고용보험 급여 비과세 (공제 예시)', '고용보험 급여 비과세 (주의할 점)', '고용보험 급여 비과세 (상담 안내)']

BODY = """<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
연말정산 시즌이 다가오면 "아내가 올해 육아휴직급여를 받았는데 소득이 있는 거라 공제가 안 되나요?", "실업급여도 종합소득세 신고를 해야 하나요?" 같은 질문을 많이 받습니다. <b>고용보험에서 받는 실업급여·육아휴직급여·출산전후휴가급여</b>와 <b>산재보상 급여</b>는 세법상 <b>비과세</b>입니다. 그래서 세금도 없고, 가족 공제를 판단할 때도 소득으로 보지 않습니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li>고용보험법에 따른 <b>실업급여, 육아휴직 급여, 육아기 근로시간 단축 급여, 출산전후휴가 급여 등</b>은 <b>비과세</b>입니다. 공무원·사립학교 교직원 등의 <b>육아휴직수당</b>도 마찬가지입니다.</li><li>산재보험의 <b>요양·휴업·장해·간병·유족급여·장의비</b> 등과 업무상 부상·질병·사망 관련 배상·보상·위자료 성격의 급여도 비과세입니다.</li><li>비과세 급여는 소득금액에 들어가지 않으므로, 이 급여만 받은 배우자·가족은 <b>기본공제 소득요건</b>(연 100만 원 이하, 2027년 귀속부터 300만 원 이하)을 판단할 때 빠집니다.</li></ol>
<div class="small" style="margin-top:8px">(소득세법 제12조제3호다목·마목, 제50조 / 2026-12-25 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"아내가 올해 1월부터 1년 동안 육아휴직 중이라 회사 급여는 없고 고용보험 육아휴직급여만 받았습니다. 제 연말정산에서 아내를 기본공제로 넣을 수 있을까요?"</div>

<h2>1. 세금이 없는 급여들</h2>
<div class="tbl"><table>
<tr><th>급여</th><th>비과세 여부</th><th>근거</th></tr>
<tr><td>고용보험 <b>실업급여</b></td><td>비과세</td><td>소득세법 제12조3호마목</td></tr>
<tr><td>고용보험 <b>육아휴직 급여</b>, 육아기 근로시간 단축 급여</td><td>비과세</td><td>같은 목</td></tr>
<tr><td>고용보험 <b>출산전후휴가 급여 등</b></td><td>비과세</td><td>같은 목</td></tr>
<tr><td>공무원·사립학교 교직원 등의 <b>육아휴직수당</b></td><td>비과세</td><td>같은 목</td></tr>
<tr><td>산재보험 요양·휴업·장해·간병·유족급여·장의비, 업무상 재해 관련 배상·보상·위자료</td><td>비과세</td><td>소득세법 제12조3호다목</td></tr>
</table></div>
<p class="small">※ 휴직 기간에 <b>회사가 따로 지급하는 급여</b>는 위 비과세 목록에 해당하지 않으면 일반 근로소득으로 과세됩니다. 회사가 주는 출산지원금 비과세는 <a href="/column/188-employee-childbirth-support-tax-free.html">칼럼 188</a>을 보세요.</p>

<h2>2. 배우자 기본공제, 이렇게 판단합니다 (가상 사례)</h2>
<div class="tbl"><table>
<tr><th>구분</th><th>내용</th></tr>
<tr><td>배우자의 올해 소득</td><td>고용보험 육아휴직급여만 수령(회사 급여 없음)</td></tr>
<tr><td>소득금액에 포함?</td><td>비과세이므로 <b>포함 안 됨</b> → 소득금액 0원</td></tr>
<tr><td>기본공제 소득요건(연 100만 원 이하)</td><td><b>충족</b> → 배우자 기본공제 <b>150만 원</b> 가능</td></tr>
<tr><td>절세 효과(남편 과세표준이 15% 구간이라면)</td><td>150만 × 15% = <b>22만 5천 원</b>(지방소득세 별도)</td></tr>
</table></div>
<p class="small">※ python으로 계산·검산한 가상 사례입니다. 같은 해 1~2월에 회사 급여를 받았다면, 그 근로소득의 <b>총급여액이 500만 원 이하</b>인지 등 소득요건을 함께 따져야 합니다(<a href="/column/153-dual-income-dependent-deduction.html">칼럼 153</a>). 2027년 귀속부터는 소득요건이 300만 원(근로소득만 있으면 총급여 750만 원)으로 넓어집니다(<a href="/column/329-dependent-income-limit-3m-2027.html">칼럼 329</a>).</p>

<h2>3. 주의할 점</h2>
<ul>
<li>실업급여·육아휴직급여만 받으셨다면 이 급여 때문에 <b>종합소득세 신고를 할 필요는 없습니다</b>(다른 소득이 있으면 그 소득은 신고).</li>
<li>회사 연말정산 때 휴직자 본인은 <b>회사에서 받은 급여분</b>만 정산 대상입니다. 비과세 급여는 원천징수영수증 총급여에 들어가지 않습니다.</li>
<li>실업급여를 받는 기간에 <b>일용직·아르바이트 소득</b>이 생기면 그 소득은 과세 대상이니 따로 확인하세요(<a href="/column/240-daily-worker-withholding-tax.html">칼럼 240</a>).</li>
</ul>

<h2>4. 챙겨 두실 것</h2>
<ul class="check">
<li>☐ 고용보험 <b>수급 내역(고용24 등)</b>을 출력해 두세요.</li>
<li>☐ 같은 해 <b>회사 급여·다른 소득</b>이 있었는지 확인하세요.</li>
<li>☐ 연말정산 때 배우자를 <b>기본공제 대상자</b>로 올리기 전에 소득요건을 확인하세요.</li>
<li>☐ 연말정산 전체 점검은 <a href="/column/256-year-end-tax-checklist-2026.html">칼럼 256</a>을 보세요.</li>
</ul>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>고용보험·산재보험 급여 지급 내역</td><td>비과세 급여 확인</td></tr>
<tr><td>가족의 근로소득 원천징수영수증</td><td>총급여·소득요건</td></tr>
<tr><td>가족관계증명서</td><td>기본공제 대상자</td></tr>
</table></div>
""" + _CTA

BASIS = '2026.12.25 현행 법령 기준'
def HD(): return '<div class="ver">2026 Ver.</div><div class="brand"><img src="mark.png">세무법인 인성</div>'
def FT(n, basis=True, law=''): return (f'<div class="basis">{law + " · " if law else ""}{BASIS}</div>' if basis else '') + f'<div class="pg">{n} / 7</div>'

CARDS = [
f"""<div class="c bg-night">{HD()}
<div class="bokeh" style="left:90px;top:220px;width:120px;height:120px;background:#ffe3b0;opacity:.25"></div>
<div class="bokeh" style="left:860px;top:260px;width:90px;height:90px;background:#bfe3ff;opacity:.3"></div>
<div class="cv-glow"></div>
<img class="ch" src="ch/smile-thumb.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">실업급여·육아휴직급여</div><div class="t">세금이<br>없습니다</div><div class="series">종합소득세 절세 series 50편</div></div>
{FT(1, False)}</div>""",
f"""<div class="c dk bg-cream">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#a0522d">고객님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:840px"><div class="who">유○○ 고객님</div><div class="say">아내가 육아휴직급여만<br>받았어요.<br><span class="mk">기본공제 되나요?</span></div></div>
<div class="bub r" style="right:60px;top:690px;width:680px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">비과세라<br><span class="hl">소득이 0원</span>이에요</div></div>
<img class="ch" src="ch/wink-thumb.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#a0522d">비과세 급여 →</div>
{FT(2, False)}</div>""",
f"""<div class="c bg-navy">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">고용보험·산재보험</div><div class="h1" style="margin-top:8px">비과세 급여</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#3d8bff">①</div><div class="tx">실업급여<br><span style="color:#1b5fa8">비과세</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">②</div><div class="tx">육아휴직·출산전후<br><span style="color:#1f8a57">휴가 급여 비과세</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">산재 요양·휴업·<br><span style="color:#c0392b">유족급여 비과세</span></div></div>
</div>
{FT(3, True, '소득세법 제12조3호다목·마목')}</div>""",
f"""<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:60px;font-weight:900;line-height:1.3;letter-spacing:-2px">실업급여를 받으면<br>5월에 종합소득세<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">신고해야 한다?</span></div>
<div class="ox x" style="left:60px;top:640px"></div>
<img class="ch" src="ch/wow-none.svg" style="left:470px;top:620px;width:460px">
<div class="note" style="top:1020px">정답은 <b class="hl" style="font-weight:900">X</b>! 실업급여는 비과세라<br><b style="font-weight:900">신고 대상 소득이 아니에요.</b></div>
{FT(4, True, '소득세법 제12조3호마목')}</div>""",
f"""<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">배우자가 육아휴직급여만 받은 해 (가상)</div><div class="h1" style="font-size:62px;margin-top:6px">기본공제</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>배우자 소득금액</small><b style="font-size:54px">0원</b></div><div class="op">→</div><div class="bx"><small>기본공제</small><b style="color:#2fa36b;font-size:54px">150만</b></div></div>
<div class="total" style="top:610px"><small>15% 구간이라면 절세</small><b>22만 5천 원</b><span>지방소득세 별도</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e">같은 해 회사 급여가 있으면<br><b style="color:#e0463c">총급여 500만 원 이하 확인</b></div>
{FT(5, True, '소득세법 제50조①')}</div>""",
f"""<div class="c bg-sunset">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:34px">함께 확인하세요</div><div class="h1" style="margin-top:8px">알아 둘 점</div></div>
<div class="rows" style="top:390px">
 <div class="row"><div class="ic" style="background:#3d8bff">①</div><div class="tx">휴직 중 회사가<br><span style="color:#1b5fa8">따로 주는 급여</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">②</div><div class="tx">수급 중<br><span style="color:#1f8a57">일용직·알바 소득</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">2027년부터 소득요건<br><span style="color:#c0392b">300만 원으로 완화</span></div></div>
</div>
<div class="abs" style="left:60px;right:60px;top:1060px;font-size:34px;font-weight:800;color:#fff">고용보험 수급 내역을 출력해 두세요!</div>
{FT(6, True, '소득세법 제12조·제50조')}</div>""",
CTA('휴직·실직 중이시라면,', '<span class="hl">비과세</span> 확인하세요!', '2026.12.25'),
]
