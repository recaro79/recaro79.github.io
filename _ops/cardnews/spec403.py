import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]
CTA = runpy.run_path(os.path.join(_D, 'cta.py'))['CTA']

NUM = 403
SLUG = 'late-filing-penalty-reduction-one-week-2027'
CAT = '세무조사·기타'
DATE = '2026-12-25'
TITLE = '세금 신고기한을 놓치셨다면 1주일 안에 — 2027년부터 기한 후 신고를 1주일 안에 하면 무신고가산세 75% 감면(1개월 안 50%, 3개월 안 30%, 6개월 안 20%)'
DESC = '2026.12.22. 개정 국세기본법 제48조제2항제2호(2027.1.1. 이후 기한 후 신고분부터, 부칙 제6조)에 따라 법정신고기한까지 신고하지 않은 사람이 기한 후 신고를 하면 무신고가산세를 법정신고기한이 지난 후 1주일 이내 75%, 1주일 초과 1개월 이내 50%, 1개월 초과 3개월 이내 30%, 3개월 초과 6개월 이내 20% 감면합니다(세무서가 결정할 것을 미리 알고 신고한 경우 제외). 2026년까지는 1개월 이내 50%가 가장 큰 감면입니다. 2026-12-25 공포 법령 기준.'
OGDESC = '국세기본법 제45조의3·제47조의2·제48조제2항제2호(2026.12.22. 개정, 2027.1.1. 시행), 부칙 제6조'
TAGS = ['기한후신고', '무신고가산세', '가산세감면', '세법개정2027', '양도세신고', '부산세무사']
ALTS = ['기한 후 신고 가산세 감면 (표지)', '기한 후 신고 가산세 감면 (상담 질문)', '기한 후 신고 가산세 감면 (감면율)', '기한 후 신고 가산세 감면 (O·X 퀴즈)', '기한 후 신고 가산세 감면 (계산 예시)', '기한 후 신고 가산세 감면 (주의할 점)', '기한 후 신고 가산세 감면 (상담 안내)']

