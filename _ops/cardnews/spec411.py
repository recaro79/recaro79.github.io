import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]
CTA = runpy.run_path(os.path.join(_D, 'cta.py'))['CTA']

NUM = 411
SERIES = '28'
SLUG = 'ceo-loan-forgiveness-debt-relief-gain-loss-offset'
CAT = '법인세'
DATE = '2026-12-25'
TITLE = '대표님이 회사에 빌려준 돈을 탕감해 주신다면 — 채무면제이익·자산수증이익은 이월결손금 보전에 쓰면 법인세가 없고, 가족 주주가 있는 회사는 특정법인 증여의제(1억 원 기준)를 함께 보셔야 합니다'
DESC = '법인세법 제18조제6호에 따라 무상으로 받은 자산의 가액과 채무의 면제·소멸로 인한 부채 감소액 중 시행령 제16조의 이월결손금을 보전하는 데 충당한 금액은 익금에 산입하지 않습니다. 충당한 이월결손금은 과세표준 계산 때 공제된 것으로 봅니다(시행령 제10조제3항제2호). 이월결손금은 그 후 과세표준 계산 때 공제되지 아니한 세무상 결손금(승계결손금 제외)을 말합니다. 지배주주등 지분 30% 이상 특정법인이 지배주주·특수관계인에게서 채무를 면제받으면 주주별 증여의제이익이 1억 원 이상일 때 증여세 문제가 생길 수 있습니다(상증법 제45조의5, 시행령 제34조의5). 2026-12-25 현행 법령 기준.'
OGDESC = '법인세법 제13조·제18조6호·제55조, 시행령 제10조③·제16조, 상증법 제45조의5, 시행령 제34조의5'
TAGS = ['가수금', '채무면제이익', '자산수증이익', '이월결손금', '법인세', '부산세무사']
ALTS = ['채무면제이익 이월결손금 보전 (표지)', '채무면제이익 이월결손금 보전 (상담 질문)', '채무면제이익 이월결손금 보전 (요건)', '채무면제이익 이월결손금 보전 (O·X 퀴즈)', '채무면제이익 이월결손금 보전 (계산 예시)', '채무면제이익 이월결손금 보전 (가족 주주 주의)', '채무면제이익 이월결손금 보전 (상담 안내)']

