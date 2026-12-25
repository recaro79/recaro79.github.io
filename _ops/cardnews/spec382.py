import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]
CTA = runpy.run_path(os.path.join(_D, 'cta.py'))['CTA']

NUM = 382
SLUG = 'farmland-in-kind-contribution-farming-corporation-carryover'
CAT = '양도소득세'
DATE = '2026-12-25'
TITLE = '농지를 영농조합법인·농업회사법인에 현물출자하신다면 — 2026년부터 양도세 "감면"이 아니라 "이월과세", 2027년부터는 적용 기한도 없어집니다(4년 이상 경작 농업인, 3년 안 지분 절반 처분 시 추징)'
DESC = '조세특례제한법 제66조제7항·제68조제3항에 따라 농지 소재지 등에 거주하며 4년 이상 직접 경작한 농업인이 농지·초지·농업용 부동산을 영농조합법인이나 농업회사법인(농지법상 농업법인)에 현물출자하면 양도세를 이월과세합니다. 2026.1.1. 이후 출자분부터 감면에서 이월과세로 바뀌었고, 2026.12.22. 개정으로 2027.1.1.부터 "2026년 12월 31일 이전" 기한이 삭제됩니다. 2026-12-25 현행 법령 기준.'
OGDESC = '조세특례제한법 제2조①6호·제66조⑦~⑩·제68조③, 시행령 제63조④⑤⑨⑩⑫⑬⑭·제65조⑤, 부칙(2025.12.23. 제37조), 2026.12.22. 개정'
TAGS = ['현물출자', '영농조합법인', '농업회사법인', '이월과세', '농지양도세', '부산세무사']
ALTS = ['농지 현물출자 이월과세 (표지)', '농지 현물출자 이월과세 (상담 질문)', '농지 현물출자 이월과세 (요건)', '농지 현물출자 이월과세 (O·X 퀴즈)', '농지 현물출자 이월과세 (세금 예시)', '농지 현물출자 이월과세 (주의할 점)', '농지 현물출자 이월과세 (상담 안내)']

