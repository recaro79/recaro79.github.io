import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]

NUM = 259
SLUG = 'cultural-heritage-inheritance-tax-deferral'
CAT = '상속세'
DATE = '2026-12-11'
TITLE = '지정문화유산·박물관 자료를 상속받으셨다면 — 그 몫의 상속세는 징수유예, 팔거나 박물관에서 빼면 그때 징수, 2023년부터 국가지정문화유산도 비과세가 아니라 징수유예'
DESC = '상속재산에 국가지정·시도지정문화유산, 문화유산자료·국가등록문화유산, 천연기념물등과 그 보호구역 토지, 등록 박물관·미술관에 전시·보존 중인 자료가 있으면 그 재산이 차지하는 비율만큼의 상속세는 징수를 유예합니다. 유상으로 양도하거나 박물관 자료를 인출하면 즉시 징수하고, 보유 중 상속인이 사망해 다시 상속되면 유예세액은 철회됩니다. 2023년 1월 1일 이후 상속분부터 국가지정문화유산 비과세가 징수유예로 바뀌었습니다. 상속세 및 증여세법 제74조, 시행령 제76조 기준. 2026-12-11 현행 법령 기준.'
OGDESC = '상속세 및 증여세법 제74조·시행령 제76조'
TAGS = ['문화유산상속', '상속세징수유예', '국가지정문화유산', '박물관자료', '상속세', '부산세무사']
ALTS = ['문화유산 상속세 징수유예 (표지)', '문화유산 상속세 징수유예 (상담 질문)', '문화유산 상속세 징수유예 (대상 재산)', '문화유산 상속세 징수유예 (O·X 퀴즈)', '문화유산 상속세 징수유예 (세금 계산)', '문화유산 상속세 징수유예 (유예가 끝나는 경우)', '문화유산 상속세 징수유예 (상담 안내)']