BODY = """<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
회사가 어려울 때 대표님이 개인 돈을 넣어 두신 <b>가수금(대표님이 회사에 빌려준 돈)</b>이 쌓여 있는 법인이 많습니다. 재무구조를 좋게 하려고 이 돈을 <b>돌려받지 않기로(채무 면제)</b> 하시면, 회사 장부에는 빚이 줄어든 만큼 <b>이익(채무면제이익)</b>이 생깁니다. 이 이익에도 원칙적으로 법인세가 붙지만, 회사에 쌓인 <b>이월결손금을 메우는 데 쓰면</b> 법인세를 매기지 않습니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li>법인이 <b>무상으로 받은 자산</b>(자산수증이익)이나 <b>채무를 면제받아 줄어든 부채</b>(채무면제이익)는 원래 익금이지만, <b>이월결손금 보전에 충당한 금액</b>은 익금에 넣지 않습니다.</li><li>보전에 쓴 이월결손금은 <b>과세표준에서 공제된 것으로 보아</b> 다시 공제받을 수는 없습니다.</li><li>자녀 등 <b>가족 주주가 30% 이상</b> 가진 회사라면 채무 면제가 가족 주주에게 <b>증여한 것으로 의제</b>될 수 있으니(주주별 1억 원 이상), 미리 계산해 보셔야 합니다.</li></ol>
<div class="small" style="margin-top:8px">(법인세법 제18조제6호, 시행령 제10조제3항·제16조, 상속세 및 증여세법 제45조의5 / 2026-12-25 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"제가 회사에 넣어 둔 가수금이 2억 원인데, 은행에서 부채비율을 보니 정리하라고 합니다. 그냥 안 받겠다고 하면 회사가 세금을 내나요?"</div>

<h2>1. 법인세가 없으려면</h2>
<div class="tbl"><table>
<tr><th>구분</th><th>내용</th><th>근거</th></tr>
<tr><td>대상 이익</td><td>무상으로 받은 자산의 가액(국고보조금 등 제외), 채무의 면제·소멸로 인한 부채 감소액</td><td>법인세법 제18조제6호</td></tr>
<tr><td>보전 대상 이월결손금</td><td>세무상 결손금으로서 그 후 과세표준 계산 때 <b>아직 공제되지 않은 금액</b>(합병·분할로 승계받은 결손금 제외), 회생계획인가·기업개선약정 법인의 법원·채권단 확인 결손금</td><td>시행령 제16조①</td></tr>
<tr><td>충당한 뒤</td><td>그 이월결손금은 과세표준 계산 때 <b>공제된 것으로 봄</b></td><td>시행령 제10조③2호</td></tr>
</table></div>
<p class="small">※ 일반적인 이월결손금 공제(법인세법 제13조)는 <b>15년 이내</b> 발생분만, 중소기업이 아니면 소득의 80% 한도로 공제됩니다. 시행령 제16조는 보전 대상 이월결손금에 이런 발생 시기 제한을 두지 않고 있어, 오래된 결손금이 있는 법인은 특히 검토해 볼 만합니다. 이월결손금 공제 일반은 <a href="/column/43-corporate-loss-carryforward.html">칼럼 43</a>을 보세요.</p>

<h2>2. 계산 예시 (가상 사례)</h2>
<p>대표님 가수금 <b>2억 원</b>을 면제하고, 회사에는 15년이 지나 과세표준에서 더 공제할 수 없는 세무상 결손금 <b>2억 원</b>이 남아 있다고 가정합니다(그 밖의 소득은 0원).</p>
<div class="tbl"><table>
<tr><th>구분</th><th>이월결손금 보전에 충당</th><th>충당하지 않으면</th></tr>
<tr><td>채무면제이익</td><td>2억 원</td><td>2억 원</td></tr>
<tr><td>익금</td><td><b>0원</b>(익금불산입)</td><td>2억 원</td></tr>
<tr><td>법인세(과세표준 2억 원 이하 10%)</td><td><b>0원</b></td><td>2,000만 원</td></tr>
</table></div>
<p class="small">※ python으로 계산·검산한 가상 사례입니다(법인세법 제55조). 법인지방소득세는 별도이고, 실제 세액은 그해 소득과 결손금 내역에 따라 달라집니다.</p>

<h2>3. 가족 주주가 있다면 — 특정법인 증여의제</h2>
<div class="tbl"><table>
<tr><th>구분</th><th>내용</th></tr>
<tr><td>특정법인</td><td>지배주주와 그 친족(지배주주등)의 주식보유비율이 <b>30% 이상</b>인 법인</td></tr>
<tr><td>문제 되는 거래</td><td>지배주주·특수관계인이 특정법인의 <b>채무를 면제·인수·변제</b>하거나 재산을 무상으로 주는 경우 등</td></tr>
<tr><td>증여로 보는 금액</td><td>(면제 이익 − 그에 대한 법인세 상당액) × 지배주주등의 지분율</td></tr>
<tr><td>과세 기준</td><td>지배주주등 각자의 증여의제이익이 <b>1억 원 이상</b>인 경우만</td></tr>
<tr><td>한도</td><td>직접 증여받았을 때의 증여세에서 법인세 상당액을 뺀 금액을 넘는 부분은 없는 것으로 봄</td></tr>
</table></div>
<p class="small">※ 상증법 제45조의5, 시행령 제34조의5④~⑥·⑨. 해산 중인 법인으로서 주주에게 나눌 잔여재산이 없는 경우의 채무 면제 등은 제외됩니다. 자세한 내용은 <a href="/column/126-specific-corporation-deemed-gift.html">칼럼 126</a>을 보세요.</p>

<h2>4. 확인하실 점</h2>
<ul>
<li>보전에 쓸 결손금은 장부상 결손금이 아니라 <b>세무상 결손금</b>입니다. 법인세 신고서의 결손금 관리 내역을 먼저 확인하세요.</li>
<li>이월결손금보다 면제 금액이 크면 <b>넘는 부분은 익금</b>이 되어 법인세가 나올 수 있습니다.</li>
<li>가수금은 대표님이 돌아가시면 <b>상속재산(채권)</b>이 됩니다. 면제·출자전환·상환 중 어느 쪽이 나은지 함께 따져 보세요(<a href="/column/223-ceo-loan-to-company-interest.html">칼럼 223</a>).</li>
<li>면제는 <b>이사회·주주총회 결의서, 채무면제 확인서</b> 등 서류로 날짜와 금액을 분명히 남기세요.</li>
</ul>

<h2>5. 챙겨 두실 것</h2>
<ul class="check">
<li>☐ 가수금 원장(입금 내역·잔액)</li>
<li>☐ 최근 법인세 신고서의 <b>세무상 이월결손금</b> 발생 연도·잔액</li>
<li>☐ 주주명부(가족 주주 지분율 30% 여부)</li>
<li>☐ 채무면제 결의서·확인서</li>
</ul>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>재무제표·가수금 원장</td><td>면제할 금액</td></tr>
<tr><td>법인세 신고서(결손금 관리)</td><td>보전 가능한 이월결손금</td></tr>
<tr><td>주주명부</td><td>특정법인 증여의제 여부</td></tr>
</table></div>
""" + _CTA

