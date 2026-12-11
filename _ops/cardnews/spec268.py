import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]

NUM = 268
SLUG = 'land-readjustment-replotting-tax'
CAT = '양도소득세'
DATE = '2026-12-11'
TITLE = '도시개발·구획정리로 땅을 환지받으셨다면 — 환지처분·체비지 충당은 양도가 아닙니다, 다만 권리면적보다 줄어 청산금을 받은 면적은 양도, 늘어난 면적은 공고일 다음 날 새로 취득'
DESC = '도시개발법 등에 따른 환지처분으로 지목·지번이 바뀌거나 공공용지·체비지 같은 보류지로 충당되는 것은 양도로 보지 않습니다. 환지받은 토지의 취득시기는 환지 전 토지의 취득일이지만, 권리면적보다 줄어든 면적은 환지처분 공고일 다음 날 양도한 것으로, 늘어난 면적은 그날 취득한 것으로 봅니다. 소득세법 제88조제1호가목, 시행령 제152조·제162조제1항제9호 기준. 2026-12-11 현행 법령 기준.'
OGDESC = '소득세법 제88조1호가목, 시행령 제152조·제162조①9호'
TAGS = ['환지처분', '체비지', '도시개발', '청산금', '양도소득세', '부산세무사']
ALTS = ['환지처분 양도세 (표지)', '환지처분 양도세 (상담 질문)', '환지처분 양도세 (양도가 아닌 경우)', '환지처분 양도세 (O·X 퀴즈)', '환지처분 양도세 (청산금 계산)', '환지처분 양도세 (취득시기)', '환지처분 양도세 (상담 안내)']

