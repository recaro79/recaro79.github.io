import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]

NUM = 245
SLUG = 'one-house-property-tax-special-rate'
CAT = '재산세'
DATE = '2026-12-04'
TITLE = '집 한 채 재산세, 왜 이웃보다 적을까요 — 1세대 1주택 공시가격 9억 원 이하 특례세율(0.05~0.35%), 2026년 공정시장가액비율 43~45%, 7월·9월 반씩 납부와 250만 원 초과 분할납부'
DESC = '시가표준액(공시가격) 9억 원 이하인 1세대 1주택은 재산세 표준세율보다 낮은 특례세율(과세표준 6천만 원 이하 0.05%~3억 원 초과 0.35%)을 적용합니다. 2026년 재산세 과세표준은 1세대 1주택의 경우 공시가격의 43%(3억 원 이하)·44%(6억 원 이하)·45%(6억 원 초과), 그 밖의 주택은 60%입니다. 주택분은 7월과 9월에 절반씩(20만 원 이하는 7월에 한꺼번에) 내고, 250만 원을 넘으면 3개월 안 분할납부를 신청할 수 있습니다. 지방세법 제111조·제111조의2·제115조·제118조, 같은 법 시행령 제109조 기준. 2026-12-04 현행 법령 기준.'
OGDESC = '지방세법 제111조의2·제115조·제118조, 같은 법 시행령 제109조'
TAGS = ['재산세', '1세대1주택', '특례세율', '공정시장가액비율', '분할납부', '부산세무사']
ALTS = ['1주택 재산세 특례 (표지)', '1주택 재산세 특례 (상담 질문)', '1주택 재산세 특례 (세율 비교)', '1주택 재산세 특례 (O·X 퀴즈)', '1주택 재산세 특례 (세금 계산)', '1주택 재산세 특례 (납부 일정)', '1주택 재산세 특례 (상담 안내)']