BODY = """<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
양도세 예정신고, 증여세·상속세 신고, 5월 종합소득세 신고까지… 기한을 깜빡 놓치는 일이 생각보다 많습니다. 기한을 넘기면 <b>무신고가산세</b>가 붙지만, 스스로 빨리 <b>기한 후 신고</b>를 하면 가산세를 깎아 줍니다. 2027년부터는 <b>1주일 안에</b> 신고하면 감면율이 <b>75%</b>로 더 커집니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li>2027.1.1. 이후 기한 후 신고분부터 무신고가산세 감면이 <b>1주일 이내 75%</b>, 1주일~1개월 <b>50%</b>, 1~3개월 <b>30%</b>, 3~6개월 <b>20%</b>로 바뀝니다.</li><li>2026년까지는 <b>1개월 이내 50%</b>가 가장 큰 감면입니다. 1주일 구간이 새로 생긴 것입니다.</li><li>세무서가 과세표준과 세액을 <b>결정할 것을 미리 알고</b> 신고한 경우에는 감면되지 않으며, 납부지연가산세는 감면 대상이 아닙니다.</li></ol>
<div class="small" style="margin-top:8px">(국세기본법 제45조의3·제48조제2항제2호(2026.12.22. 개정, 2027.1.1. 시행), 부칙 제6조 / 2026-12-25 공포 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"아파트를 팔고 양도세 예정신고 기한을 이틀 넘겨 버렸습니다. 지금이라도 신고하면 가산세가 얼마나 줄어드나요?"</div>

<h2>1. 무신고가산세 감면율 비교</h2>
<div class="tbl"><table>
<tr><th>법정신고기한이 지난 후 기한 후 신고</th><th>2026년까지</th><th>2027.1.1. 이후 신고</th></tr>
<tr><td>1주일 이내</td><td>50%</td><td><b>75%</b></td></tr>
<tr><td>1주일 초과 1개월 이내</td><td>50%</td><td>50%</td></tr>
<tr><td>1개월 초과 3개월 이내</td><td>30%</td><td>30%</td></tr>
<tr><td>3개월 초과 6개월 이내</td><td>20%</td><td>20%</td></tr>
<tr><td>6개월 초과</td><td>감면 없음</td><td>감면 없음</td></tr>
</table></div>
<p class="small">※ 감면 대상은 무신고가산세(국세기본법 제47조의2)입니다. 세무서가 결정할 것을 미리 알고 기한후과세표준신고서를 낸 경우는 제외합니다(제48조②2호). 2027.1.1. 이후 <b>기한 후 신고를 하는 경우</b>부터 적용합니다(부칙 제6조).</p>

<h2>2. 계산 예시 (가상 사례)</h2>
<p>납부할 양도소득세가 <b>1,000만 원</b>인데 신고를 하지 않아 일반 무신고가산세 <b>20%</b>(200만 원)가 붙는 경우를 가정합니다(부정행위 없음).</p>
<div class="tbl"><table>
<tr><th>기한 후 신고 시점(2027년 이후)</th><th>감면</th><th>남는 무신고가산세</th></tr>
<tr><td>1주일 이내</td><td>75%</td><td><b>50만 원</b></td></tr>
<tr><td>1주일 초과 1개월 이내</td><td>50%</td><td>100만 원</td></tr>
<tr><td>1개월 초과 3개월 이내</td><td>30%</td><td>140만 원</td></tr>
<tr><td>3개월 초과 6개월 이내</td><td>20%</td><td>160만 원</td></tr>
</table></div>
<p class="small">※ python으로 계산·검산한 가상 사례입니다. 납부지연가산세(하루 단위 이자 성격)는 별도로 붙으니 <b>신고와 함께 납부</b>까지 빨리 하셔야 합니다. 가산세 기본 구조는 <a href="/column/257-tax-penalty-basics-nonfiling-underreporting.html">칼럼 257</a>을 보세요.</p>

<h2>3. 주의할 점</h2>
<ul>
<li>신고기한 안에 신고는 했지만 금액을 적게 신고했다면 기한 후 신고가 아니라 <b>수정신고</b>입니다. 수정신고 감면(1개월 이내 90% 등)은 <a href="/column/222-amended-return-penalty-reduction.html">칼럼 222</a>를 보세요.</li>
<li>예정신고를 하지 않았더라도 <b>확정신고기한까지 기한 후 신고</b>를 하면 별도 감면 규정이 있습니다(제48조②3호라목).</li>
<li>상속세·증여세처럼 금액이 큰 세목은 1주일 차이로 가산세가 크게 달라질 수 있으니, 기한을 넘겼다면 <b>바로</b> 연락 주세요.</li>
</ul>

<h2>4. 챙겨 두실 것</h2>
<ul class="check">
<li>☐ 세목별 <b>신고기한</b>(양도세 예정신고: 양도일이 속하는 달 말일부터 2개월, 증여세 3개월, 상속세 6개월)을 달력에 적어 두세요.</li>
<li>☐ 기한을 넘겼다면 <b>계산서류부터 준비</b>해 1주일 안 신고를 목표로 하세요.</li>
<li>☐ 신고와 동시에 <b>세금도 납부</b>해 납부지연가산세를 줄이세요.</li>
<li>☐ 세목별 자세한 내용: 상속세 <a href="/column/53-inheritance-tax-late-filing.html">칼럼 53</a>, 증여세 <a href="/column/25-gift-tax-deadline-return.html">칼럼 25</a>, 종합소득세 <a href="/column/303-income-tax-late-filing-penalty-relief.html">칼럼 303</a></li>
</ul>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>계약서·등기부 등 신고 자료</td><td>과세표준 계산</td></tr>
<tr><td>법정신고기한·경과 일수</td><td>감면 구간</td></tr>
<tr><td>세무서 안내문(받으셨다면)</td><td>"결정할 것을 미리 안" 경우인지</td></tr>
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
<img class="ch" src="ch/wow-doc-sweat.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">신고기한을 놓쳤다면</div><div class="t">1주일 안 신고하면<br>가산세 75% 감면</div><div class="series">세법 개정 series 34편</div></div>
{FT(1, False)}</div>""",
f"""<div class="c dk bg-cream">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#a0522d">고객님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:840px"><div class="who">임○○ 고객님</div><div class="say">양도세 예정신고를<br>이틀 넘겼어요.<br><span class="mk">가산세 줄일 수 있나요?</span></div></div>
<div class="bub r" style="right:60px;top:690px;width:680px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">지금 바로 신고하면<br><span class="hl">감면</span>돼요</div></div>
<img class="ch" src="ch/smile-thumb.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#a0522d">감면율 보기 →</div>
{FT(2, False)}</div>""",
f"""<div class="c bg-navy">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">2027년 기한 후 신고분부터</div><div class="h1" style="margin-top:8px">무신고가산세 감면</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#e0463c">①</div><div class="tx">1주일 이내<br><span style="color:#c0392b">75% 감면(신설)</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">1개월 이내<br><span style="color:#1b5fa8">50% 감면</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">③</div><div class="tx">3개월 30%<br><span style="color:#1f8a57">6개월 20%</span></div></div>
</div>
{FT(3, True, '국세기본법 제48조②2호')}</div>""",
f"""<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:60px;font-weight:900;line-height:1.3;letter-spacing:-2px">세무서 연락을 받고<br>신고해도 75%<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">감면된다?</span></div>
<div class="ox x" style="left:60px;top:640px"></div>
<img class="ch" src="ch/wow-none.svg" style="left:470px;top:620px;width:460px">
<div class="note" style="top:1020px">정답은 <b class="hl" style="font-weight:900">X</b>! 결정할 것을 미리 알고<br><b style="font-weight:900">신고하면 감면 제외</b>예요.</div>
{FT(4, True, '국세기본법 제48조②2호 괄호')}</div>""",
f"""<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">양도세 1,000만 원, 무신고가산세 20% (가상)</div><div class="h1" style="font-size:62px;margin-top:6px">남는 가산세</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>1주일 이내</small><b style="color:#2fa36b;font-size:54px">50만</b></div><div class="op">vs</div><div class="bx"><small>1개월 이내</small><b style="font-size:54px">100만</b></div></div>
<div class="total" style="top:610px"><small>감면 전 무신고가산세</small><b>200만 원</b><span>납부지연가산세는 별도</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e">6개월 넘으면<br><b style="color:#e0463c">감면 없음</b></div>
{FT(5, True, '국세기본법 제47조의2·제48조②')}</div>""",
f"""<div class="c bg-sunset">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:34px">이것도 알아 두세요</div><div class="h1" style="margin-top:8px">주의할 점</div></div>
<div class="rows" style="top:390px">
 <div class="row"><div class="ic" style="background:#3d8bff">①</div><div class="tx">적게 신고했다면<br><span style="color:#1b5fa8">수정신고(90%~)</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">②</div><div class="tx">신고와 함께<br><span style="color:#1f8a57">바로 납부</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">2027.1.1. 이후<br><span style="color:#c0392b">기한 후 신고분부터</span></div></div>
</div>
<div class="abs" style="left:60px;right:60px;top:1060px;font-size:34px;font-weight:800;color:#fff">기한을 넘겼다면 바로 연락 주세요!</div>
{FT(6, True, '국세기본법 부칙 제6조')}</div>""",
CTA('신고기한을 놓치셨다면,', '<span class="hl">1주일 안</span> 신고!', '2026.12.25'),
]
