import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]
CTA = runpy.run_path(os.path.join(_D, 'cta.py'))['CTA']

NUM = 353
SLUG = 'startup-sme-tax-reduction-regional-2027'
CAT = '종합소득세·법인세'
DATE = '2026-12-25'
TITLE = '2027년에 창업하신다면 — 창업중소기업 세액감면이 지방우대권역(1~4권역)별로 바뀝니다, 일반 창업 25%~70%, 청년 창업 50%·75%·100%, 연 수입 1억 400만 원 이하 창업도 청년 기준, 2026년까지 창업은 종전대로'
DESC = '2026년 12월 22일 공포된 개정 조세특례제한법(법률 제22152호) 제6조로 2027년 1월 1일 이후 창업하는 창업중소기업의 소득세·법인세 감면율이 지방우대권역별로 바뀝니다. 일반 창업중소기업은 1권역(수도권과밀억제권역 제외) 25%, 2권역 50%, 3권역 60%, 4권역 70%, 청년창업중소기업은 수도권과밀억제권역 50%, 1권역 75%, 그 밖의 권역 100%, 수입금액 1억 400만 원 이하인 창업중소기업도 청년 기준 감면율. 벤처·에너지신기술·창업도약중소기업 50~80%, 신산업청년창업 60~100%. 권역은 대통령령. 2026년까지 창업분은 종전 규정(부칙 제40조). 2026-12-25 공포 법령 기준.'
OGDESC = '조세특례제한법 제6조①⑥(2027.1.1. 시행), 법률 제22152호 부칙 제40조'
TAGS = ['창업중소기업감면', '청년창업', '지방우대권역', '개인사업자', '2027세법개정', '부산세무사']
ALTS = ['창업중소기업 감면 2027 (표지)', '창업중소기업 감면 2027 (상담 질문)', '창업중소기업 감면 2027 (권역별 감면율)', '창업중소기업 감면 2027 (O·X 퀴즈)', '창업중소기업 감면 2027 (계산 예시)', '창업중소기업 감면 2027 (챙길 것)', '창업중소기업 감면 2027 (상담 안내)']

