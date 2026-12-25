import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]
CTA = runpy.run_path(os.path.join(_D, 'cta.py'))['CTA']

NUM = 389
SLUG = 'unidentified-creditor-loan-interest-nondeductible'
CAT = '법인세'
DATE = '2026-12-25'
TITLE = '급하게 빌린 사채, 빌려준 사람을 밝히지 못하면 — 이자는 법인 비용이 안 되고(채권자불분명 사채이자 손금불산입) 대표님 상여로 처분됩니다, 이자 지급 때 25% 원천징수도 챙기세요'
DESC = '법인세법 제28조제1항제1호와 시행령 제51조에 따라 채권자의 주소·성명을 확인할 수 없거나, 채권자의 능력·자산상태로 보아 빌려준 것으로 인정되지 않거나, 금전거래 사실·내용이 불분명한 차입금의 이자(알선수수료·사례금 포함)는 손금에 산입하지 않습니다. 시행령 제106조에 따라 그 이자의 원천징수세액 상당액은 기타사외유출, 나머지는 귀속이 불분명하면 대표자 상여로 처분합니다. 개인에게 지급하는 사채이자(비영업대금의 이익)의 원천징수세율은 25%입니다. 2026-12-25 현행 법령 기준.'
OGDESC = '법인세법 제28조제1항제1호, 시행령 제51조제1항·제106조제1항, 소득세법 제129조제1항제1호나목'
TAGS = ['법인세', '사채이자', '손금불산입', '대표자상여', '원천징수', '부산세무사']
ALTS = ['채권자불분명 사채이자 (표지)', '채권자불분명 사채이자 (상담 질문)', '채권자불분명 사채이자 (해당하는 경우)', '채권자불분명 사채이자 (O·X 퀴즈)', '채권자불분명 사채이자 (세금 예시)', '채권자불분명 사채이자 (챙길 것)', '채권자불분명 사채이자 (상담 안내)']

