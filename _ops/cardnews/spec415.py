import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]
CTA = runpy.run_path(os.path.join(_D, 'cta.py'))['CTA']

NUM = 415
SERIES = '22'
SLUG = 'deceased-pension-account-succession-withdrawal-tax'
CAT = '상속세·종합소득세'
DATE = '2026-12-25'
TITLE = '돌아가신 분의 연금저축·IRP는 어떻게 하나요 — 배우자는 6개월 안에 신청하면 계좌를 그대로 이어받고, 다른 상속인은 사망 서류를 내고 찾으면 기타소득세 15% 대신 연금소득세 3~5%, 잔액은 상속재산에 포함'
DESC = '소득세법 제44조제2항과 시행령 제100조의2에 따라 연금계좌 가입자가 사망하면 배우자가 연금외수령 없이 계좌를 승계할 수 있고, 사망일이 속하는 달의 말일부터 6개월 이내에 연금계좌취급자에게 승계신청을 하면 사망일부터 승계한 것으로 봅니다. 승계한 계좌의 연금수령연차는 피상속인의 연차를 이어받습니다(시행령 제40조의2제4항제2호). 가입자 사망은 부득이한 인출 사유로, 확인된 날부터 6개월 이내에 서류를 내고 인출하면 연금수령으로 보아 연금소득세(나이에 따라 5·4·3%)로 원천징수합니다(시행령 제20조의2, 제40조의2제3항, 소득세법 제129조제1항제5호의2). 그렇지 않은 연금외수령은 기타소득세 15%입니다(같은 항 제6호나목). 2026-12-25 현행 법령 기준.'
OGDESC = '소득세법 제44조②, 제129조①5호의2·6호나목, 시행령 제20조의2·제40조의2③④·제100조의2'
TAGS = ['연금저축상속', 'IRP상속', '연금계좌승계', '상속세', '연금소득세', '부산세무사']
ALTS = ['돌아가신 분의 연금계좌 (표지)', '돌아가신 분의 연금계좌 (상담 질문)', '돌아가신 분의 연금계좌 (선택지)', '돌아가신 분의 연금계좌 (O·X 퀴즈)', '돌아가신 분의 연금계좌 (세금 비교)', '돌아가신 분의 연금계좌 (6개월 기한)', '돌아가신 분의 연금계좌 (상담 안내)']