BODY = '''<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
"옆집과 같은 아파트인데 왜 재산세가 두 배 넘게 차이 나나요?" 이런 질문을 종종 받습니다. 답은 대부분 <b>1세대 1주택 특례</b>에 있습니다. 집이 한 채뿐이고 공시가격이 <b>9억 원 이하</b>면 재산세 계산 때 <b>더 낮은 과세표준 비율</b>과 <b>특례세율</b>이 적용되기 때문입니다. 오늘은 재산세가 어떻게 계산되는지, 언제 내는지 쉽게 정리해 드리겠습니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li>재산세 과세표준은 <b>공시가격 × 공정시장가액비율</b>입니다. 2026년에는 1세대 1주택 <b>43~45%</b>, 그 밖의 주택 <b>60%</b>입니다.</li><li>공시가격 <b>9억 원 이하 1세대 1주택</b>은 특례세율(<b>0.05%~0.35%</b>)로 계산해 일반 세율(0.1%~0.4%)보다 낮습니다.</li><li>주택분 재산세는 <b>7월과 9월에 절반씩</b>(20만 원 이하는 7월에 한꺼번에 가능) 내고, 250만 원을 넘으면 <b>분할납부</b>를 신청할 수 있습니다.</li></ol>
<div class="small" style="margin-top:8px">(지방세법 제111조·제111조의2·제115조·제118조, 시행령 제109조 / 2026-12-04 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"같은 단지, 같은 평수인데 제 재산세는 17만 원이고 옆집은 42만 원이래요. 왜 그런가요?"</div>

<h2>사례로 먼저 보겠습니다</h2>
<p>부산의 같은 아파트 단지에 사는 두 집이 있습니다. 공시가격은 둘 다 <b>4억 원</b>입니다. 김○○ 님(가칭)은 이 집 한 채만 가진 1세대 1주택자이고, 이웃 박○○ 님(가칭)은 다른 지역에 집이 한 채 더 있습니다.</p>
<p class="small">※ 이해를 돕기 위해 구성한 가상 사례입니다.</p>

<h2>1. 과세표준 — 공정시장가액비율(2026년)</h2>
<div class="tbl"><table>
<tr><th>구분</th><th>공정시장가액비율</th><th>근거</th></tr>
<tr><td>1세대 1주택, 공시가격 3억 원 이하</td><td><b>43%</b></td><td>시행령 제109조제1항제2호가목</td></tr>
<tr><td>1세대 1주택, 3억 원 초과 6억 원 이하</td><td><b>44%</b></td><td>같은 호 나목</td></tr>
<tr><td>1세대 1주택, 6억 원 초과</td><td><b>45%</b></td><td>같은 호 다목</td></tr>
<tr><td>그 밖의 주택</td><td><b>60%</b></td><td>같은 호 본문</td></tr>
</table></div>
<p>1세대 1주택 비율(43~45%)은 <b>2026년도 재산세</b>에 적용되는 것으로 시행령에 정해져 있습니다. 2027년 비율은 앞으로 정해지는 대로 다시 안내해 드리겠습니다.</p>

<h2>2. 세율 — 일반 vs 1세대 1주택 특례</h2>
<div class="tbl"><table>
<tr><th>과세표준</th><th>일반 주택 세율</th><th>1세대 1주택 특례세율(공시가격 9억 원 이하)</th></tr>
<tr><td>6천만 원 이하</td><td>0.1%</td><td><b>0.05%</b></td></tr>
<tr><td>6천만 원 ~ 1억 5천만 원</td><td>6만 원 + 초과분 0.15%</td><td><b>3만 원 + 초과분 0.1%</b></td></tr>
<tr><td>1억 5천만 원 ~ 3억 원</td><td>19.5만 원 + 초과분 0.25%</td><td><b>12만 원 + 초과분 0.2%</b></td></tr>
<tr><td>3억 원 초과</td><td>57만 원 + 초과분 0.4%</td><td><b>42만 원 + 초과분 0.35%</b></td></tr>
</table></div>
<p class="small">근거: 지방세법 제111조제1항제3호나목, 제111조의2제1항. 신탁된 주택은 위탁자의 주택 수에 더해 1세대 1주택 여부를 판단합니다(같은 조 제2항).</p>

<h2>3. 두 집 비교</h2>
<div class="tbl"><table>
<tr><th>구분</th><th>김○○ 님(1세대 1주택)</th><th>박○○ 님(2주택)</th></tr>
<tr><td>공시가격</td><td>400,000,000</td><td>400,000,000</td></tr>
<tr><td>공정시장가액비율</td><td>44%</td><td>60%</td></tr>
<tr><td>과세표준</td><td>176,000,000</td><td>240,000,000</td></tr>
<tr><td>재산세(본세)</td><td><b>172,000</b></td><td><b>420,000</b></td></tr>
</table></div>
<p>같은 공시가격이라도 1세대 1주택 특례로 재산세 본세가 <b>약 25만 원</b> 적습니다.</p>
<p class="small">※ python으로 계산·검산했습니다. 재산세 본세만 계산했으며 지방교육세·지역자원시설세·재산세 도시지역분, 세부담 상한은 반영하지 않았습니다. 지자체 조례에 따른 세율 가감이 있으면 달라질 수 있습니다.</p>

<h2>4. 언제, 어떻게 내나요</h2>
<div class="tbl"><table>
<tr><th>구분</th><th>내용</th><th>근거</th></tr>
<tr><td>과세기준일</td><td>매년 <b>6월 1일</b> 현재 소유자(<a href="/column/163-june-first-property-tax-date.html">칼럼 163</a>)</td><td>지방세법 제114조</td></tr>
<tr><td>주택 납기</td><td>세액의 1/2은 <b>7월 16일~31일</b>, 나머지 1/2은 <b>9월 16일~30일</b>(20만 원 이하는 조례로 7월에 한꺼번에 가능)</td><td>제115조제1항제3호</td></tr>
<tr><td>분할납부</td><td>납부세액 <b>250만 원 초과</b> 시 납부기한 지난 날부터 3개월 이내 분할납부</td><td>제118조</td></tr>
</table></div>

<h2>5. 이렇게 점검하세요</h2>
<ul class="check">
<li>☐ 재산세 고지서에 <b>1세대 1주택 특례</b>가 적용되었는지 확인했다.</li>
<li>☐ 세대원 중 다른 주택(지방 소형 주택, 상속 지분 등) 보유가 있는지 확인했다.</li>
<li>☐ 이사·매매 일정이 <b>6월 1일</b> 전후인지 확인했다.</li>
<li>☐ 종합부동산세 대상인지도 함께 확인했다(<a href="/column/154-comprehensive-real-estate-tax-one-house.html">칼럼 154</a>).</li>
</ul>
<p>고지서가 이상하다 싶으면 납부기한 안에 지자체에 확인하시는 것이 좋습니다. 편하게 상담해 주세요.</p>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>재산세 고지서(7월·9월)</td><td>과세표준·세율 적용</td></tr>
<tr><td>주민등록표 등본</td><td>세대 구성</td></tr>
<tr><td>세대원 주택 소유 현황</td><td>1세대 1주택 여부</td></tr>
<tr><td>공동주택가격 확인서</td><td>공시가격</td></tr>
</table></div>
''' + _CTA

