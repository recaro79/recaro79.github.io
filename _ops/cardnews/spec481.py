import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]
CTA = runpy.run_path(os.path.join(_D, 'cta.py'))['CTA']

NUM = 481
SERIES = '71'
SLUG = 'same-household-inherited-house-holding-period-long-term-deduction'
CAT = '양도소득세'
DATE = '2027-01-01'
TITLE = '함께 살던 부모님 집을 상속받아 파신다면 — 비과세 판단 때는 부모님과 함께 산 기간을 합쳐 주지만, 장기보유특별공제율은 상속받은 날부터 다시 셉니다'
DESC = '상속개시 당시 피상속인과 같은 세대였다면 1세대1주택 비과세의 보유·거주기간은 상속 전 함께 보유·거주한 기간을 통산하고(소득세법 시행령 제154조⑧3호), 고가주택 장기보유특별공제 표2 적용 여부(보유기간 중 거주 2년)도 통산해 판정합니다(기재부 재산세제과-720). 그러나 표2의 보유·거주기간별 공제율은 피상속인 기간을 통산하지 않고 상속개시일부터 계산합니다(국세청 사전-2025-법규재산-0506). 또 같은 세대원에게서 상속받은 주택은 원칙적으로 상속주택 특례(시행령 제155조②)를 적용하지 않습니다. 2027-01-01 현행 법령 기준.'
OGDESC = '소득세법 제95조②④, 시행령 제154조⑧3호·제155조②·제159조의4·제160조, 기재부 재산세제과-720, 국세청 사전-2020-법령해석재산-0792·사전-2025-법규재산-0506'
TAGS = ['양도소득세', '상속주택', '동일세대', '장기보유특별공제', '1세대1주택', '부산세무사']
ALTS = ['함께 살던 부모님 집 상속 양도 (표지)', '상속 집 양도 문의 (상담 질문)', '장특 공제율도 합산 O·X 퀴즈', '통산되는 것·안 되는 것 (목록)', '핵심 숫자 (숫자 타일)', '공제율 차이 세액 (계산 예시)', '상속주택 양도 (상담 안내)']