BASIS = '2026.12.25 현행 법령 기준'
def HD(): return '<div class="ver">2026 Ver.</div><div class="brand"><img src="mark.png">세무법인 인성</div>'
def FT(n, basis=True, law=''): return (f'<div class="basis">{law + " · " if law else ""}{BASIS}</div>' if basis else '') + f'<div class="pg">{n} / 7</div>'

CARDS = [
f"""<div class="c bg-night">{HD()}
<div class="bokeh" style="left:90px;top:220px;width:120px;height:120px;background:#ffe08a;opacity:.25"></div>
<div class="bokeh" style="left:860px;top:260px;width:90px;height:90px;background:#bfe3ff;opacity:.3"></div>
<div class="cv-glow"></div>
<img class="ch" src="ch/smile-piggy.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">대표님 가수금 탕감</div><div class="t">결손금 메우면<br>법인세 0원</div><div class="series">법인세 절세 series {SERIES}편</div></div>
{FT(1, False)}</div>""",
f"""<div class="c dk bg-cream">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#a0522d">대표님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:840px"><div class="who">이○○ 대표님</div><div class="say">회사에 넣은 가수금 2억,<br>안 받겠다고 하면<br><span class="mk">회사가 세금 내나요?</span></div></div>
<div class="bub r" style="right:60px;top:690px;width:680px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">이월결손금을<br><span class="hl">메우는 데 쓰면 없어요</span></div></div>
<img class="ch" src="ch/smile-doc.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#a0522d">요건 보기 →</div>
{FT(2, False)}</div>""",
f"""<div class="c bg-navy">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">법인세가 없으려면</div><div class="h1" style="margin-top:8px">3단계 확인</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#2fa36b">①</div><div class="tx">채무면제·자산수증 이익<br><span style="color:#1f8a57">원래는 익금</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">세무상 이월결손금에<br><span style="color:#1b5fa8">보전 충당하면 익금 제외</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">쓴 결손금은<br><span style="color:#c0392b">공제된 것으로 봄</span></div></div>
</div>
{FT(3, True, '법인세법 제18조6호, 시행령 제10조③·제16조')}</div>""",
f"""<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:60px;font-weight:900;line-height:1.3;letter-spacing:-2px">결손금 메우는 데 쓴 뒤<br>그 결손금을 다음 해에<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">또 공제받을 수 있다?</span></div>
<div class="ox x" style="left:60px;top:640px"></div>
<img class="ch" src="ch/wow-none.svg" style="left:470px;top:620px;width:460px">
<div class="note" style="top:1020px">정답은 <b class="hl" style="font-weight:900">X</b>! 보전에 쓴 결손금은<br><b style="font-weight:900">이미 공제된 것</b>으로 봅니다</div>
{FT(4, True, '법인세법 시행령 제10조③2호')}</div>""",
f"""<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">가수금 2억 면제 (가상)</div><div class="h1" style="font-size:62px;margin-top:6px">법인세 비교</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>결손금 보전 충당</small><b style="color:#2fa36b;font-size:54px">0원</b></div><div class="op">vs</div><div class="bx"><small>충당 안 하면</small><b style="font-size:54px">2,000만</b></div></div>
<div class="total" style="top:610px"><small>15년 지난 세무상 결손금 2억 가정</small><b>2,000만 원 절감</b><span>과세표준 2억 이하 10%</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e">면제액이 결손금보다 크면<br><b style="color:#e0463c">넘는 부분은 법인세</b></div>
{FT(5, True, '법인세법 제18조6호·제55조')}</div>""",
f"""<div class="c bg-sunset">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:34px">가족 주주가 있다면</div><div class="h1" style="margin-top:8px">증여세 주의</div></div>
<div class="rows" style="top:390px">
 <div class="row"><div class="ic" style="background:#3d8bff">①</div><div class="tx">가족 지분 합계<br><span style="color:#1b5fa8">30% 이상 특정법인</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">②</div><div class="tx">채무 면제 이익 × 지분율<br><span style="color:#1f8a57">(법인세 상당액 차감)</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">주주별<br><span style="color:#c0392b">1억 원 이상이면 증여</span></div></div>
</div>
<div class="abs" style="left:60px;right:60px;top:1060px;font-size:34px;font-weight:800;color:#fff">면제 전에 주주명부부터 확인하세요!</div>
{FT(6, True, '상증법 제45조의5, 시행령 제34조의5')}</div>""",
CTA('가수금 정리를 고민 중이시라면,', '<span class="hl">결손금·증여세</span> 함께 확인!', '2026.12.25'),
]