BODY = '''<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
대대로 지켜 온 고택이 시·도지정문화유산으로 지정되어 있거나, 부모님이 모은 유물을 박물관에 등록해 두신 집안이 있습니다. 상속이 일어나면 <b>"팔 수도 없는 문화유산에 상속세를 내야 하나요?"</b>라는 질문을 많이 받습니다. 세법은 이런 재산에 대해 <b>상속세를 걷지 않고 미뤄 두는 제도(징수유예)</b>를 두고 있습니다. 오늘은 그 요건과 주의할 점을 정리해 드리겠습니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li>상속재산에 <b>지정문화유산·국가등록문화유산·천연기념물등(보호구역 토지 포함), 등록 박물관·미술관 자료</b>가 있으면 그 몫의 상속세는 <b>징수를 유예</b>합니다.</li><li>유예세액 = 상속세 산출세액 × (해당 재산가액 ÷ 상속재산가액). <b>유상으로 팔거나 박물관 자료를 인출하면 즉시 징수</b>합니다.</li><li>계속 보유하다가 상속인이 돌아가셔서 다시 상속되면 유예한 세금은 <b>철회되어 다시 부과하지 않습니다</b>.</li></ol>
<div class="small" style="margin-top:8px">(상속세 및 증여세법 제74조, 시행령 제76조 / 2026-12-11 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"아버지가 물려주신 시지정문화유산 한옥이 있는데, 이것까지 상속세를 내야 하나요?"</div>

<h2>사례로 먼저 보겠습니다</h2>
<p>정○○ 님(가칭)의 아버지가 돌아가시며 상속재산 <b>30억 원</b>을 남기셨습니다. 이 중 <b>시·도지정문화유산으로 지정된 한옥 3억 원과 그 보호구역 토지 1억 원</b>(합계 4억 원)이 있습니다. 상속인은 자녀 두 분이고, 일괄공제 5억 원만 받는다고 가정해 보겠습니다.</p>
<p class="small">※ 이해를 돕기 위해 구성한 가상 사례입니다.</p>

<h2>1. 징수유예 대상 재산</h2>
<div class="tbl"><table>
<tr><th>구분</th><th>대상</th><th>담보</th></tr>
<tr><td>제1호</td><td>문화유산자료, 국가등록문화유산과 그 보호구역 토지</td><td>제공해야 함</td></tr>
<tr><td>제2호</td><td>등록 박물관·미술관에 전시·보존 중인 박물관자료·미술관자료(사립은 공익법인등에 해당하는 곳만)</td><td>제공해야 함</td></tr>
<tr><td>제3호</td><td>국가지정문화유산·시도지정문화유산과 그 보호구역 토지</td><td><b>담보 없이 가능</b></td></tr>
<tr><td>제4호</td><td>천연기념물등과 그 보호구역 토지</td><td><b>담보 없이 가능</b></td></tr>
</table></div>
<p>국가지정문화유산 등은 예전에는 상속세 <b>비과세</b>였지만, 2022년 12월 31일 법 개정으로 비과세 조항(제12조제2호)이 삭제되고 <b>2023년 1월 1일 이후 상속이 개시되는 분부터 징수유예</b>로 바뀌었습니다(그 전 상속분은 종전처럼 비과세, 부칙 제6조). 상속인이 박물관자료·미술관자료를 <b>상속세 신고기한까지</b> 등록 박물관·미술관에 전시하거나 보존하는 경우도 포함됩니다(박물관을 새로 세우며 부득이하게 늦어지면 그 사유가 끝난 날이 속하는 달의 말일부터 6개월, 제74조제8항).</p>

<h2>2. 정○○ 님 사례 계산</h2>
<div class="tbl"><table>
<tr><th>구분</th><th>금액(원)</th></tr>
<tr><td>상속재산가액</td><td>3,000,000,000</td></tr>
<tr><td>일괄공제</td><td>△500,000,000</td></tr>
<tr><td>과세표준</td><td>2,500,000,000</td></tr>
<tr><td>상속세 산출세액(2.4억 + 15억 × 40%)</td><td>840,000,000</td></tr>
<tr><td>징수유예세액(8.4억 × 4억/30억)</td><td><b>112,000,000</b></td></tr>
<tr><td>지금 납부할 산출세액 몫</td><td>728,000,000</td></tr>
</table></div>
<p>문화유산 몫인 <b>1억 1,200만 원</b>은 걷지 않고 미뤄 둡니다. 정○○ 님이 한옥을 계속 지키다가 나중에 돌아가셔서 다시 상속되면 이 세금은 철회되어 내지 않게 됩니다(제74조제3항). 계산할 때 상속재산에는 10년(상속인 외 5년) 안에 증여한 재산으로 상속재산에 더하는 금액도 포함합니다(시행령 제76조제1항).</p>
<p class="small">※ python으로 계산·검산했습니다. 금융재산 상속공제·신고세액공제 등은 반영하지 않은 단순 예시입니다.</p>

<h2>3. 유예가 끝나는 경우와 의무</h2>
<ul class="check">
<li>☐ 상속받은 문화유산 등을 <b>유상으로 양도</b>하면 유예한 상속세를 <b>즉시 징수</b>합니다(제74조제2항).</li>
<li>☐ 박물관자료는 <b>박물관·미술관 등록 취소, 폐관, 등록 자료에서 제외</b>되면 인출로 보아 즉시 징수합니다(시행령 제76조제5항).</li>
<li>☐ 담보 없이 유예받은 국가지정문화유산등·천연기념물등은 <b>매년 말까지 보유현황명세서</b>를 세무서에 제출해야 합니다(제74조제6항).</li>
<li>☐ 담보 없이 유예받은 재산을 팔 때는 <b>양도 7일 전까지</b> 양도거래신고서를 내야 합니다(제74조제7항).</li>
</ul>
<p>참고로 상속세 납부세액이 2천만 원을 넘고 금융재산보다 많으면, 역사적·예술적 가치가 있는 문화유산·미술품으로 상속세를 <b>물납</b>하는 방법도 있습니다(제73조의2, 문화체육관광부 요청과 세무서 허가 필요). 징수유예는 신청이 필요하고 요건이 재산마다 다르니, 상속세 신고 준비 단계에서 미리 상담해 주세요.</p>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>문화유산 지정·등록 고시(지정서)</td><td>대상 여부</td></tr>
<tr><td>보호구역 지정 내역·토지대장</td><td>보호구역 토지 범위</td></tr>
<tr><td>박물관·미술관 등록증, 소장품 등록 목록</td><td>박물관자료 해당 여부</td></tr>
<tr><td>상속재산 목록·감정평가서</td><td>유예세액 계산</td></tr>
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
<img class="ch" src="ch/smile-doc.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">문화유산·박물관 자료 상속</div><div class="t">그 몫 상속세는<br>징수유예</div><div class="series">상속세 절세 series 11편</div></div>
{FT(1, False)}</div>''',
# 2 대화
f'''<div class="c dk bg-cream">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#a0522d">상속인의 질문</div>
<div class="bub" style="left:60px;top:240px;width:820px"><div class="who">정○○ 님</div><div class="say">팔 수도 없는<br><span class="mk">문화유산 한옥</span>에도<br>상속세를 내나요?</div></div>
<div class="bub r" style="right:60px;top:690px;width:660px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">그 몫은<br><span class="hl">걷지 않고 미뤄요</span></div></div>
<img class="ch" src="ch/wink-none.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#a0522d">대상 보기 →</div>
{FT(2, False)}</div>''',
# 3 목록
f'''<div class="c bg-forest">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">이런 재산이면 대상</div><div class="h1" style="margin-top:8px">징수유예 재산</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#e0463c">①</div><div class="tx">국가·시도지정문화유산<br><span style="color:#c0392b">+ 보호구역 토지</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">국가등록문화유산<br><span style="color:#1b5fa8">문화유산자료·천연기념물등</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">③</div><div class="tx">등록 박물관·미술관<br><span style="color:#1f8a57">전시·보존 중인 자료</span></div></div>
</div>
{FT(3, True, '상증법 제74조①')}</div>''',
# 4 OX
f'''<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:62px;font-weight:900;line-height:1.3;letter-spacing:-2px">국가지정문화유산은<br>지금도 상속세<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">비과세다?</span></div>
<div class="ox x" style="left:60px;top:600px"></div>
<img class="ch" src="ch/wow-none.svg" style="left:470px;top:580px;width:480px">
<div class="note" style="top:1000px">정답은 <b class="hl" style="font-weight:900">X</b>! 2023년 상속분부터<br><b style="font-weight:900">비과세 → 징수유예</b>로 바뀌었어요.</div>
{FT(4, True, '상증법 제12조, 부칙(2022.12.31.) 제6조')}</div>''',
# 5 계산
f'''<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">상속재산 30억 중 문화유산 4억 (가상 사례)</div><div class="h1" style="font-size:62px;margin-top:6px">유예세액 계산</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>산출세액</small><b style="color:#2fa36b">8.4억</b></div><div class="op">×</div><div class="bx"><small>4억/30억</small><b style="color:#ff5c8a">13.3%</b></div></div>
<div class="total" style="top:610px"><small>징수유예 상속세</small><b>1억 1,200만 원</b><span>계속 보유 후 재상속되면 철회</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e"><b style="color:#e0463c">가정</b><br>· 자녀 2명, 일괄공제 5억<br>· 그 밖의 공제 미반영</div>
{FT(5, True, '상증법 제74조, 시행령 제76조①')}</div>''',
# 6 주의
f'''<div class="c bg-orange">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#fff3c4;font-size:34px">이럴 땐 바로 징수돼요</div><div class="h1" style="margin-top:8px">유예 끝나는 경우</div></div>
<div class="rows" style="top:390px">
 <div class="row"><div class="ic" style="background:#e0463c">①</div><div class="tx">돈 받고 팔면<br><span style="color:#c0392b">즉시 징수</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">박물관 폐관·등록취소<br><span style="color:#1b5fa8">인출로 보고 징수</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">③</div><div class="tx">무담보 유예라면<br><span style="color:#1f8a57">매년 말 보유현황 제출</span></div></div>
</div>
{FT(6, True, '상증법 제74조②⑥⑦, 시행령 제76조⑤')}</div>''',
# 7 상담 안내
_S217['CARDS'][6].replace('공익 출연 전에', '문화유산 상속이라면').replace('<span class="hl">기한</span> 확인!', '<span class="hl">징수유예</span> 신청!').replace('2026.11.27 현행', '2026.12.11 현행'),
]
