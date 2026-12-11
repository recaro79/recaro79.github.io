import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]

NUM = 302
SLUG = 'gift-from-overseas-parent'
CAT = '증여세'
DATE = '2026-12-11'
TITLE = '해외에 사시는 부모님이 국내 자녀에게 돈을 보내 주셨다면 — 국내 거주 자녀가 증여세 납세의무자, 국내외 모든 증여재산 과세, 증여재산공제 5천만 원 그대로, 외국에서 낸 증여세는 공제, 3개월 안 신고'
DESC = '수증자가 거주자이면 증여자가 해외에 살더라도 국내외 모든 증여재산에 대해 수증자가 증여세를 냅니다(상증법 제4조의2①1호). 거주자가 받는 것이므로 직계존속 증여재산공제 5천만 원(미성년 2천만 원)도 그대로 적용되고, 외국에 있는 재산에 대해 외국에서 증여세를 부과받았다면 그 세액을 공제합니다(제59조). 신고기한은 증여일이 속하는 달의 말일부터 3개월입니다. 2026-12-11 현행 법령 기준.'
OGDESC = '상증법 제4조의2·제53조·제59조·제68조'
TAGS = ['해외부모증여', '해외송금', '거주자수증자', '외국납부세액공제', '증여세신고', '부산세무사']
ALTS = ['해외 부모님 증여 (표지)', '해외 부모님 증여 (상담 질문)', '해외 부모님 증여 (납세의무)', '해외 부모님 증여 (O·X 퀴즈)', '해외 부모님 증여 (계산)', '해외 부모님 증여 (체크포인트)', '해외 부모님 증여 (상담 안내)']