BODY = """<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
부모님과 한집에 살다가 그 집을 상속받은 뒤 파시는 경우, "부모님이 20년 가지고 계셨으니 저도 20년 보유한 것 아니냐"는 질문을 많이 받습니다. 답은 <b>무엇을 판단하느냐에 따라</b> 다릅니다. 비과세 판단과 장기보유특별공제 계산을 나눠 정리해 드립니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li>상속 당시 부모님과 <b>같은 세대</b>였다면, 1세대1주택 <b>비과세</b>의 보유·거주기간은 상속 전 <b>함께 보유·거주한 기간을 합칩니다</b>(시행령 제154조⑧3호).</li><li>12억 원 초과 고가주택의 장기보유특별공제 <b>표2(최대 80%) 적용 여부</b>를 따질 때도 함께 산 기간을 합치지만(기재부 재산세제과-720), <b>공제율은 상속받은 날부터</b> 다시 셉니다(사전-2025-법규재산-0506).</li><li>같은 세대원에게서 상속받은 집은 원칙적으로 <b>상속주택 특례</b>(다른 집 비과세 때 주택 수 제외)가 적용되지 않습니다(시행령 제155조② 단서).</li></ol>
<div class="small" style="margin-top:8px">(소득세법 제95조, 시행령 제154조·제155조·제159조의4·제160조 / 2027-01-01 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"아버지와 15년을 같이 산 아파트를 3년 전에 상속받았습니다. 15억 원에 팔려는데, 아버지가 오래 가지고 계셨으니 장기보유특별공제 80%를 받을 수 있죠?"</div>

<h2>1. 법은 이렇게 정하고 있습니다</h2>
<div class="tbl"><table>
<tr><th>조문</th><th>내용</th></tr>
<tr><td>시행령 제154조⑧3호</td><td>상속받은 주택으로서 상속인과 피상속인이 <b>상속개시 당시 동일세대</b>이면, 상속 전 동일세대로 <b>거주하고 보유한 기간을 통산</b>(1세대1주택 비과세 판정)</td></tr>
<tr><td>소득세법 제95조④</td><td>장기보유특별공제의 보유기간은 그 자산의 <b>취득일부터 양도일까지</b>(상속은 상속개시일이 취득일)</td></tr>
<tr><td>시행령 제159조의4</td><td>표2는 양도일 현재 1세대1주택이고 <b>보유기간 중 거주기간 2년 이상</b>인 경우</td></tr>
<tr><td>시행령 제160조</td><td>12억 원 초과 고가주택은 양도차익 × (양도가액 − 12억 원) ÷ 양도가액만 과세</td></tr>
<tr><td>시행령 제155조② 단서</td><td>상속인과 피상속인이 상속개시 당시 1세대이면, 동거봉양 합가 전부터 보유하던 주택만 상속주택으로 봄</td></tr>
</table></div>

<h2>2. 정부 해석은 이렇습니다</h2>
<div class="tbl"><table>
<tr><th>해석</th><th>내용</th></tr>
<tr><td>기재부 재산세제과-720<br>(2021.8.10.)<br>사전-2020-법령해석재산-0792</td><td>동일세대원에게서 상속받은 1세대1주택(고가주택)의 <b>표2 적용 대상 여부</b>(보유기간 중 거주 2년 이상)를 판정할 때 피상속인과 상속인이 동일세대원으로 보유·거주한 기간을 <b>통산</b></td></tr>
<tr><td>사전-2025-법규재산-0506<br>(2025.6.25.)</td><td>① 표2 적용 여부 판단 시 동일세대원 기간 <b>통산</b> ② 그러나 <b>보유기간·거주기간별 공제율</b>을 계산할 때는 피상속인(증여자)의 기간을 <b>통산하지 않음</b></td></tr>
</table></div>

<h2>3. 가상 사례로 보면</h2>
<p>아버지와 15년 함께 산 아파트(상속 당시 평가액 10억 원)를 상속받아 <b>3년 거주 후</b> 15억 원에 파는 1세대1주택자입니다.</p>
<div class="tbl"><table>
<tr><th>구분</th><th>실제 적용(상속 후 3년 기준)</th><th>잘못 알고 15년 통산</th></tr>
<tr><td>비과세 판단</td><td colspan="2" style="text-align:center">1세대1주택 비과세 대상(12억 원까지), 표2 적용 대상</td></tr>
<tr><td>과세 양도차익(12억 초과분)</td><td colspan="2" style="text-align:center">5억 × 3억 ÷ 15억 = 1억 원</td></tr>
<tr><td>장기보유특별공제율(표2)</td><td>보유 3년 12% + 거주 3년 12% = <b>24%</b></td><td>80%</td></tr>
<tr><td><b>세금(지방소득세 포함)</b></td><td><b>약 1,307만 원</b></td><td>약 150만 원</td></tr>
</table></div>
<p>공제율을 15년으로 잘못 계산해 신고하면 <b>약 1,157만 원</b>을 덜 내게 되어 나중에 가산세와 함께 추징될 수 있습니다.</p>
<p class="small">※ 가상 사례입니다. 세율: 소득세법 제55조①·제104조①, 장기보유특별공제: 제95조② 표2.</p>

<h2>4. 이런 점을 꼭 확인하세요</h2>
<ul>
<li>따로 살던 부모님 집을 상속받았다면 <b>상속개시일부터</b> 보유기간을 새로 셉니다.</li>
<li>같은 세대로 살던 집을 상속받고 <b>본인 집이 따로 있다면</b>, 상속주택 특례가 원칙적으로 안 되니 어느 집을 먼저 팔지 미리 검토하세요(<a href="/column/08-inherited-house-exemption.html">칼럼 08</a>).</li>
<li>보유기간 일반 원칙은 <a href="/column/46-one-house-holding-period.html">칼럼 46</a>을 참고하세요.</li>
</ul>

<h2>5. 챙겨 두실 것</h2>
<ul class="check">
<li>☐ 피상속인·상속인 주민등록초본(동일세대 기간)</li>
<li>☐ 상속세 신고서(상속 당시 평가액 = 취득가액)</li>
<li>☐ 상속 후 본인 거주기간 자료</li>
<li>☐ 다른 주택 보유 현황</li>
</ul>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>주민등록초본</td><td>동일세대 여부, 거주기간</td></tr>
<tr><td>상속 등기·신고서</td><td>취득일·취득가액</td></tr>
<tr><td>매매계약서(예정)</td><td>양도가액, 고가주택 여부</td></tr>
</table></div>
""" + _CTA

BASIS = '2027.01.01 현행 법령 기준'
def HD(): return '<div class="ver">2027 Ver.</div><div class="brand"><img src="mark.png">세무법인 인성</div>'
def FT(n, basis=True, law=''): return (f'<div class="basis">{law + " · " if law else ""}{BASIS}</div>' if basis else '') + f'<div class="pg">{n} / 7</div>'