BODY = '''<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
도시개발사업이나 토지구획정리사업 구역에 땅이 있으면, 사업이 끝난 뒤 원래 땅 대신 다른 위치의 땅을 받게 됩니다. 이것을 <b>환지</b>라고 합니다. 땅 위치와 지번이 바뀌니 <b>"땅을 판 것으로 보아 양도세가 나오나요?"</b>라는 질문을 많이 받습니다. 오늘은 환지와 양도소득세 관계를 정리해 드리겠습니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li>환지처분으로 <b>지목·지번이 바뀌거나</b> 땅 일부가 공공용지·<b>체비지(보류지)</b>로 충당되는 것은 <b>양도가 아닙니다</b>.</li><li>환지받은 땅의 취득시기는 <b>환지 전 땅을 산 날</b>입니다. 보유기간이 그대로 이어집니다.</li><li>다만 <b>권리면적보다 줄어든 면적</b>(청산금을 받는 부분)은 환지처분 공고일 다음 날 <b>양도</b>한 것으로, <b>늘어난 면적</b>(청산금을 내는 부분)은 그날 새로 취득한 것으로 봅니다.</li></ol>
<div class="small" style="margin-top:8px">(소득세법 제88조제1호가목, 시행령 제152조·제162조제1항제9호 / 2026-12-11 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"구획정리로 땅이 450㎡로 줄고 청산금 5천만 원을 받았습니다. 세금을 내야 하나요?"</div>

<h2>사례로 먼저 보겠습니다</h2>
<p>백○○ 님(가칭)은 1990년에 산 땅이 도시개발사업 구역에 들어갔습니다. 환지 계획상 권리면적은 500㎡였지만 실제로는 <b>450㎡</b>를 받고, 줄어든 <b>50㎡ 몫으로 청산금 5,000만 원</b>을 받았습니다. 50㎡에 해당하는 취득가액은 1,000만 원으로 계산되었고, 사업용 토지라고 가정합니다.</p>
<p class="small">※ 이해를 돕기 위해 구성한 가상 사례입니다.</p>

<h2>1. 양도로 보지 않는 경우와 보는 경우</h2>
<div class="tbl"><table>
<tr><th>구분</th><th>세법상 취급</th><th>근거</th></tr>
<tr><td>환지처분으로 지목·지번 변경</td><td><b>양도 아님</b></td><td>소득세법 제88조1호가목</td></tr>
<tr><td>공공용지·체비지(보류지)로 충당</td><td><b>양도 아님</b></td><td>같은 목, 시행령 제152조②</td></tr>
<tr><td>환지받은 땅의 취득시기</td><td>환지 전 토지의 취득일</td><td>시행령 제162조①9호</td></tr>
<tr><td>권리면적보다 <b>줄어든</b> 면적</td><td>환지처분 공고일 다음 날 <b>양도</b></td><td>같은 호 단서</td></tr>
<tr><td>권리면적보다 <b>늘어난</b> 면적</td><td>환지처분 공고일 다음 날 <b>취득</b></td><td>같은 호 단서</td></tr>
</table></div>
<p>환지처분이란 사업시행자가 사업을 마친 뒤 종전 토지 대신 구역 안의 다른 토지(또는 건축물 일부와 그 토지 공유지분)로 바꾸어 주는 것을 말하며, 사업에 따른 분할·합병·교환도 포함됩니다(시행령 제152조①). 체비지는 사업비를 토지로 부담하게 하는 땅입니다(같은 조 ②).</p>

<h2>2. 백○○ 님 사례(줄어든 50㎡ 몫)</h2>
<div class="tbl"><table>
<tr><th>구분</th><th>금액(원)</th></tr>
<tr><td>청산금(양도가액)</td><td>50,000,000</td></tr>
<tr><td>해당 면적 취득가액</td><td>△10,000,000</td></tr>
<tr><td>양도차익</td><td>40,000,000</td></tr>
<tr><td>장기보유특별공제(15년 이상 30%)</td><td>△12,000,000</td></tr>
<tr><td>기본공제</td><td>△2,500,000</td></tr>
<tr><td>과세표준</td><td>25,500,000</td></tr>
<tr><td><b>양도소득세(기본세율)</b></td><td><b>2,565,000</b></td></tr>
</table></div>
<p>나머지 450㎡는 양도가 아니므로 세금이 없고, 나중에 팔 때 <b>1990년 취득분으로 보유기간을 계산</b>합니다. 반대로 청산금을 내고 면적이 늘었다면, 늘어난 부분은 <b>환지처분 공고일 다음 날 취득</b>한 것이 되어 나중에 팔 때 그 부분만 보유기간이 짧게 계산됩니다(<a href="/column/96-transfer-acquisition-date.html">칼럼 96</a>).</p>
<p class="small">※ python으로 계산·검산했습니다. 비사업용 토지라면 세율이 10%p 높아질 수 있고(<a href="/column/29-non-business-land.html">칼럼 29</a>), 지방소득세는 별도입니다.</p>

<h2>3. 이렇게 점검하세요</h2>
<ul class="check">
<li>☐ <b>환지처분 공고일</b>과 권리면적·환지면적을 환지확정 자료로 확인했다.</li>
<li>☐ 청산금을 받았다면 공고일 다음 날이 양도일이므로, 그 달 말일부터 <b>2개월 안 예정신고</b>를 챙겼다.</li>
<li>☐ 줄어든 면적에 해당하는 <b>취득가액 안분</b> 근거를 준비했다.</li>
<li>☐ 경계 조정 목적의 토지 교환(20% 이하)도 양도로 보지 않는다는 점을 함께 확인했다(<a href="/column/164-land-exchange-capital-gains.html">칼럼 164</a>).</li>
</ul>
<p>환지 관련 세금은 공고일과 면적 계산이 핵심입니다. 환지확정 통지서를 들고 편하게 상담해 주세요.</p>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>환지처분 공고문·환지확정 통지서</td><td>공고일·권리면적·환지면적</td></tr>
<tr><td>청산금 지급·징수 통지서</td><td>양도가액·취득가액</td></tr>
<tr><td>종전 토지 취득 계약서·등기부</td><td>취득가액·취득일</td></tr>
<tr><td>토지 이용 현황 자료</td><td>사업용·비사업용 판정</td></tr>
</table></div>
''' + _CTA

BASIS = '2026.12.11 현행 법령 기준'
def HD(): return '<div class="ver">2026 Ver.</div><div class="brand"><img src="mark.png">세무법인 인성</div>'
def FT(n, basis=True, law=''): return (f'<div class="basis">{law + " · " if law else ""}{BASIS}</div>' if basis else '') + f'<div class="pg">{n} / 7</div>'

_S217 = runpy.run_path(os.path.join(_D, 'spec217.py'))

