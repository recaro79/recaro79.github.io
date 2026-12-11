import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]

NUM = 271
SLUG = 'venture-stock-option-tax-benefits'
CAT = '종합소득세'
DATE = '2026-12-11'
TITLE = '벤처기업 스톡옵션을 행사하셨다면 — 행사이익 연 2억 원(회사별 누적 5억 원)까지 비과세, 나머지 세금은 5년에 나눠 내거나, 적격 스톡옵션은 팔 때 양도세로(2027년 말까지 부여분)'
DESC = '벤처기업 임직원이 2027년 12월 31일 이전에 부여받은 주식매수선택권을 행사해 얻은 이익(행사 당시 시가 − 실제 매수가액)은 연 2억 원, 벤처기업별 누적 5억 원까지 소득세를 비과세합니다. 비과세를 넘는 부분은 원천징수 없이 확정신고하고 관련 세액의 5분의 4를 다음 4년간 나눠 낼 수 있습니다. 전체 행사가액 5억 원 이하 등 요건을 갖춘 적격주식매수선택권은 행사 때 과세하지 않고 주식을 팔 때 양도소득세로 과세받을 수도 있습니다. 조세특례제한법 제16조의2~제16조의4 기준. 2026-12-11 현행 법령 기준.'
OGDESC = '조세특례제한법 제16조의2·제16조의3·제16조의4'
TAGS = ['스톡옵션세금', '주식매수선택권', '벤처기업', '비과세', '분할납부', '부산세무사']
ALTS = ['벤처 스톡옵션 세금 (표지)', '벤처 스톡옵션 세금 (상담 질문)', '벤처 스톡옵션 세금 (세 가지 특례)', '벤처 스톡옵션 세금 (O·X 퀴즈)', '벤처 스톡옵션 세금 (계산)', '벤처 스톡옵션 세금 (적격 스톡옵션)', '벤처 스톡옵션 세금 (상담 안내)']