BASIS = '2026.12.04 현행 법령 기준'
def HD(): return '<div class="ver">2026 Ver.</div><div class="brand"><img src="mark.png">세무법인 인성</div>'
def FT(n, basis=True, law=''): return (f'<div class="basis">{law + " · " if law else ""}{BASIS}</div>' if basis else '') + f'<div class="pg">{n} / 7</div>'

_S217 = runpy.run_path(os.path.join(_D, 'spec217.py'))

CARDS = [
# 1 표지
f'''<div class="c bg-navy">{HD()}
<div class="bokeh" style="left:90px;top:220px;width:120px;height:120px;background:#9fe0ff;opacity:.3"></div>
<div class="bokeh" style="left:860px;top:260px;width:90px;height:90px;background:#ffe3b0;opacity:.35"></div>
<div class="cv-glow"></div>
<img class="ch" src="ch/wow-magnify.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">같은 아파트, 다른 재산세?</div><div class="t">집 한 채면<br>재산세 특례세율</div><div class="series">부가세·기타 series 9편</div></div>
{FT(1, False)}</div>''',
# 2 대화
f'''<div class="c dk bg-sky">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#1b5fa8">집주인의 질문</div>
<div class="bub" style="left:60px;top:240px;width:820px"><div class="who">김○○ 님</div><div class="say">옆집과 같은 평수인데<br>왜 <span class="mk">재산세</span>가<br>다를까요?</div></div>
<div class="bub r" style="right:60px;top:690px;width:660px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">1세대 1주택<br><span class="hl">특례</span> 덕분이에요!</div></div>
<img class="ch" src="ch/smile-doc.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#1b5fa8">세율 비교 →</div>
{FT(2, False)}</div>''',
# 3 숫자 타일
f'''<div class="c bg-forest">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">2026년 과세표준 비율</div><div class="h1" style="margin-top:8px">공정시장가액비율</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#2fa36b">43%</div><div class="tx">1주택 · 3억 이하<br><span style="color:#1f8a57">공시가격 × 43%</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">44%</div><div class="tx">1주택 · 6억 이하<br><span style="color:#1b5fa8">45%는 6억 초과</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">60%</div><div class="tx">그 밖의 주택<br><span style="color:#c0392b">공시가격 × 60%</span></div></div>
</div>
{FT(3, True, '지방세법 시행령 제109조')}</div>''',
# 4 OX
f'''<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:62px;font-weight:900;line-height:1.3;letter-spacing:-2px">공시가격 12억 원<br>1주택도 재산세<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">특례세율이다?</span></div>
<div class="ox x" style="left:60px;top:600px"></div>
<img class="ch" src="ch/wow-none.svg" style="left:470px;top:580px;width:480px">
<div class="note" style="top:1000px">정답은 <b class="hl" style="font-weight:900">X</b>! 특례세율은<br><b style="font-weight:900">공시가격 9억 원 이하</b>만 적용돼요.</div>
{FT(4, True, '지방세법 제111조의2①')}</div>''',
# 5 계산
f'''<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">공시가격 4억 원 아파트 (가상 사례)</div><div class="h1" style="font-size:62px;margin-top:6px">재산세 비교</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>1세대 1주택</small><b style="color:#2fa36b">17.2만</b></div><div class="op">vs</div><div class="bx"><small>2주택</small><b style="color:#ff5c8a">42만</b></div></div>
<div class="total" style="top:610px"><small>1주택 특례로 줄어드는 재산세</small><b>약 25만 원</b><span>재산세 본세 기준</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e"><b style="color:#e0463c">참고</b><br>· 지방교육세 등 별도<br>· 세부담상한 미반영</div>
{FT(5, True, '지방세법 제111조·제111조의2')}</div>''',
# 6 확인
f'''<div class="c bg-orange">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#fff3c4;font-size:34px">재산세 달력</div><div class="h1" style="margin-top:8px">납부 일정</div></div>
<div class="rows" style="top:390px">
 <div class="row"><div class="ic" style="background:#2fa36b">①</div><div class="tx">6월 1일<br><span style="color:#1f8a57">이날 소유자가 납부</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">7월 · 9월<br><span style="color:#1b5fa8">절반씩 납부</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">250만 원 초과<br><span style="color:#c0392b">3개월 분할납부</span></div></div>
</div>
{FT(6, True, '지방세법 제114조·제115조·제118조')}</div>''',
# 7 상담 안내
_S217['CARDS'][6].replace('공익 출연 전에', '재산세 고지서 받으셨다면').replace('<span class="hl">기한</span> 확인!', '<span class="hl">특례</span> 확인!').replace('2026.11.27 현행', '2026.12.04 현행'),
]
