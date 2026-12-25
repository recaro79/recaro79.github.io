import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]
CTA = runpy.run_path(os.path.join(_D, 'cta.py'))['CTA']

NUM = 359
SLUG = 'pension-account-credit-youth-irp-2027'
CAT = '종합소득세'
DATE = '2026-12-25'
TITLE = '2027년부터 연금계좌 세액공제가 이렇게 바뀝니다 — 청년이 IRP 등 퇴직연금계좌에 넣으면 소득과 관계없이 15%, ISA 만기 전환 추가 공제에 새로 생기는 생산적금융 ISA 포함, 전환 공제 300만 원은 3년에 걸쳐 계산'
DESC = '2026년 12월 22일 공포된 개정 소득세법(법률 제22151호) 제59조의3으로 2027년 1월 1일 이후 납입분부터 대통령령으로 정하는 청년이 퇴직연금계좌(IRP 등)에 납입한 금액은 총급여·종합소득금액과 관계없이 15% 세액공제(종전 소득 기준 초과자는 12%), ISA 만기 자금을 연금계좌로 옮길 때 추가 공제(전환금액의 10%, 300만 원 한도) 대상에 생산적금융 개인종합자산관리계좌가 추가되고, 300만 원 한도는 직전 2개 과세기간 적용액을 빼고 계산합니다. 연 900만 원(연금저축 600만 원) 한도는 그대로. 부칙 제10조. 청년 범위는 시행령. 2026-12-25 공포 법령 기준.'
OGDESC = '소득세법 제59조의3①③④(2027.1.1. 시행), 법률 제22151호 부칙 제10조'
TAGS = ['연금계좌세액공제', 'IRP', '청년', 'ISA', '2027세법개정', '부산세무사']
ALTS = ['연금계좌 세액공제 2027 (표지)', '연금계좌 세액공제 2027 (상담 질문)', '연금계좌 세액공제 2027 (바뀌는 것)', '연금계좌 세액공제 2027 (O·X 퀴즈)', '연금계좌 세액공제 2027 (계산 예시)', '연금계좌 세액공제 2027 (챙길 것)', '연금계좌 세액공제 2027 (상담 안내)']

BODY = """<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
연금저축·IRP에 넣으면 연 900만 원까지 12~15%를 세금에서 빼 주는 <b>연금계좌세액공제</b>(기본 내용은 <a href="/column/152-pension-account-tax-credit.html">칼럼 152</a>)가 <b>2027년 1월 1일 이후 납입분</b>부터 일부 바뀝니다. <b>2026년 12월 22일 공포된 개정 소득세법</b>으로 <b>청년의 퇴직연금계좌 납입액</b>은 소득과 관계없이 15%를 적용하고, ISA 만기 자금을 연금계좌로 옮길 때의 추가 공제 대상도 넓어졌습니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li><b>청년 + 퇴직연금계좌(IRP 등)</b>: 2027년 이후 납입분은 총급여·종합소득금액과 관계없이 <b>15%</b>(청년 범위는 시행령으로 정함). 연금저축계좌 납입분은 종전처럼 소득 기준에 따라 12%·15%.</li><li><b>ISA 만기 전환 추가 공제</b>(전환금액의 10%, 300만 원 한도): 기존 ISA에 더해 2027년 새로 생기는 <b>생산적금융 ISA</b>도 대상. 300만 원 한도는 <b>직전 2개 과세기간</b>에 적용된 금액을 빼고 계산.</li><li>연 <b>900만 원</b>(연금저축 600만 원) 한도, 소득 기준(총급여 5,500만 원·종합소득금액 4,500만 원 이하 15%)은 그대로입니다.</li></ol>
<div class="small" style="margin-top:8px">(소득세법 제59조의3①③④, 법률 제22151호(2026. 12. 22. 공포) 부칙 제1조·제10조 / 2026-12-25 공포 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"연봉이 6천만 원이라 IRP 공제가 12%인데, 청년은 15%가 된다면서요?"</div>

<h2>1. 무엇이 바뀌나요</h2>
<div class="tbl"><table>
<tr><th>구분</th><th>2026년 납입분까지</th><th>2027년 납입분부터</th></tr>
<tr><td>공제율(일반)</td><td colspan="2">12%, 종합소득금액 4,500만 원 이하(근로소득만 있으면 총급여 5,500만 원 이하)는 15% — 같음</td></tr>
<tr><td>청년의 퇴직연금계좌 납입액</td><td>위 일반 기준</td><td><b>15%</b>(소득 기준 없음)</td></tr>
<tr><td>ISA 만기 전환 추가 공제 대상</td><td>개인종합자산관리계좌(ISA)</td><td>ISA + <b>생산적금융 ISA</b></td></tr>
<tr><td>전환 추가 공제 300만 원 한도 계산</td><td>직전 과세기간 적용액 차감</td><td><b>직전 2개 과세기간</b> 적용액 차감</td></tr>
</table></div>
<p class="small">※ 청년의 범위는 대통령령으로 정하며, 이 글을 쓰는 2026년 12월 25일 현재 해당 시행령 개정은 공포되지 않았습니다. 생산적금융 ISA는 조세특례제한법 제91조의29로 2027년 1월 1일부터 가입할 수 있는 새 계좌입니다.</p>

<h2>2. 계산 예시 (가상 사례)</h2>
<p>총급여 6천만 원인 직장인이 2027년에 <b>IRP에 900만 원</b>을 납입하는 경우(연금저축 납입 없음),</p>
<div class="tbl"><table>
<tr><th>구분</th><th>계산</th><th>세액공제</th></tr>
<tr><td>청년이 아닌 경우</td><td>900만 × 12%</td><td>108만 원</td></tr>
<tr><td>시행령상 청년인 경우</td><td>900만 × 15%</td><td><b>135만 원</b></td></tr>
</table></div>
<p class="small">※ python으로 계산·검산한 가상 사례입니다. 세액공제는 종합소득산출세액 범위에서 적용됩니다. 총급여 5,500만 원 이하라면 청년 여부와 관계없이 이미 15%입니다. ISA 만기 자금 3,000만 원을 연금계좌로 옮기면 그 10%인 300만 원까지 900만 원 한도와 별도로 납입액에 더해 공제받을 수 있습니다.</p>

<h2>3. 챙겨 두실 것</h2>
<ul class="check">
<li>☐ 청년이라면 2027년부터는 연금저축보다 <b>퇴직연금계좌(IRP 등)</b> 납입이 공제율 면에서 유리할 수 있습니다(시행령의 청년 요건 확인).</li>
<li>☐ 세액공제받은 납입액과 운용수익을 연금이 아닌 방식으로 찾으면 기타소득으로 과세될 수 있으니, 장기 납입 계획을 세우세요.</li>
<li>☐ ISA 만기가 다가오면 연금계좌 전환으로 추가 공제를 받을 수 있는지 확인하세요.</li>
<li>☐ 2026년분은 12월 31일까지 납입해야 2026년 연말정산에 반영됩니다.</li>
</ul>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>연금계좌 납입증명서</td><td>연금저축·퇴직연금 구분</td></tr>
<tr><td>원천징수영수증</td><td>총급여·결정세액</td></tr>
<tr><td>ISA 계좌 만기·잔액 내역</td><td>전환 추가 공제</td></tr>
</table></div>
""" + _CTA