BODY = '''<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
스타트업·벤처기업에 다니시는 분들이 스톡옵션(주식매수선택권)을 행사할 때 가장 걱정하시는 것이 세금입니다. <b>"주식은 아직 팔지도 않았는데 행사만 해도 세금이 나오나요?"</b> 원칙적으로는 행사할 때 이익에 소득세가 붙지만, 벤처기업 스톡옵션은 <b>비과세·분할납부·양도세 과세</b> 세 가지 특례가 있습니다. 오늘은 그 내용을 정리해 드리겠습니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li>벤처기업 임직원이 <b>2027년 12월 31일까지 부여받은</b> 스톡옵션 행사이익은 <b>연 2억 원</b>(회사별 누적 <b>5억 원</b>)까지 소득세가 없습니다.</li><li>비과세를 넘는 행사이익은 신청하면 원천징수 없이 다음 해 5월 확정신고하고, 관련 세액의 <b>5분의 4를 그 다음 4년간 나눠</b> 낼 수 있습니다.</li><li>전체 행사가액 <b>5억 원 이하</b> 등 요건을 갖춘 <b>적격 스톡옵션</b>은 행사 때 과세하지 않고 <b>주식을 팔 때 양도소득세</b>로 낼 수 있습니다.</li></ol>
<div class="small" style="margin-top:8px">(조세특례제한법 제16조의2·제16조의3·제16조의4 / 2026-12-11 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"스톡옵션을 행사하면 4억 원 이익인데, 세금을 한꺼번에 내야 하나요?"</div>

<h2>사례로 먼저 보겠습니다</h2>
<p>문○○ 님(가칭)은 벤처기업 연구원으로, 회사에서 「벤처기업육성에 관한 특별법」에 따라 부여받은 스톡옵션 <b>1만 주</b>(행사가격 1주당 1만 원)를 2026년에 행사합니다. 행사 당시 1주 시가는 <b>5만 원</b>입니다.</p>
<p class="small">※ 이해를 돕기 위해 구성한 가상 사례입니다.</p>

<h2>1. 세 가지 특례</h2>
<div class="tbl"><table>
<tr><th>특례</th><th>내용</th><th>근거</th></tr>
<tr><td>① 비과세</td><td>행사이익 중 <b>연 2억 원</b>까지 소득세 비과세, 벤처기업별 누적 <b>5억 원</b> 한도. 벤처기업육성법에 따른 스톡옵션(코넥스상장기업은 상법상 스톡옵션 포함), 퇴직 후 행사 포함</td><td>조특법 제16조의2</td></tr>
<tr><td>② 납부특례</td><td>비과세 초과분은 신청 시 원천징수 없이 확정신고. 관련 세액의 4/5는 다음 4년간 1/4씩 납부. 차액을 현금으로 받으면 제외</td><td>제16조의3</td></tr>
<tr><td>③ 과세특례(적격)</td><td>요건을 갖추고 신청하면 행사 때 과세하지 않고, 주식 <b>양도 때 양도소득세</b>로 과세. 부여 당시 시가보다 싸게 산 이익은 행사 때 과세</td><td>제16조의4</td></tr>
</table></div>
<p>세 특례 모두 <b>2027년 12월 31일 이전에 부여받은</b> 스톡옵션에 적용됩니다. 특례가 없으면 행사이익은 재직 중 행사 시 근로소득, 퇴직 후 행사 시 기타소득으로 과세됩니다.</p>

<h2>2. 문○○ 님 사례 계산(①+②)</h2>
<div class="tbl"><table>
<tr><th>구분</th><th>계산</th><th>금액(원)</th></tr>
<tr><td>행사이익</td><td>(시가 50,000 − 행사가 10,000) × 10,000주</td><td>400,000,000</td></tr>
<tr><td>비과세</td><td>연 2억 원 한도</td><td>△200,000,000</td></tr>
<tr><td>과세 대상 행사이익</td><td></td><td><b>200,000,000</b></td></tr>
<tr><td>납부 방법(②)</td><td colspan="2">2027년 5월 확정신고 때 관련 세액의 1/5 납부, 나머지 4/5는 2028~2031년 5월에 1/4씩</td></tr>
</table></div>
<p>비과세 한도는 <b>회사별 누적 5억 원</b>이므로, 같은 회사 스톡옵션을 다음 해에 또 행사하면 남은 3억 원 한도 안에서 다시 연 2억 원까지 비과세됩니다. 행사 연도를 나누면 비과세를 더 활용할 수 있습니다.</p>
<p class="small">※ python으로 계산·검산했습니다. 실제 세액은 다른 소득과 합산해 계산합니다.</p>

<h2>3. 적격 스톡옵션(③) 점검</h2>
<ul class="check">
<li>☐ 벤처기업육성법에 따른 스톡옵션으로 시행령 요건을 갖췄고, 행사일부터 거슬러 2년이 되는 날이 속하는 과세기간부터 행사일 과세기간까지 <b>전체 행사가액 5억 원 이하</b>다.</li>
<li>☐ 행사로 받은 주식만 거래하는 <b>전용계좌</b>를 열었다(다른 주식을 거래하면 특례 취소).</li>
<li>☐ 행사 후 <b>1년 안에 팔거나 증여하면</b> 행사이익 전부를 근로·기타소득으로 다시 과세한다는 점을 알고 있다.</li>
<li>☐ 회사는 이 특례를 적용한 스톡옵션 관련 비용을 <b>손금에 넣지 못한다</b>는 점을 회사와 공유했다.</li>
</ul>
<p>스톡옵션은 행사 시점과 특례 선택에 따라 세금이 크게 달라집니다. 행사 전에 편하게 상담해 주세요.</p>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>주식매수선택권 부여계약서</td><td>부여일·근거 법률·행사가격</td></tr>
<tr><td>벤처기업확인서</td><td>벤처기업 해당 여부</td></tr>
<tr><td>행사 내역·행사일 시가 자료</td><td>행사이익·비과세 한도</td></tr>
<tr><td>근로소득 원천징수영수증</td><td>합산 세액·분할납부</td></tr>
</table></div>
''' + _CTA

BASIS = '2026.12.11 현행 법령 기준'
def HD(): return '<div class="ver">2026 Ver.</div><div class="brand"><img src="mark.png">세무법인 인성</div>'
def FT(n, basis=True, law=''): return (f'<div class="basis">{law + " · " if law else ""}{BASIS}</div>' if basis else '') + f'<div class="pg">{n} / 7</div>'

_S217 = runpy.run_path(os.path.join(_D, 'spec217.py'))