CARDS = [
f"""<div class="c bg-night">{HD()}
<div class="bokeh" style="left:90px;top:220px;width:120px;height:120px;background:#ffe3b0;opacity:.25"></div>
<div class="bokeh" style="left:860px;top:260px;width:90px;height:90px;background:#c4e0f2;opacity:.3"></div>
<div class="cv-glow"></div>
<img class="ch" src="ch/wow-calc.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">함께 살던 부모님 집 상속</div><div class="t">비과세는 합산,<br>공제율은 새로</div><div class="series">양도세 절세 series {SERIES}편</div></div>
{FT(1, False)}</div>""",
f"""<div class="c dk bg-mint">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#11684a">고객님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:840px"><div class="who">남○○ 고객님</div><div class="say">아버지와 15년 산 집,<br>3년 전 상속받았어요.<br><span class="mk">장특 80% 되죠?</span></div></div>
<div class="bub r" style="right:60px;top:690px;width:680px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">공제율은<br><span class="hl">상속일부터 3년</span>이에요</div></div>
<img class="ch" src="ch/smile-thumb.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#11684a">퀴즈로 확인 →</div>
{FT(2, False)}</div>""",
f"""<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:56px;font-weight:900;line-height:1.3;letter-spacing:-2px">함께 산 부모님 기간은<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">장특 공제율</span>에도<br>합산된다?</div>
<div class="ox x" style="left:60px;top:640px"></div>
<img class="ch" src="ch/wink-none.svg" style="left:470px;top:620px;width:460px">
<div class="note" style="top:1020px">정답은 <b class="hl" style="font-weight:900">X</b>! 공제율은<br><b style="font-weight:900">상속개시일부터</b> 계산해요</div>
{FT(3, True, '사전-2025-법규재산-0506')}</div>""",
f"""<div class="c bg-navy">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">동일세대 상속 주택</div><div class="h1" style="margin-top:8px">합산 O · X</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#2fa36b">O</div><div class="tx">비과세 보유·거주 판정<br><span style="color:#1f8a57">함께 산 기간 합산</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">O</div><div class="tx">표2 적용 여부(거주 2년)<br><span style="color:#1f8a57">합산</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">X</div><div class="tx">표2 공제율 계산<br><span style="color:#c0392b">상속개시일부터</span></div></div>
</div>
{FT(4, True, '시행령 제154조⑧3호, 재산세제과-720')}</div>""",
f"""<div class="c bg-forest">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="font-size:34px;color:#fff3b0">표2 공제율</div><div class="h1" style="margin-top:8px">숫자로 기억</div></div>
<div class="tiles" style="top:390px">
 <div class="tile t-blue"><div class="who">보유 1년당</div><div class="amt" style="font-size:50px">4%</div></div>
 <div class="tile t-green"><div class="who">거주 1년당</div><div class="amt" style="font-size:50px">4%</div></div>
 <div class="tile t-orange"><div class="who">최대</div><div class="amt" style="font-size:50px">80%</div></div>
 <div class="tile t-violet"><div class="who">보유 시작</div><div class="amt" style="font-size:50px">3년부터</div></div>
</div>
<div class="abs" style="left:60px;right:60px;top:1060px;font-size:32px;font-weight:800;color:#fff">상속 주택은 상속일부터 셉니다</div>
{FT(5, True, '소득세법 제95조② 표2·④')}</div>""",
f"""<div class="c dk bg-sky">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#1b5fa8">15억 양도 · 과세차익 1억 (가상)</div><div class="h1" style="font-size:62px;margin-top:6px">공제율 차이</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>실제 24%</small><b style="font-size:50px">1,307만</b></div><div class="op">vs</div><div class="bx"><small>착각 80%</small><b style="font-size:54px">150만</b></div></div>
<div class="total" style="top:610px"><small>잘못 신고하면 덜 낸 세금</small><b>약 1,157만 원</b><span>지방소득세 포함 · 가산세 별도</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e">상속 후 거주기간도<br><b style="color:#e0463c">꼭 챙기세요!</b></div>
{FT(6, True, '소득세법 제55조①·제95조②, 시행령 제160조')}</div>""",
CTA('상속받은 집을 파신다면,', '<span class="hl">보유기간 계산</span>부터 확인해요!', '2027.01.01').replace('2026 Ver.', '2027 Ver.'),
]