BODY = """<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
농사를 규모 있게 하시려고 가족이나 이웃과 <b>영농조합법인</b>·<b>농업회사법인</b>을 만들고, 가지고 계신 농지를 법인에 <b>현물출자</b>(땅을 내고 지분을 받는 것)하시는 경우가 많습니다. 세법에서는 현물출자도 법인에 <b>판 것(양도)</b>으로 보기 때문에 원래는 양도소득세가 나옵니다. 다만 일정한 농업인이라면 <b>양도세를 지금 내지 않고 미뤄 주는 "이월과세"</b>를 받을 수 있습니다. <b>2026년부터 제도가 바뀌었으니</b> 꼭 확인하세요.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li><b>2026.1.1. 이후</b> 현물출자분부터 양도세 <b>감면</b>이 아니라 <b>이월과세</b>입니다. 출자할 때는 양도세를 내지 않고, 나중에 <b>법인이 그 땅을 팔 때 법인세로</b> 냅니다.</li><li>대상은 농지 등 소재지(또는 연접 시·군·구, 직선 30km 이내)에 살면서 <b>4년 이상 직접 경작</b>한 농업인입니다.</li><li>출자일부터 <b>3년 안에 받은 지분의 50% 이상</b>을 처분하면 이월과세액을 이자와 함께 양도세로 냅니다. 기한(2026.12.31.)은 2026.12.22. 개정으로 <b>2027.1.1.부터 삭제</b>됩니다.</li></ol>
<div class="small" style="margin-top:8px">(조세특례제한법 제2조제1항제6호·제66조제7항~제10항·제68조제3항, 시행령 제63조·제65조, 법률 제21223호 부칙 제37조, 2026.12.22. 개정 조특법 / 2026-12-25 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"아들과 농업회사법인을 만들어 제 논을 법인에 현물출자하려고 합니다. 예전에는 양도세를 감면해 줬다던데 지금도 똑같나요?"</div>

<h2>1. 요건</h2>
<div class="tbl"><table>
<tr><th>요건</th><th>내용</th><th>근거</th></tr>
<tr><td>출자하는 사람</td><td>「농업·농촌 및 식품산업 기본법」상 농업인으로, 농지 등 소재지 시·군·구, 연접 시·군·구 또는 <b>직선거리 30km 이내</b>에 거주하면서 <b>4년 이상 직접 경작</b>한 분</td><td>시행령 제63조④</td></tr>
<tr><td>출자하는 재산</td><td>① 농지 또는 초지조성허가를 받은 초지<br>② 농작물재배업·축산업·임업에 직접 쓰는 부동산</td><td>조특법 제66조⑦</td></tr>
<tr><td>받는 법인</td><td>농어업경영정보를 등록한 <b>영농조합법인</b>, 또는 <b>농업회사법인</b>(농지법상 농업법인으로 한정)</td><td>조특법 제66조①⑦, 제68조③</td></tr>
<tr><td>농지 범위</td><td>실제로 경작하는 전·답과 농막·퇴비사·양수장·농로·수로 등. 도시지역 주거·상업·공업지역에 편입된 지 3년이 지난 농지 등 <b>자경농지 감면 제외 농지는 빠짐</b></td><td>시행령 제63조⑤, 제66조④</td></tr>
<tr><td>신청</td><td>과세표준신고 때 <b>이월과세적용신청서</b>(농어업경영체 등록확인서·현물출자계약서 사본 첨부)를 <b>법인과 함께</b> 제출</td><td>시행령 제63조⑩, 제65조⑤</td></tr>
</table></div>
<p class="small">※ 경작기간을 셀 때 농업·부동산임대업 등을 뺀 <b>사업소득금액과 총급여액의 합계가 3,700만 원 이상</b>인 해 등은 경작한 기간에서 빠집니다(시행령 제63조⑭). 2025.12.31. 이전에 현물출자한 분은 종전 감면 규정을 따릅니다(법률 제21223호 부칙 제37조).</p>

<h2>2. 이월과세란? (가상 사례)</h2>
<p>1억 원에 산 논을 10년 이상 경작하다 시가 <b>4억 원</b>으로 농업회사법인에 현물출자한다고 가정합니다(필요경비 없음, 현행 세율 기준).</p>
<div class="tbl"><table>
<tr><th>구분</th><th>금액</th></tr>
<tr><td>양도차익</td><td>4억 − 1억 = 3억 원</td></tr>
<tr><td>장기보유특별공제(10년, 20%)</td><td>6,000만 원</td></tr>
<tr><td>과세표준</td><td>3억 − 6,000만 − 기본공제 250만 = 2억 3,750만 원</td></tr>
<tr><td>양도소득 산출세액 상당액</td><td>2억 3,750만 × 38% − 1,994만 = <b>7,031만 원</b></td></tr>
<tr><td>출자하실 때 내실 양도세</td><td><b>0원</b>(이월과세)</td></tr>
<tr><td>나중에 법인이 이 논을 팔 때</td><td>법인이 <b>7,031만 원</b>을 법인세로 납부</td></tr>
</table></div>
<p class="small">※ python으로 계산·검산한 가상 사례입니다. 이월과세액은 출자한 해에 다른 양도자산이 없다고 보아 계산한 양도소득 산출세액 상당액입니다(조특법 제2조①6호). 감면이 아니라 <b>세금을 법인 단계로 넘기는 것</b>이므로, 법인 지분을 가진 가족 모두가 이 부담을 알고 계셔야 합니다.</p>

<h2>3. 주의할 점 — 3년 안 지분 처분</h2>
<ul>
<li>이월과세를 받은 분이 현물출자로 받은 지분의 <b>50% 이상을 출자일부터 3년 안에 처분</b>하면, 처분일이 속하는 달의 말일부터 <b>2개월 안에</b> 이월과세액(법인이 이미 낸 세액 제외)을 <b>양도소득세로 납부</b>해야 합니다(조특법 제66조⑨).</li>
<li>이때 당초 양도세 예정신고 납부기한 다음 날부터 납부일까지의 <b>이자상당액</b>이 더해집니다(같은 조 ⑩, 시행령 제63조⑨).</li>
<li>다만 현물출자 전 직접 사용한 기간과 출자 후 지분 처분일까지의 기간을 합해 <b>8년 이상</b>이면 이 추징을 하지 않습니다(시행령 제63조⑬). 상속받은 부동산은 피상속인이 사용한 기간도 합산합니다.</li>
</ul>
<p class="small">※ 2026.12.22. 공포된 개정 조특법으로 제66조⑦·제68조③의 "2026년 12월 31일 이전" 문구가 삭제되어(2027.1.1. 시행) 2027년 이후 현물출자도 이월과세를 받을 수 있습니다. 같은 개정으로 영농조합법인 법인세 면제·배당소득 비과세 기한도 삭제되고 준조합원 배당 규정이 신설되었습니다.</p>

<h2>4. 챙겨 두실 것</h2>
<ul class="check">
<li>☐ <b>농지원부(농업경영체 등록)·주민등록초본</b>으로 4년 이상 경작·거주 요건을 확인하세요.</li>
<li>☐ 현물출자 가액은 <b>감정평가</b>로 정하는 것이 안전합니다(가액이 낮거나 높으면 부당행위·증여 문제가 생길 수 있습니다).</li>
<li>☐ 법인이 <b>농어업경영체 등록</b>을 마쳤는지, 농업회사법인이라면 <b>농지법상 농업법인</b>인지 확인하세요.</li>
<li>☐ 현물출자에 대한 <b>양도소득세 신고 때 법인과 함께</b> 이월과세적용신청서를 내세요.</li>
<li>☐ 출자 후 <b>3년 안에 지분을 넘기실 계획</b>이 있다면 미리 상담하세요.</li>
<li>☐ 출자 대신 직접 파시는 경우는 <a href="/column/26-farmland-8year-exemption.html">칼럼 26(8년 자경농지 감면)</a>을 보세요.</li>
</ul>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>토지 등기부·취득 계약서</td><td>취득일·취득가액</td></tr>
<tr><td>농지원부·주민등록초본·소득 자료</td><td>경작기간·거주지·3,700만 원 기준</td></tr>
<tr><td>법인 정관·등기부·농어업경영체 등록확인서</td><td>법인 요건</td></tr>
<tr><td>현물출자계약서·감정평가서</td><td>출자 가액</td></tr>
</table></div>
""" + _CTA