CARDS = [
# 1 표지
f'''<div class="c bg-night">{HD()}
<div class="bokeh" style="left:90px;top:220px;width:120px;height:120px;background:#9fe0ff;opacity:.3"></div>
<div class="bokeh" style="left:860px;top:260px;width:90px;height:90px;background:#ffe3b0;opacity:.35"></div>
<div class="cv-glow"></div>
<img class="ch" src="ch/wink-thumb.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">벤처기업 스톡옵션</div><div class="t">연 2억 원까지<br>비과세</div><div class="series">종합소득세 절세 series 26편</div></div>
{FT(1, False)}</div>''',
# 2 대화
f'''<div class="c dk bg-lilac">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#5b3fa8">연구원님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:820px"><div class="who">문○○ 님</div><div class="say">스톡옵션 이익<br><span class="mk">4억 원</span>, 세금<br>한 번에 내나요?</div></div>
<div class="bub r" style="right:60px;top:690px;width:660px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">2억은 비과세,<br><span class="hl">나머지는 5년 분할</span></div></div>
<img class="ch" src="ch/smile-doc.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#5b3fa8">특례 보기 →</div>
{FT(2, False)}</div>''',
# 3 특례
f'''<div class="c bg-forest">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">2027년 말까지 부여분</div><div class="h1" style="margin-top:8px">세 가지 특례</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#e0463c">①</div><div class="tx">비과세<br><span style="color:#c0392b">연 2억 · 누적 5억</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">납부특례<br><span style="color:#1b5fa8">세액 4/5는 4년 분할</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">③</div><div class="tx">적격 스톡옵션<br><span style="color:#1f8a57">팔 때 양도세</span></div></div>
</div>
{FT(3, True, '조특법 제16조의2~제16조의4')}</div>''',
# 4 OX
f'''<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:62px;font-weight:900;line-height:1.3;letter-spacing:-2px">퇴직한 뒤에 행사하면<br>비과세를<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">못 받는다?</span></div>
<div class="ox x" style="left:60px;top:600px"></div>
<img class="ch" src="ch/wow-none.svg" style="left:470px;top:580px;width:480px">
<div class="note" style="top:1000px">정답은 <b class="hl" style="font-weight:900">X</b>! 재직 중 받은 스톡옵션은<br><b style="font-weight:900">퇴직 후 행사해도 비과세</b>예요.</div>
{FT(4, True, '조특법 제16조의2①')}</div>''',
# 5 계산
f'''<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">1만 주 · 행사가 1만 원 · 시가 5만 원 (가상 사례)</div><div class="h1" style="font-size:62px;margin-top:6px">행사이익</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>행사이익</small><b style="color:#2fa36b">4억</b></div><div class="op">−</div><div class="bx"><small>비과세</small><b style="color:#ff5c8a">2억</b></div></div>
<div class="total" style="top:610px"><small>과세 대상 행사이익</small><b>2억 원</b><span>관련 세액 1/5 먼저, 4/5는 4년 분할</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e"><b style="color:#e0463c">팁</b><br>· 연도를 나눠 행사하면<br>&nbsp;&nbsp;비과세를 더 활용</div>
{FT(5, True, '조특법 제16조의2①·제16조의3①')}</div>''',
# 6 적격
f'''<div class="c bg-orange">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#fff3c4;font-size:34px">팔 때 양도세로 내려면</div><div class="h1" style="margin-top:8px">적격 요건</div></div>
<div class="rows" style="top:390px">
 <div class="row"><div class="ic" style="background:#e0463c">①</div><div class="tx">전체 행사가액<br><span style="color:#c0392b">5억 원 이하</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">전용계좌<br><span style="color:#1b5fa8">그 주식만 거래</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">③</div><div class="tx">1년 안 처분·증여<br><span style="color:#1f8a57">특례 취소</span></div></div>
</div>
{FT(6, True, '조특법 제16조의4①⑤⑧')}</div>''',
# 7 상담 안내
_S217['CARDS'][6].replace('공익 출연 전에', '스톡옵션 행사 전에').replace('<span class="hl">기한</span> 확인!', '<span class="hl">특례</span> 확인!').replace('2026.11.27 현행', '2026.12.11 현행'),
]