BASIS = '2026.12.25 공포 법령 기준'
def HD(): return '<div class="ver">2026 Ver.</div><div class="brand"><img src="mark.png">세무법인 인성</div>'
def FT(n, basis=True, law=''): return (f'<div class="basis">{law + " · " if law else ""}{BASIS}</div>' if basis else '') + f'<div class="pg">{n} / 7</div>'

CARDS = [
f"""<div class="c bg-sky">{HD()}
<div class="bokeh" style="left:90px;top:220px;width:120px;height:120px;background:#fff;opacity:.3"></div>
<div class="bokeh" style="left:860px;top:260px;width:90px;height:90px;background:#e0f0ff;opacity:.35"></div>
<div class="cv-glow"></div>
<img class="ch" src="ch/smile-piggy.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">청년 직장인이라면</div><div class="t">IRP 세액공제<br>2027년부터 15%</div><div class="series">세법 개정 series 27편</div></div>
{FT(1, False)}</div>""",
f"""<div class="c dk bg-cream">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#a0522d">직장인의 질문</div>
<div class="bub" style="left:60px;top:240px;width:840px"><div class="who">홍○○ 님</div><div class="say">연봉 6천이라<br>IRP 12%인데,<br><span class="mk">15% 되나요?</span></div></div>
<div class="bub r" style="right:60px;top:690px;width:680px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">청년이면<br><span class="hl">2027년분부터</span>요</div></div>
<img class="ch" src="ch/smile-doc.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#a0522d">바뀌는 것 →</div>
{FT(2, False)}</div>""",
f"""<div class="c bg-forest">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">2027년 납입분부터</div><div class="h1" style="margin-top:8px">바뀌는 3가지</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#e0463c">①</div><div class="tx">청년 퇴직연금계좌<br><span style="color:#c0392b">소득 무관 15%</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">ISA 전환 공제<br><span style="color:#1b5fa8">생산적금융 ISA 추가</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">③</div><div class="tx">전환 공제 300만 원<br><span style="color:#1f8a57">직전 2년 차감</span></div></div>
</div>
{FT(3, True, '소득세법 제59조의3')}</div>""",
f"""<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:60px;font-weight:900;line-height:1.3;letter-spacing:-2px">청년이면 연금저축도<br>소득 무관<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">15%다?</span></div>
<div class="ox x" style="left:60px;top:640px"></div>
<img class="ch" src="ch/wow-none.svg" style="left:470px;top:620px;width:460px">
<div class="note" style="top:1020px">정답은 <b class="hl" style="font-weight:900">X</b>! 청년 15%는<br><b style="font-weight:900">퇴직연금계좌 납입분</b>만이에요.</div>
{FT(4, True, '소득세법 제59조의3①')}</div>""",
f"""<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">총급여 6천, IRP 900만 원 (가상)</div><div class="h1" style="font-size:62px;margin-top:6px">세액공제</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>청년 아님</small><b style="color:#2fa36b;font-size:58px">108만</b></div><div class="op">→</div><div class="bx"><small>청년</small><b style="color:#ff5c8a;font-size:58px">135만</b></div></div>
<div class="total" style="top:610px"><small>늘어나는 공제</small><b>27만 원</b><span>900만 × (15% − 12%)</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e">청년 범위는<br><b style="color:#e0463c">시행령으로 정해요</b></div>
{FT(5, True, '소득세법 제59조의3①')}</div>""",
f"""<div class="c bg-night">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:34px">이것만 챙기세요</div><div class="h1" style="margin-top:8px">연금계좌 체크</div></div>
<div class="rows" style="top:390px">
 <div class="row"><div class="ic" style="background:#2fa36b">①</div><div class="tx">한도<br><span style="color:#1f8a57">연 900만 원 그대로</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">ISA 만기<br><span style="color:#1b5fa8">연금 전환 검토</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">2026년분<br><span style="color:#c0392b">12.31.까지 납입</span></div></div>
</div>
{FT(6, True, '소득세법 제59조의3, 부칙 제10조')}</div>""",
CTA('연금계좌 세액공제,', '<span class="hl">계좌 종류</span>부터 확인!', '2026.12.25'),
]