BASIS = '2026.12.25 현행 법령 기준'
def HD(): return '<div class="ver">2026 Ver.</div><div class="brand"><img src="mark.png">세무법인 인성</div>'
def FT(n, basis=True, law=''): return (f'<div class="basis">{law + " · " if law else ""}{BASIS}</div>' if basis else '') + f'<div class="pg">{n} / 7</div>'

CARDS = [
f"""<div class="c bg-night">{HD()}
<div class="bokeh" style="left:90px;top:220px;width:120px;height:120px;background:#d4f5c4;opacity:.25"></div>
<div class="bokeh" style="left:860px;top:260px;width:90px;height:90px;background:#bfe3ff;opacity:.3"></div>
<div class="cv-glow"></div>
<img class="ch" src="ch/wink-doc.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">농지를 농업법인에 현물출자</div><div class="t">2026년부터<br>감면 → 이월과세</div><div class="series">양도세 절세 series 46편</div></div>
{FT(1, False)}</div>""",
f"""<div class="c dk bg-cream">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#a0522d">고객님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:840px"><div class="who">정○○ 고객님</div><div class="say">아들과 만든 법인에<br>논을 현물출자해요.<br><span class="mk">예전처럼 감면되나요?</span></div></div>
<div class="bub r" style="right:60px;top:690px;width:680px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">이제는 감면이 아니라<br><span class="hl">이월과세</span>예요</div></div>
<img class="ch" src="ch/smile-thumb.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#a0522d">요건 보기 →</div>
{FT(2, False)}</div>""",
f"""<div class="c bg-navy">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">영농조합·농업회사법인</div><div class="h1" style="margin-top:8px">이월과세 요건</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#2fa36b">①</div><div class="tx">소재지·30km 이내 거주<br><span style="color:#1f8a57">4년 이상 직접 경작</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">농지·초지·<br><span style="color:#1b5fa8">농업용 부동산</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">법인과 함께<br><span style="color:#c0392b">이월과세 신청</span></div></div>
</div>
{FT(3, True, '조특법 제66조⑦·제68조③, 시행령 제63조④')}</div>""",
f"""<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:60px;font-weight:900;line-height:1.3;letter-spacing:-2px">이월과세를 받으면<br>양도세가 아예<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">사라진다?</span></div>
<div class="ox x" style="left:60px;top:640px"></div>
<img class="ch" src="ch/wow-none.svg" style="left:470px;top:620px;width:460px">
<div class="note" style="top:1020px">정답은 <b class="hl" style="font-weight:900">X</b>! 법인이 그 땅을 팔 때<br><b style="font-weight:900">법인세로 대신 냅니다.</b></div>
{FT(4, True, '조특법 제2조①6호')}</div>""",
f"""<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">1억 취득 → 4억 현물출자, 10년 보유 (가상)</div><div class="h1" style="font-size:62px;margin-top:6px">세금은 언제?</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>출자할 때</small><b style="color:#2fa36b;font-size:54px">0원</b></div><div class="op">→</div><div class="bx"><small>법인이 팔 때</small><b style="color:#e0463c;font-size:54px">7,031만</b></div></div>
<div class="total" style="top:610px"><small>이월과세액(산출세액 상당)</small><b>7,031만 원</b><span>장기보유공제 20%·기본공제 반영</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e">2027년부터<br><b style="color:#e0463c">적용 기한 삭제</b></div>
{FT(5, True, '조특법 제66조⑦, 2026.12.22. 개정')}</div>""",
f"""<div class="c bg-sunset">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:34px">출자 후 3년</div><div class="h1" style="margin-top:8px">주의할 점</div></div>
<div class="rows" style="top:390px">
 <div class="row"><div class="ic" style="background:#e0463c">①</div><div class="tx">3년 안 지분<br><span style="color:#c0392b">50% 이상 처분</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">2개월 안 양도세<br><span style="color:#1b5fa8">+ 이자상당액</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">③</div><div class="tx">사용기간 합 8년 이상<br><span style="color:#1f8a57">추징 안 함</span></div></div>
</div>
<div class="abs" style="left:60px;right:60px;top:1060px;font-size:34px;font-weight:800;color:#fff">지분 넘기기 전 꼭 상담하세요!</div>
{FT(6, True, '조특법 제66조⑨⑩, 시행령 제63조⑬')}</div>""",
CTA('농지를 법인에 내신다면,', '<span class="hl">이월과세</span> 신청!', '2026.12.25'),
]