BODY = """<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
부모님이 돌아가신 뒤 금융재산을 조회해 보면 <b>연금저축이나 IRP(개인형 퇴직연금)</b> 계좌가 나오는 경우가 많습니다. 이 계좌는 세액공제를 받고 모은 돈이라, 그냥 해지해서 찾으면 생각보다 세금이 많이 나올 수 있습니다. <b>배우자가 이어받는 방법</b>과 <b>사망 사유로 찾는 방법</b>을 알아 두시면 세금을 크게 줄일 수 있습니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li><b>배우자</b>는 돌아가신 달의 말일부터 <b>6개월 안</b>에 금융회사에 신청하면 연금계좌를 <b>그대로 이어받아</b> 연금으로 받을 수 있습니다.</li><li>계좌를 찾는 경우에도 <b>사망을 확인할 서류를 6개월 안</b>에 내면 연금수령으로 보아 <b>연금소득세 3~5%</b>만 뗍니다. 그냥 해지하면 <b>기타소득세 15%</b>입니다.</li><li>연금계좌 잔액은 <b>상속재산</b>에 들어가므로 상속세 신고 때 빠뜨리지 마세요.</li></ol>
<div class="small" style="margin-top:8px">(소득세법 제44조제2항, 제129조제1항, 시행령 제20조의2·제40조의2·제100조의2 / 2026-12-25 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"아버지가 돌아가셨는데 연금저축에 1억 원이 있다고 합니다. 어머니가 받으셔야 할지, 저희 형제가 찾아서 나눠야 할지 모르겠어요."</div>

<h2>1. 선택할 수 있는 방법</h2>
<div class="tbl"><table>
<tr><th>방법</th><th>누가</th><th>세금</th><th>근거</th></tr>
<tr><td><b>① 계좌 승계</b></td><td><b>배우자</b>만</td><td>지금은 세금 없음. 나중에 배우자가 연금으로 받을 때 배우자의 연금소득으로 과세</td><td>소득세법 제44조②, 시행령 제100조의2</td></tr>
<tr><td><b>② 사망 사유로 인출</b></td><td>상속인</td><td>연금수령으로 보아 <b>연금소득세</b>(세액공제받은 납입액·운용수익은 나이에 따라 5·4·3%) 분리과세</td><td>시행령 제20조의2①1호나목, 제40조의2③, 법 제129조①5호의2</td></tr>
<tr><td><b>③ 그냥 해지</b>(서류 미제출 등)</td><td>상속인</td><td>연금외수령 → <b>기타소득세 15%</b></td><td>법 제21조①21호, 제129조①6호나목</td></tr>
</table></div>
<p class="small">※ 연금계좌에 들어 있는 <b>퇴직금</b> 부분은 연금수령 시 퇴직소득세의 70%(수령연차에 따라 60·50%)를 적용합니다(법 제129조①5호의3). 세액공제를 받지 않은 납입 원금은 세금 없이 찾을 수 있습니다. 지방소득세(소득세의 10%)가 별도로 붙습니다.</p>

<h2>2. 배우자 승계, 이렇게 합니다</h2>
<div class="tbl"><table>
<tr><th>항목</th><th>내용</th></tr>
<tr><td>신청 기한</td><td>피상속인이 사망한 날이 속하는 달의 <b>말일부터 6개월 이내</b>, 연금계좌를 가진 금융회사에 신청</td></tr>
<tr><td>승계 시점</td><td>사망일부터 승계한 것으로 봄</td></tr>
<tr><td>가입일</td><td>승계한 날 가입한 것으로 보되, 연금수령 요건 중 가입 기간(5년) 판단은 <b>피상속인 가입일</b> 기준</td></tr>
<tr><td>연금수령연차</td><td>사망일 당시 <b>피상속인의 연차</b>를 이어받음</td></tr>
<tr><td>그사이 인출분</td><td>사망일~승계신청일 사이에 인출한 금액은 피상속인이 인출한 것으로 보아 세액을 정산</td></tr>
</table></div>
<p class="small">※ 시행령 제100조의2①~③, 제40조의2④2호. 승계 신청을 하지 않으면 사망일 현재 잔액 등을 인출한 것으로 보아 피상속인의 소득세를 계산합니다(같은 조 ④).</p>

<h2>3. 세금 비교 (가상 사례)</h2>
<p>연금저축 잔액 <b>1억 원</b>이 모두 세액공제받은 납입금과 운용수익이고, 상속인이 한꺼번에 찾는 경우입니다(지방소득세 포함).</p>
<div class="tbl"><table>
<tr><th>찾는 방법</th><th>적용 세율</th><th>세금</th></tr>
<tr><td>사망 서류 제출 후 인출(연금수령)</td><td>5%</td><td>550만 원</td></tr>
<tr><td>〃</td><td>4%</td><td>440만 원</td></tr>
<tr><td>〃</td><td>3%</td><td>330만 원</td></tr>
<tr><td>그냥 해지(연금외수령)</td><td>15%</td><td><b>1,650만 원</b></td></tr>
</table></div>
<p class="small">※ python으로 계산·검산한 가상 사례입니다. 적용 세율(5·4·3%)은 소득세법 제129조제1항제5호의2에 따라 연금수령일 현재 나이 등으로 정해지므로 금융회사에 확인하세요.</p>

<h2>4. 상속세에서는</h2>
<ul>
<li>연금계좌 잔액은 돌아가신 분의 <b>금융재산</b>으로 상속재산에 포함됩니다. 금융재산 상속공제(최대 2억 원) 검토 대상입니다(<a href="/column/17-financial-asset-deduction.html">칼럼 17</a>).</li>
<li>배우자가 승계하면 그 금액은 배우자가 상속받은 재산이 되어 <b>배우자상속공제</b> 계산에도 영향을 줍니다(<a href="/column/378-spouse-share-first-second-inheritance.html">칼럼 378</a>).</li>
<li>상속인 금융거래 조회로 돌아가신 분의 연금계좌가 있는지 먼저 확인하세요.</li>
</ul>

<h2>5. 챙겨 두실 것</h2>
<ul class="check">
<li>☐ 사망진단서·가족관계증명서 등 <b>사망 확인 서류</b></li>
<li>☐ 배우자 승계 여부를 정하고 <b>6개월 기한</b> 안에 금융회사에 신청</li>
<li>☐ 찾는 경우 <b>'사망에 따른 부득이한 인출'</b>로 처리해 달라고 요청</li>
<li>☐ 연금계좌 잔액·원천징수 내역을 상속세 신고 자료에 포함</li>
</ul>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>연금계좌 잔액·납입 내역</td><td>세액공제분·퇴직금·원금 구분</td></tr>
<tr><td>상속인 금융거래 조회 결과</td><td>빠진 계좌 여부</td></tr>
<tr><td>상속재산 분할 계획</td><td>배우자 승계와 상속세</td></tr>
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
<div class="cv-txt"><div class="kick">돌아가신 분의 연금저축·IRP</div><div class="t">그냥 해지하면<br>세금 15%</div><div class="series">상속세 절세 series {SERIES}편</div></div>
{FT(1, False)}</div>""",
f"""<div class="c dk bg-cream">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#a0522d">고객님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:840px"><div class="who">최○○ 고객님</div><div class="say">아버지 연금저축에<br>1억 원이 있대요.<br><span class="mk">어떻게 찾아야 하죠?</span></div></div>
<div class="bub r" style="right:60px;top:690px;width:680px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">6개월 안에<br><span class="hl">승계 또는 사망 인출</span></div></div>
<img class="ch" src="ch/smile-doc.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#a0522d">선택지 보기 →</div>
{FT(2, False)}</div>""",
f"""<div class="c bg-navy">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">세 가지 방법</div><div class="h1" style="margin-top:8px">연금계좌 정리</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#2fa36b">①</div><div class="tx">배우자 계좌 승계<br><span style="color:#1f8a57">지금 세금 없음</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">사망 서류 내고 인출<br><span style="color:#1b5fa8">연금소득세 3~5%</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">그냥 해지<br><span style="color:#c0392b">기타소득세 15%</span></div></div>
</div>
{FT(3, True, '소득세법 제44조②·제129조①, 시행령 제20조의2')}</div>""",
f"""<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:60px;font-weight:900;line-height:1.3;letter-spacing:-2px">아버지 연금계좌를<br>아들도 그대로<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">이어받을 수 있다?</span></div>
<div class="ox x" style="left:60px;top:640px"></div>
<img class="ch" src="ch/wow-none.svg" style="left:470px;top:620px;width:460px">
<div class="note" style="top:1020px">정답은 <b class="hl" style="font-weight:900">X</b>! 계좌 승계는<br><b style="font-weight:900">배우자만</b> 할 수 있습니다</div>
{FT(4, True, '소득세법 제44조②')}</div>""",
f"""<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">잔액 1억 원 한꺼번에 인출 (가상)</div><div class="h1" style="font-size:62px;margin-top:6px">세금 비교</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>사망 인출(5% 기준)</small><b style="color:#2fa36b;font-size:54px">550만</b></div><div class="op">vs</div><div class="bx"><small>그냥 해지(15%)</small><b style="font-size:54px">1,650만</b></div></div>
<div class="total" style="top:610px"><small>지방소득세 포함</small><b>1,100만 원 차이</b><span>나이에 따라 4%·3%면 더 적어요</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e">세액공제받은 납입금·수익 기준<br><b style="color:#e0463c">퇴직금 부분은 따로 계산</b></div>
{FT(5, True, '소득세법 제129조①5호의2·6호나목')}</div>""",
f"""<div class="c bg-sunset">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:34px">놓치면 안 되는</div><div class="h1" style="margin-top:8px">6개월 기한</div></div>
<div class="rows" style="top:390px">
 <div class="row"><div class="ic" style="background:#3d8bff">①</div><div class="tx">배우자 승계 신청<br><span style="color:#1b5fa8">사망한 달 말일부터 6개월</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">②</div><div class="tx">사망 서류 제출<br><span style="color:#1f8a57">사유 확인일부터 6개월</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">상속세 신고<br><span style="color:#c0392b">잔액도 상속재산</span></div></div>
</div>
<div class="abs" style="left:60px;right:60px;top:1060px;font-size:34px;font-weight:800;color:#fff">해지 전에 금융회사와 먼저 상의하세요!</div>
{FT(6, True, '소득세법 시행령 제20조의2①·제100조의2②')}</div>""",
CTA('돌아가신 분의 연금계좌가 있다면,', '<span class="hl">승계·인출 방법</span> 확인!', '2026.12.25'),
]