BODY = """<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
창업하면 5년간 소득세·법인세를 최대 100%까지 깎아 주는 <b>창업중소기업 세액감면</b>(기본 내용은 <a href="/column/129-startup-sme-tax-reduction.html">칼럼 129</a>)이 <b>2027년 1월 1일 이후 창업분</b>부터 크게 바뀝니다. <b>2026년 12월 22일 공포된 개정 조세특례제한법</b>으로 지금의 "수도권과밀억제권역·수도권·지방" 구분 대신 <b>지방우대권역(1~4권역)</b>에 따라 감면율이 달라집니다. 지방으로 갈수록 감면율이 높아지는 구조입니다. <b>2026년 12월 31일까지 창업하신 분은 종전 규정</b>이 그대로 적용됩니다(부칙 제40조①).</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li><b>일반 창업중소기업</b>: 1권역(수도권과밀억제권역 제외) <b>25%</b>, 2권역 <b>50%</b>, 3권역 <b>60%</b>, 4권역 <b>70%</b>.</li><li><b>청년창업중소기업</b>: 수도권과밀억제권역 <b>50%</b>, 1권역(과밀억제권역 제외) <b>75%</b>, 그 밖의 권역 <b>100%</b>. 연 수입금액 <b>1억 400만 원 이하</b>인 창업중소기업도 이 청년 기준 감면율.</li><li>감면 기간(최초 소득 발생 과세연도부터 5년), 창업 기한(2027년 12월 31일)은 같고, <b>어느 지역이 몇 권역인지는 시행령</b>으로 정합니다.</li></ol>
<div class="small" style="margin-top:8px">(조세특례제한법 제6조①⑥⑦, 법률 제22152호(2026. 12. 22. 공포) 부칙 제1조·제40조 / 2026-12-25 공포 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"내년 봄에 부산에서 식당을 열려고 하는데, 창업 감면을 얼마나 받을 수 있나요?"</div>

<h2>1. 2027년 이후 창업분 감면율</h2>
<div class="tbl"><table>
<tr><th>대상</th><th>권역별 감면율</th></tr>
<tr><td>창업중소기업(일반)</td><td>1권역(수도권과밀억제권역 제외) 25% · 2권역 50% · 3권역 60% · 4권역 70%</td></tr>
<tr><td>청년창업중소기업</td><td>수도권과밀억제권역 50% · 1권역(과밀억제권역 제외) 75% · 그 밖의 권역 100%</td></tr>
<tr><td>신산업청년창업중소기업(창업 후 3년 이내)</td><td>수도권과밀억제권역 60% · 1권역(과밀억제권역 제외) 85% · 그 밖의 권역 100%</td></tr>
<tr><td>창업벤처·에너지신기술·창업도약중소기업</td><td>1권역 50% · 2권역 60% · 3권역 70% · 4권역 80%</td></tr>
<tr><td>창업보육센터사업자</td><td>1·2권역 50% · 3권역 60% · 4권역 70%</td></tr>
<tr><td>수입금액 1억 400만 원 이하 창업중소기업</td><td>청년창업중소기업과 같은 감면율(과밀 50% · 1권역 75% · 그 밖 100%)</td></tr>
</table></div>
<p class="small">※ 지방우대권역은 「지방자치분권 및 균형성장에 관한 특별법」 시행령의 지방우대지수를 반영해 대통령령으로 정합니다. 이 글을 쓰는 2026년 12월 25일 현재 해당 시행령 개정은 공포되지 않았으므로, 내 사업장이 몇 권역인지는 시행령 공포 후 확인하셔야 합니다. 시행령이 나오면 이 글에 보완하겠습니다.</p>

<h2>2. 그대로인 것과 종전 규정</h2>
<div class="tbl"><table>
<tr><th>항목</th><th>내용</th></tr>
<tr><td>창업 기한</td><td>2027년 12월 31일까지</td></tr>
<tr><td>감면 기간</td><td>최초로 소득이 발생한 과세연도와 그 다음 4년(기준일부터 5년이 되는 날이 속하는 과세연도까지 소득이 없으면 그 과세연도를 최초 소득 발생 연도로 봄)</td></tr>
<tr><td>감면 업종</td><td>제조업·건설업·음식점업·통신판매업·정보통신업 등(제6조③, 변호사·세무사 등 전문직 제외)</td></tr>
<tr><td>고용 증가 추가 감면</td><td>업종별 최소고용인원 이상 고용하고 상시근로자가 늘면 추가 감면(제6조⑦)</td></tr>
<tr><td>2026년까지 창업</td><td>종전 규정(예: 2026년 창업분은 수도권 외 청년 100%, 수도권 외 일반 50% 등). 다만 2027년 이후 신산업청년창업·에너지신기술·창업도약중소기업에 해당하거나 벤처 확인을 받으면 개정 규정(부칙 제40조②)</td></tr>
</table></div>

<h2>3. 계산 예시 (가상 사례)</h2>
<p>2027년에 창업한 중소기업의 감면 대상 소득세(또는 법인세)가 <b>1,000만 원</b>이라면, 권역에 따라 감면세액은 이렇게 달라집니다.</p>
<div class="tbl"><table>
<tr><th>구분</th><th>1권역</th><th>2권역</th><th>3권역</th><th>4권역</th></tr>
<tr><td>일반 창업</td><td>250만 원</td><td>500만 원</td><td>600만 원</td><td>700만 원</td></tr>
<tr><td>청년 창업(과밀억제권역 아닌 경우)</td><td>750만 원</td><td colspan="3">1,000만 원</td></tr>
</table></div>
<p class="small">※ python으로 계산·검산한 가상 사례입니다. 수도권과밀억제권역의 청년 창업은 50%(500만 원)입니다. 실제로는 최저한세, 농어촌특별세, 다른 감면과의 중복 배제, 고용 증가 추가 감면 등에 따라 달라집니다.</p>

<h2>4. 창업 전에 챙기실 것</h2>
<ul class="check">
<li>☐ 2026년 안에 창업(사업 개시)할지, 2027년에 할지에 따라 <b>적용 규정이 달라집니다</b>. 지역별로 유불리를 비교해 보세요.</li>
<li>☐ 청년창업중소기업 나이 요건 등은 시행령으로 정합니다. 대표자 요건을 미리 확인하세요.</li>
<li>☐ 감면 업종인지(<b>업종코드</b>) 사업자등록 전에 확인하세요.</li>
<li>☐ 2027년 이후 개시 과세연도부터는 장부 없이 <b>추계</b>로 신고하면 창업 감면을 받을 수 없습니다(<a href="/column/368-estimated-filing-startup-reduction-denied-2027.html">칼럼 368</a>).</li>
<li>☐ 기존 사업을 넘겨받거나 법인 전환·업종 추가만 한 경우는 창업으로 보지 않을 수 있습니다.</li>
</ul>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>사업 계획(업종·사업장 주소)</td><td>감면 업종·권역</td></tr>
<tr><td>대표자 신분 정보(나이 등)</td><td>청년창업 해당 여부</td></tr>
<tr><td>예상 매출액</td><td>수입금액 1억 400만 원 이하 여부</td></tr>
</table></div>
""" + _CTA