BODY = """<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
은행 대출이 막혀 <b>지인이나 사채업자에게 급하게 돈을 빌리는</b> 법인이 있습니다. 이자를 꼬박꼬박 냈으니 당연히 비용이라고 생각하시지만, <b>빌려준 사람이 누구인지, 정말 빌려준 것인지</b>를 밝히지 못하면 그 이자는 <b>법인 비용으로 인정되지 않고</b>, 대표님 <b>상여</b>로 처분되어 소득세까지 생길 수 있습니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li>채권자의 <b>주소·성명을 확인할 수 없거나</b>, 채권자의 <b>능력·자산상태로 보아 빌려준 것으로 볼 수 없거나</b>, <b>금전거래 사실·내용이 불분명</b>한 차입금의 이자는 손금불산입합니다.</li><li>손금불산입한 이자 중 <b>원천징수세액 상당액은 기타사외유출</b>, 나머지는 귀속이 불분명하면 <b>대표자 상여</b>로 처분합니다.</li><li>개인에게 사채이자를 줄 때는 <b>25% 원천징수</b>(비영업대금의 이익)를 해야 하고, 채권자 신분·이체 내역·차용증을 꼭 남겨 두셔야 합니다.</li></ol>
<div class="small" style="margin-top:8px">(법인세법 제28조제1항제1호, 시행령 제51조제1항·제106조제1항, 소득세법 제129조제1항제1호나목 / 2026-12-25 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"작년에 거래처 소개로 사채 1억 원을 빌려 매달 이자를 현금으로 드렸습니다. 빌려주신 분이 신분을 밝히기 싫어하셔서 차용증도 없는데, 이자를 비용으로 넣어도 될까요?"</div>

<h2>1. 채권자가 불분명한 사채이자란?</h2>
<div class="tbl"><table>
<tr><th>해당하는 차입금</th><th>근거</th></tr>
<tr><td>① 채권자의 <b>주소와 성명을 확인할 수 없는</b> 차입금</td><td>시행령 제51조①1호</td></tr>
<tr><td>② 채권자의 <b>능력과 자산상태로 보아</b> 금전을 빌려준 것으로 인정할 수 없는 차입금</td><td>시행령 제51조①2호</td></tr>
<tr><td>③ 채권자와의 <b>금전거래 사실과 거래 내용이 불분명</b>한 차입금</td><td>시행령 제51조①3호</td></tr>
</table></div>
<p class="small">※ 이자뿐 아니라 사채를 빌리면서 준 <b>알선수수료·사례금</b> 등도 포함됩니다. 다만 거래일 현재 주민등록표로 거주 사실이 확인된 채권자가 돈을 돌려받은 뒤 소재불명이 된 경우의 이자는 제외됩니다(시행령 제51조① 단서).</p>

<h2>2. 세무상 어떻게 처리되나요?</h2>
<div class="tbl"><table>
<tr><th>구분</th><th>처리</th><th>근거</th></tr>
<tr><td>법인세</td><td>이자 전액 <b>손금불산입</b>(비용 불인정)</td><td>법인세법 제28조①1호</td></tr>
<tr><td>원천징수세액 상당액</td><td><b>기타사외유출</b></td><td>시행령 제106조①3호라목</td></tr>
<tr><td>나머지 금액</td><td>귀속이 불분명하면 <b>대표자 상여</b>(대표님 근로소득)</td><td>시행령 제106조①1호 단서</td></tr>
<tr><td>이자 지급 시 원천징수</td><td>개인에게 주는 사채이자(비영업대금의 이익)는 <b>25%</b></td><td>소득세법 제129조①1호나목</td></tr>
</table></div>

<h2>3. 세금 예시 (가상 사례)</h2>
<p>사채 1억 원에 연 이자 <b>1,200만 원</b>을 지급하면서 25% 원천징수(<b>300만 원</b>)를 했지만, 채권자를 밝히지 못했다고 가정합니다(법인 과세표준 2억 원 이하).</p>
<div class="tbl"><table>
<tr><th>구분</th><th>금액</th></tr>
<tr><td>손금불산입 이자</td><td>1,200만 원</td></tr>
<tr><td>법인세 증가(10%)</td><td><b>120만 원</b>(지방소득세 별도)</td></tr>
<tr><td>기타사외유출(원천징수세액 상당)</td><td>300만 원</td></tr>
<tr><td>대표자 상여 처분</td><td><b>900만 원</b> → 대표님 근로소득에 더해짐</td></tr>
</table></div>
<p class="small">※ python으로 계산·검산한 가상 사례입니다. 대표자 상여가 되면 그 금액에 대한 대표님 소득세(법인의 원천징수)가 추가로 생깁니다. 법인세율은 과세표준 2억 원 이하 10%, 200억 원 이하 20%입니다(법인세법 제55조). 세무조사에서 확인되면 과소신고 가산세 등도 붙을 수 있습니다.</p>

<h2>4. 챙겨 두실 것</h2>
<ul class="check">
<li>☐ 돈을 빌릴 때 <b>채권자의 성명·주소·연락처</b>와 <b>차용증(금액·이자율·기간)</b>을 받아 두세요.</li>
<li>☐ 원금·이자는 <b>계좌이체</b>로 주고받으세요. 현금 지급은 거래 사실을 입증하기 어렵습니다.</li>
<li>☐ 개인 채권자에게 이자를 줄 때 <b>25% 원천징수</b>(지방소득세 별도)를 하고 다음 달 10일까지 신고·납부하세요.</li>
<li>☐ 대표님이 회사에 빌려준 돈의 이자는 <a href="/column/223-ceo-loan-to-company-interest.html">칼럼 223</a>을, 회삿돈 유출의 대표자 상여는 <a href="/column/203-unreported-sales-deemed-bonus-representative.html">칼럼 203</a>을 보세요.</li>
</ul>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>차용증·금전소비대차계약서</td><td>채권자·금액·이자율</td></tr>
<tr><td>원금 입금·이자 지급 이체 내역</td><td>금전거래 사실</td></tr>
<tr><td>이자소득 원천징수 신고서</td><td>원천징수 이행 여부</td></tr>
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
<img class="ch" src="ch/wow-magnify.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">빌려준 사람을 못 밝히면</div><div class="t">사채 이자,<br>비용이 안 됩니다</div><div class="series">법인세 절세 series 24편</div></div>
{FT(1, False)}</div>""",
f"""<div class="c dk bg-cream">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#a0522d">대표님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:840px"><div class="who">오○○ 대표님</div><div class="say">사채 1억 원 이자를<br>현금으로 드렸어요.<br><span class="mk">비용 처리되나요?</span></div></div>
<div class="bub r" style="right:60px;top:690px;width:680px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">채권자를 못 밝히면<br><span class="hl">비용 불인정</span></div></div>
<img class="ch" src="ch/smile-thumb.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#a0522d">해당 여부 →</div>
{FT(2, False)}</div>""",
f"""<div class="c bg-navy">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">채권자불분명 사채이자</div><div class="h1" style="margin-top:8px">이런 차입금</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#e0463c">①</div><div class="tx">채권자 주소·성명<br><span style="color:#c0392b">확인 불가</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">채권자 능력·자산상<br><span style="color:#1b5fa8">빌려줄 수 없는 사람</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">③</div><div class="tx">금전거래 사실·내용<br><span style="color:#1f8a57">불분명</span></div></div>
</div>
{FT(3, True, '법인세법 시행령 제51조①')}</div>""",
f"""<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:60px;font-weight:900;line-height:1.3;letter-spacing:-2px">비용이 안 된 이자는<br>법인세만 더 내면<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">끝이다?</span></div>
<div class="ox x" style="left:60px;top:640px"></div>
<img class="ch" src="ch/wow-none.svg" style="left:470px;top:620px;width:460px">
<div class="note" style="top:1020px">정답은 <b class="hl" style="font-weight:900">X</b>! 원천징수세액 외 나머지는<br><b style="font-weight:900">대표자 상여</b>로 처분돼요.</div>
{FT(4, True, '법인세법 시행령 제106조①')}</div>""",
f"""<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">연 이자 1,200만 원, 25% 원천징수 (가상)</div><div class="h1" style="font-size:62px;margin-top:6px">세금 예시</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>법인세 증가</small><b style="font-size:54px">120만</b></div><div class="op">+</div><div class="bx"><small>대표자 상여</small><b style="color:#e0463c;font-size:54px">900만</b></div></div>
<div class="total" style="top:610px"><small>손금불산입 이자</small><b>1,200만 원</b><span>원천징수 300만 원은 기타사외유출</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e">상여 900만 원에<br><b style="color:#e0463c">대표님 소득세 추가</b></div>
{FT(5, True, '법인세법 제28조①1호·제55조')}</div>""",
f"""<div class="c bg-sunset">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:34px">돈 빌릴 때부터</div><div class="h1" style="margin-top:8px">챙기실 것</div></div>
<div class="rows" style="top:390px">
 <div class="row"><div class="ic" style="background:#3d8bff">①</div><div class="tx">채권자 신분·<br><span style="color:#1b5fa8">차용증</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">②</div><div class="tx">원금·이자<br><span style="color:#1f8a57">계좌이체</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">개인 채권자 이자<br><span style="color:#c0392b">25% 원천징수</span></div></div>
</div>
<div class="abs" style="left:60px;right:60px;top:1060px;font-size:34px;font-weight:800;color:#fff">현금 이자는 입증이 어려워요!</div>
{FT(6, True, '소득세법 제129조①1호나목')}</div>""",
CTA('사채를 쓰셨다면,', '<span class="hl">채권자 증빙</span> 확인!', '2026.12.25'),
]