BODY = '''<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
부모님이 미국이나 캐나다 등 해외에 사시면서 국내에 사는 자녀에게 집 살 돈을 보내 주시는 경우가 있습니다. <b>"외국에서 보낸 돈이니 한국 증여세는 없지 않나요?"</b>라는 질문을 받는데, 세금은 <b>받는 사람(수증자)이 어디에 사는지</b>를 기준으로 합니다. 오늘은 해외 부모님께 받는 증여를 정리해 드리겠습니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li>받는 자녀가 <b>국내 거주자</b>이면 부모님이 해외에 사셔도 <b>국내외 모든 증여재산</b>에 대해 자녀가 증여세를 냅니다.</li><li>거주자가 받는 증여이므로 <b>증여재산공제 5천만 원</b>(미성년 2천만 원)이 그대로 적용됩니다.</li><li>외국에 있는 재산에 대해 외국에서 증여세를 부과받았다면 그만큼 <b>외국 납부세액공제</b>를 받고, 신고는 증여일이 속하는 달의 말일부터 <b>3개월</b> 안에 합니다.</li></ol>
<div class="small" style="margin-top:8px">(상속세 및 증여세법 제4조의2·제53조·제59조·제68조 / 2026-12-11 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"미국에 사시는 아버지가 집 사는 데 보태라고 2억 원을 보내 주셨습니다. 한국에서 신고해야 하나요?"</div>

<h2>1. 누가, 무엇에 대해 내나요</h2>
<div class="tbl"><table>
<tr><th>받는 사람(수증자)</th><th>과세 대상</th><th>증여재산공제</th></tr>
<tr><td><b>거주자</b>(국내에 사는 자녀)</td><td>국내·국외의 <b>모든 증여재산</b></td><td>적용(직계존속 5천만 원, 미성년 2천만 원)</td></tr>
<tr><td>비거주자(해외에 사는 자녀)</td><td>국내에 있는 증여재산</td><td>적용 안 됨(<a href="/column/85-gift-to-nonresident-child.html">칼럼 85</a>)</td></tr>
</table></div>
<p class="small">※ 상증법 제4조의2①, 제53조 각 호 외의 부분("거주자가 … 증여를 받은 경우"). 증여자가 해외에 산다는 이유만으로 과세 대상에서 빠지지 않습니다.</p>

<h2>2. 사례 계산</h2>
<div class="tbl"><table>
<tr><th>항목</th><th>내용</th><th>금액(원)</th></tr>
<tr><td>증여재산가액</td><td>아버지(미국 거주)가 송금한 돈</td><td>200,000,000</td></tr>
<tr><td>증여재산공제</td><td>직계존속 → 성년 자녀(10년 안 다른 공제 없음)</td><td>△50,000,000</td></tr>
<tr><td>과세표준</td><td></td><td>150,000,000</td></tr>
<tr><td>산출세액</td><td>1천만 원 + (1억 5천만 − 1억) × 20%</td><td>20,000,000</td></tr>
<tr><td>신고세액공제</td><td>3%</td><td>△600,000</td></tr>
<tr><td><b>납부할 증여세</b></td><td></td><td><b>19,400,000</b></td></tr>
</table></div>
<p class="small">※ 이해를 돕기 위해 구성한 가상 사례이며 python으로 계산·검산했습니다. 외국에서 이 증여에 대해 증여세를 부과받았다면(외국에 있는 재산인 경우) 그 세액 상당액을 산출세액에서 공제합니다(제59조). 공제 방법은 대통령령에서 정합니다.</p>

<h2>3. 놓치기 쉬운 점</h2>
<div class="tbl"><table>
<tr><th>구분</th><th>내용</th></tr>
<tr><td>신고기한</td><td>증여일이 속하는 달의 말일부터 <b>3개월</b> 이내(제68조)</td></tr>
<tr><td>10년 합산</td><td>부모님 두 분(직계존속과 그 배우자)께 10년 안에 받은 증여는 합산(제47조②)</td></tr>
<tr><td>연대납부</td><td>수증자가 거주자이면 원칙적으로 수증자가 납부. 다만 수증자의 주소 불분명·납부 능력 없음 등 사유가 있으면 증여자 연대납부의무(제4조의2⑥)</td></tr>
<tr><td>자금 증빙</td><td>해외 송금 내역, 송금 목적, 부모님 해외 자금 원천 자료를 보관해 두면 나중에 자금출처 확인 때 도움이 됩니다</td></tr>
</table></div>

<h2>4. 확인해 두실 점</h2>
<ul class="check">
<li>☐ 받는 자녀가 세법상 <b>거주자</b>인지(국내 주소·생활 근거) 확인했다.</li>
<li>☐ 최근 10년 동안 부모님께 받은 증여와 <b>공제 사용액</b>을 정리했다(<a href="/column/03-gift-deduction-10year-rule.html">칼럼 03</a>).</li>
<li>☐ 결혼·출산과 관련된 돈이라면 <b>혼인·출산 증여재산공제 1억 원</b>도 검토했다(<a href="/column/02-marriage-birth-gift-deduction.html">칼럼 02</a>).</li>
<li>☐ 외국에서 낸 증여세가 있다면 <b>납부 증명</b>을 받아 두었다.</li>
</ul>
<p>해외에서 들어오는 돈은 송금 기록이 남기 때문에 신고 누락이 드러나기 쉽습니다. 받으시기 전에 신고 방법을 함께 점검해 드리겠습니다.</p>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>해외 송금 수령 내역(외화 입금 확인서)</td><td>증여일·증여재산가액</td></tr>
<tr><td>가족관계증명서·자녀 주민등록표</td><td>관계·거주자 여부</td></tr>
<tr><td>최근 10년 증여 내역</td><td>합산·공제</td></tr>
<tr><td>외국 증여세 신고·납부 자료(있는 경우)</td><td>외국 납부세액공제</td></tr>
</table></div>
''' + _CTA

BASIS = '2026.12.11 현행 법령 기준'
def HD(): return '<div class="ver">2026 Ver.</div><div class="brand"><img src="mark.png">세무법인 인성</div>'
def FT(n, basis=True, law=''): return (f'<div class="basis">{law + " · " if law else ""}{BASIS}</div>' if basis else '') + f'<div class="pg">{n} / 7</div>'

_S217 = runpy.run_path(os.path.join(_D, 'spec217.py'))