BASIS = '2026.12.25 공포 법령 기준'
def HD(): return '<div class="ver">2026 Ver.</div><div class="brand"><img src="mark.png">세무법인 인성</div>'
def FT(n, basis=True, law=''): return (f'<div class="basis">{law + " · " if law else ""}{BASIS}</div>' if basis else '') + f'<div class="pg">{n} / 7</div>'

CARDS = [
f"""<div class="c bg-sunset">{HD()}
<div class="bokeh" style="left:90px;top:220px;width:120px;height:120px;background:#ffe3b0;opacity:.3"></div>
<div class="bokeh" style="left:860px;top:260px;width:90px;height:90px;background:#ffd0e0;opacity:.35"></div>
<div class="cv-glow"></div>
<img class="ch" src="ch/wink-thumb.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">2027년에 창업하신다면</div><div class="t">창업 감면<br>권역별로 바뀌어요</div><div class="series">세법 개정 series 25편</div></div>
{FT(1, False)}</div>""",
f"""<div class="c dk bg-cream">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#a0522d">예비 사장님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:840px"><div class="who">강○○ 님</div><div class="say">내년 봄 창업,<br>감면은<br><span class="mk">얼마나요?</span></div></div>
<div class="bub r" style="right:60px;top:690px;width:680px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">2027년부터는<br><span class="hl">권역</span>에 따라 달라요</div></div>
<img class="ch" src="ch/smile-doc.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#a0522d">감면율 보기 →</div>
{FT(2, False)}</div>""",
f"""<div class="c bg-forest">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">2027년 이후 창업분</div><div class="h1" style="margin-top:8px">권역별 감면율</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#3d8bff">①</div><div class="tx">일반 창업<br><span style="color:#1b5fa8">25%·50%·60%·70%</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">②</div><div class="tx">청년 창업<br><span style="color:#c0392b">50%·75%·100%</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">③</div><div class="tx">수입 1억 400만 이하<br><span style="color:#1f8a57">청년 기준 적용</span></div></div>
</div>
{FT(3, True, '조특법 제6조①⑥')}</div>""",
f"""<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:60px;font-weight:900;line-height:1.3;letter-spacing:-2px">2026년에 창업한<br>사업자도 새 기준으로<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">바뀐다?</span></div>
<div class="ox x" style="left:60px;top:640px"></div>
<img class="ch" src="ch/wow-none.svg" style="left:470px;top:620px;width:460px">
<div class="note" style="top:1020px">정답은 <b class="hl" style="font-weight:900">X</b>! 2026년까지 창업은<br><b style="font-weight:900">종전 규정</b>이에요.</div>
{FT(4, True, '부칙 제40조①')}</div>""",
f"""<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">감면 대상 세액 1,000만 원 (가상)</div><div class="h1" style="font-size:62px;margin-top:6px">일반 창업 감면</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>1권역</small><b style="color:#2fa36b;font-size:58px">250만</b></div><div class="op">→</div><div class="bx"><small>4권역</small><b style="color:#ff5c8a;font-size:58px">700만</b></div></div>
<div class="total" style="top:610px"><small>청년 창업(그 밖 권역)</small><b>1,000만 원</b><span>100% 감면 · 5년간</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e">권역은<br><b style="color:#e0463c">시행령으로 정해요</b></div>
{FT(5, True, '조특법 제6조①')}</div>""",
f"""<div class="c bg-night">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:34px">창업 전에</div><div class="h1" style="margin-top:8px">이것만 확인</div></div>
<div class="rows" style="top:390px">
 <div class="row"><div class="ic" style="background:#2fa36b">①</div><div class="tx">창업 시점<br><span style="color:#1f8a57">2026년? 2027년?</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">사업장 권역<br><span style="color:#1b5fa8">시행령 확인</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">업종코드<br><span style="color:#c0392b">감면 업종 여부</span></div></div>
</div>
{FT(6, True, '조특법 제6조, 부칙 제40조')}</div>""",
CTA('창업 감면,', '<span class="hl">창업 시점</span>부터 상담하세요!', '2026.12.25'),
]