CARDS = [
# 1 표지
f'''<div class="c bg-forest">{HD()}
<div class="bokeh" style="left:90px;top:220px;width:120px;height:120px;background:#ffe3b0;opacity:.3"></div>
<div class="bokeh" style="left:860px;top:260px;width:90px;height:90px;background:#9fe0ff;opacity:.35"></div>
<div class="cv-glow"></div>
<img class="ch" src="ch/smile-magnify.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">도시개발·구획정리 환지</div><div class="t">환지는 양도가<br>아니에요</div><div class="series">양도세 절세 series 25편</div></div>
{FT(1, False)}</div>''',
# 2 대화
f'''<div class="c dk bg-sky">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#1b5fa8">고객님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:820px"><div class="who">백○○ 님</div><div class="say">땅이 줄고<br><span class="mk">청산금</span>을 받았는데<br>세금 내나요?</div></div>
<div class="bub r" style="right:60px;top:690px;width:660px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">줄어든 면적만<br><span class="hl">양도로 봐요</span></div></div>
<img class="ch" src="ch/wink-none.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#1b5fa8">기준 보기 →</div>
{FT(2, False)}</div>''',
# 3 목록
f'''<div class="c bg-navy">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">이건 양도가 아니에요</div><div class="h1" style="margin-top:8px">세금 없는 환지</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#e0463c">①</div><div class="tx">환지처분으로<br><span style="color:#c0392b">지목·지번 변경</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">공공용지·체비지<br><span style="color:#1b5fa8">보류지로 충당</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">③</div><div class="tx">경계 조정 교환<br><span style="color:#1f8a57">면적 20% 이하</span></div></div>
</div>
{FT(3, True, '소득세법 제88조1호가·나목, 시행령 제152조')}</div>''',
# 4 OX
f'''<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:62px;font-weight:900;line-height:1.3;letter-spacing:-2px">환지받은 땅의<br>보유기간은<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">환지일부터 다시?</span></div>
<div class="ox x" style="left:60px;top:600px"></div>
<img class="ch" src="ch/wow-none.svg" style="left:470px;top:580px;width:480px">
<div class="note" style="top:1000px">정답은 <b class="hl" style="font-weight:900">X</b>! 환지 전 땅을<br><b style="font-weight:900">산 날부터 이어서</b> 계산해요.</div>
{FT(4, True, '시행령 제162조①9호')}</div>''',
# 5 계산
f'''<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">줄어든 50㎡ · 청산금 5천만 (가상 사례)</div><div class="h1" style="font-size:62px;margin-top:6px">청산금 양도세</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>청산금 − 취득가</small><b style="color:#2fa36b">4,000만</b></div><div class="op">−</div><div class="bx"><small>장특공 30%</small><b style="color:#ff5c8a">1,200만</b></div></div>
<div class="total" style="top:610px"><small>기본공제 후 과세표준 2,550만</small><b>약 256만 원</b><span>나머지 450㎡는 양도 아님</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e"><b style="color:#e0463c">가정</b><br>· 1990년 취득 · 사업용 토지<br>· 지방소득세 별도</div>
{FT(5, True, '소득세법 제95조·제103조·제104조')}</div>''',
# 6 취득시기
f'''<div class="c bg-orange">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#fff3c4;font-size:34px">면적이 달라지면</div><div class="h1" style="margin-top:8px">날짜가 달라요</div></div>
<div class="rows" style="top:390px">
 <div class="row"><div class="ic" style="background:#2fa36b">①</div><div class="tx">권리면적만큼<br><span style="color:#1f8a57">원래 취득일</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">②</div><div class="tx">줄어든 면적<br><span style="color:#c0392b">공고 다음 날 양도</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">③</div><div class="tx">늘어난 면적<br><span style="color:#1b5fa8">공고 다음 날 취득</span></div></div>
</div>
{FT(6, True, '시행령 제162조①9호')}</div>''',
# 7 상담 안내
_S217['CARDS'][6].replace('공익 출연 전에', '환지 통지를 받으셨다면').replace('<span class="hl">기한</span> 확인!', '<span class="hl">공고일</span> 확인!').replace('2026.11.27 현행', '2026.12.11 현행'),
]