CARDS = [
# 1 표지
f'''<div class="c bg-sunset">{HD()}
<div class="bokeh" style="left:90px;top:220px;width:120px;height:120px;background:#ffe3b0;opacity:.3"></div>
<div class="bokeh" style="left:860px;top:260px;width:90px;height:90px;background:#ffd0e0;opacity:.35"></div>
<div class="cv-glow"></div>
<img class="ch" src="ch/smile-wave.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">해외 부모님의 송금</div><div class="t">외국에서 보낸 돈,<br>한국 증여세는?</div><div class="series">증여세 절세 series 17편</div></div>
{FT(1, False)}</div>''',
# 2 대화
f'''<div class="c dk bg-cream">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#a0522d">고객님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:820px"><div class="who">조○○ 님</div><div class="say">미국 사는 아버지가<br><span class="mk">2억 원</span>을 보냈어요.<br>신고해야 하나요?</div></div>
<div class="bub r" style="right:60px;top:690px;width:660px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">국내 거주자면<br><span class="hl">신고 대상</span>이에요</div></div>
<img class="ch" src="ch/smile-doc.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#a0522d">자세히 보기 →</div>
{FT(2, False)}</div>''',
# 3 납세의무
f'''<div class="c bg-forest">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">받는 사람 기준</div><div class="h1" style="margin-top:8px">누가 내나요?</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#2fa36b">①</div><div class="tx">국내 사는 자녀<br><span style="color:#1f8a57">국내외 모든 증여재산</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">증여재산공제<br><span style="color:#1b5fa8">5천만 원 그대로</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">외국에서 낸 증여세<br><span style="color:#c0392b">공제</span></div></div>
</div>
{FT(3, True, '상증법 제4조의2①·제53조·제59조')}</div>''',
# 4 OX
f'''<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:62px;font-weight:900;line-height:1.3;letter-spacing:-2px">부모님이 해외에<br>사시면 한국 증여세는<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">없다?</span></div>
<div class="ox x" style="left:60px;top:600px"></div>
<img class="ch" src="ch/wow-none.svg" style="left:470px;top:580px;width:480px">
<div class="note" style="top:1000px">정답은 <b class="hl" style="font-weight:900">X</b>! 받는 자녀가 <b style="font-weight:900">거주자</b>면<br>한국 증여세 대상이에요.</div>
{FT(4, True, '상증법 제4조의2①1호')}</div>''',
# 5 계산
f'''<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">아버지(미국) → 성년 자녀 2억 원 (가상)</div><div class="h1" style="font-size:62px;margin-top:6px">증여세</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>공제 후</small><b style="color:#2fa36b;font-size:60px">1.5억</b></div><div class="op">→</div><div class="bx"><small>산출세액</small><b style="color:#ff5c8a;font-size:60px">2,000만</b></div></div>
<div class="total" style="top:610px"><small>신고세액공제 3% 차감</small><b>1,940만 원</b><span>3개월 안 신고 기준</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e"><b style="color:#e0463c">세율</b><br>1억 원 이하 10%<br>1억~5억 원 20%</div>
{FT(5, True, '상증법 제53조·제56조·제69조')}</div>''',
# 6 체크포인트
f'''<div class="c bg-night">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:34px">받기 전에 확인</div><div class="h1" style="margin-top:8px">체크포인트</div></div>
<div class="rows" style="top:390px">
 <div class="row"><div class="ic" style="background:#2fa36b">①</div><div class="tx">증여일이 속한 달 말일부터<br><span style="color:#1f8a57">3개월 안 신고</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">부모님 두 분 증여<br><span style="color:#1b5fa8">10년 합산</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">해외 송금 내역<br><span style="color:#c0392b">증빙 보관</span></div></div>
</div>
{FT(6, True, '상증법 제47조②·제68조')}</div>''',
# 7 상담 안내
_S217['CARDS'][6].replace('공익 출연 전에', '송금 받기 전에').replace('<span class="hl">기한</span> 확인!', '<span class="hl">신고</span> 점검!').replace('2026.11.27 현행', '2026.12.11 현행'),
]
