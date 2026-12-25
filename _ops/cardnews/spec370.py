import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]
CTA = runpy.run_path(os.path.join(_D, 'cta.py'))['CTA']

NUM = 370
SLUG = 'foreign-worker-flat-tax-21-2027'
CAT = '종합소득세'
DATE = '2026-12-25'
TITLE = '외국인 직원 단일세율, 2027년 급여부터 19%에서 21%로 오릅니다 — 대신 2029년 말까지 처음 근무를 시작하는 분으로 적용기한 연장, 연봉 1억 5천만 원이면 유불리가 바뀝니다'
DESC = '2026년 12월 22일 공포된 개정 조세특례제한법(법률 제22152호) 제18조의2②·④로 외국인근로자 단일세율(근로소득 × 일정 비율) 과세특례가 2027년 1월 1일 이후 발생하는 근로소득부터 19%에서 21%로 오르고, 적용 대상은 2029년 12월 31일 이전에 국내에서 최초로 근로를 제공하기 시작한 외국인으로 연장됩니다(국내 최초 근무일부터 20년). 2026년까지 발생한 근로소득은 종전 19%(부칙 제43조). 비과세·공제·감면 미적용은 그대로. 2026-12-25 공포 법령 기준.'
OGDESC = '조세특례제한법 제18조의2②·④(2027.1.1. 시행), 법률 제22152호 부칙 제43조'
TAGS = ['외국인근로자', '단일세율', '연말정산', '2027세법개정', '외국인고용', '부산세무사']
ALTS = ['외국인 단일세율 21% (표지)', '외국인 단일세율 21% (상담 질문)', '외국인 단일세율 21% (바뀌는 것)', '외국인 단일세율 21% (O·X 퀴즈)', '외국인 단일세율 21% (연봉별 비교)', '외국인 단일세율 21% (챙길 것)', '외국인 단일세율 21% (상담 안내)']

BODY = """<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
외국인 직원은 일반 근로소득세 계산 대신 <b>급여 전체에 단일세율을 곱하는 방식</b>을 고를 수 있습니다(<a href="/column/275-foreign-worker-flat-tax-19.html">칼럼 275</a>). 이 특례가 <b>2026년 12월 22일 공포된 개정 조세특례제한법</b>으로 바뀌었습니다. <b>2027년 1월 1일 이후 받는 급여</b>부터 세율이 <b>19%에서 21%로</b> 오르고, 대신 2026년 말로 끝날 예정이던 적용기한이 <b>2029년 말까지 처음 근무를 시작하는 분</b>으로 연장됐습니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li>외국인근로자 단일세율이 <b>2027년 발생 근로소득부터 21%</b>입니다(2026년분까지는 19%). 매월 원천징수도 21%로 할 수 있습니다.</li><li>대상은 <b>2029년 12월 31일 이전에 국내에서 처음 근무를 시작한 외국인</b>으로 넓어졌고, 국내 첫 근무일부터 <b>20년</b> 이내에 끝나는 과세기간까지 적용하는 틀은 같습니다.</li><li>비과세·공제·세액공제를 받지 못하는 점은 그대로라, <b>연봉 1억 5천만 원 안팎</b>이면 19% 때는 유리했던 것이 21%에서는 일반 계산이 유리해질 수 있습니다.</li></ol>
<div class="small" style="margin-top:8px">(조세특례제한법 제18조의2②·③·④, 법률 제22152호(2026. 12. 22. 공포) 부칙 제1조·제43조 / 2026-12-25 공포 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"내년에도 외국인 엔지니어 급여에 19%로 원천징수하면 되나요? 새로 뽑을 직원도 같은 혜택을 받을 수 있나요?"</div>

<h2>1. 무엇이 바뀌나요</h2>
<div class="tbl"><table>
<tr><th>구분</th><th>종전</th><th>2027년 1월 1일부터</th></tr>
<tr><td>단일세율</td><td>근로소득 × 19%</td><td><b>근로소득 × 21%</b></td></tr>
<tr><td>매월 원천징수(신청 시)</td><td>급여 × 19%</td><td><b>급여 × 21%</b></td></tr>
<tr><td>대상(국내 최초 근무 시작)</td><td>2026년 12월 31일 이전</td><td><b>2029년 12월 31일 이전</b></td></tr>
<tr><td>적용 기간</td><td colspan="2">국내 최초 근무일부터 20년 이내에 끝나는 과세기간 — 변동 없음</td></tr>
<tr><td>효과</td><td colspan="2">비과세(시행령으로 정한 일부 복리후생 급여 제외)·공제·감면·세액공제 미적용, 종합소득에 합산 안 함 — 변동 없음</td></tr>
</table></div>
<p class="small">※ 2026년 12월 31일까지 발생한 근로소득은 종전 19%가 적용됩니다(부칙 제43조). 이미 특례를 받고 계신 분도 <b>2027년 급여부터는 21%</b>입니다. 외국인투자기업이 아닌 특수관계기업에 근로를 제공하는 경우 제외 등 나머지 요건은 같습니다. 지방소득세는 양쪽 모두 별도입니다.</p>

<h2>2. 연봉별 비교 (가상 사례, 본인 공제만 있는 단순 계산)</h2>
<div class="tbl"><table>
<tr><th>연봉</th><th>일반 계산 결정세액</th><th>19%(2026년분)</th><th>21%(2027년분)</th><th>2027년 유리한 쪽</th></tr>
<tr><td>1억 원</td><td>13,710,000</td><td>19,000,000</td><td>21,000,000</td><td>일반 계산</td></tr>
<tr><td>1억 5천만 원</td><td>30,692,500</td><td>28,500,000</td><td><b>31,500,000</b></td><td><b>일반 계산</b>(19% 때는 단일세율이 유리)</td></tr>
<tr><td>2억 원</td><td>48,795,000</td><td>38,000,000</td><td>42,000,000</td><td>21% 단일세율</td></tr>
<tr><td>3억 원</td><td>86,035,000</td><td>57,000,000</td><td>63,000,000</td><td>21% 단일세율</td></tr>
</table></div>
<p class="small">※ python으로 계산·검산한 가상 사례입니다. 일반 계산은 총급여에서 근로소득공제(소득세법 제47조)와 본인 기본공제 150만 원을 빼고 기본세율(제55조)을 적용한 뒤 근로소득세액공제(제59조)와 표준세액공제 13만 원을 뺀 금액이며, 2026-12-25 현행 세율·공제 기준입니다. 부양가족·보험료·의료비·교육비 공제나 비과세 급여가 많으면 일반 계산이 더 유리해집니다.</p>

<h2>3. 이렇게 점검하세요</h2>
<ul class="check">
<li>☐ 2027년 1월 급여부터 단일세율 원천징수를 <b>21%</b>로 바꾸세요(신청한 직원).</li>
<li>☐ 연봉 1억~2억 원 사이 외국인 직원은 <b>두 방식의 세액을 다시 비교</b>해 보세요.</li>
<li>☐ 2027~2029년에 새로 채용하는 외국인도 국내 <b>첫 근무</b>라면 특례를 신청할 수 있습니다(과거 국내 근무 이력 확인).</li>
<li>☐ 2026년분 연말정산(2027년 2월)은 종전 19%로 정산합니다.</li>
</ul>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>근로계약서·급여대장</td><td>총급여·비과세 급여</td></tr>
<tr><td>여권·외국인등록증·출입국 기록</td><td>국내 최초 근무일·거주자 여부</td></tr>
<tr><td>단일세율 신청서·부양가족 자료</td><td>신청 여부, 일반 계산 공제액</td></tr>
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
<img class="ch" src="ch/wow-magnify.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">외국인 직원 근로소득세</div><div class="t">단일세율<br>19% → 21%</div><div class="series">종합소득세 절세 series 43편</div></div>
{FT(1, False)}</div>""",
f"""<div class="c dk bg-cream">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#a0522d">대표님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:840px"><div class="who">송○○ 대표님</div><div class="say">외국인 엔지니어 급여,<br>내년에도<br><span class="mk">19%로 떼면 되나요?</span></div></div>
<div class="bub r" style="right:60px;top:690px;width:680px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">2027년 급여부터는<br><span class="hl">21%</span>예요</div></div>
<img class="ch" src="ch/smile-doc.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#a0522d">바뀌는 것 →</div>
{FT(2, False)}</div>""",
f"""<div class="c bg-navy">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">2027년 1월 1일부터</div><div class="h1" style="margin-top:8px">이렇게 바뀝니다</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#e0463c">①</div><div class="tx">세율 19% →<br><span style="color:#c0392b">21%</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">첫 근무 시작 기한<br><span style="color:#1b5fa8">2029년 말까지 연장</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">③</div><div class="tx">적용 기간 20년<br><span style="color:#1f8a57">그대로</span></div></div>
</div>
{FT(3, True, '조특법 제18조의2②④')}</div>""",
f"""<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:60px;font-weight:900;line-height:1.3;letter-spacing:-2px">예전부터 19%를 받던<br>직원은 2027년에도<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">19% 그대로다?</span></div>
<div class="ox x" style="left:60px;top:640px"></div>
<img class="ch" src="ch/wow-none.svg" style="left:470px;top:620px;width:460px">
<div class="note" style="top:1020px">정답은 <b class="hl" style="font-weight:900">X</b>! 2027년 이후 받는 급여는<br><b style="font-weight:900">모두 21%</b>가 적용돼요.</div>
{FT(4, True, '부칙 제43조')}</div>""",
f"""<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">연봉 1억 5천만 원, 본인 공제만 (가상)</div><div class="h1" style="font-size:62px;margin-top:6px">소득세 비교</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>일반 계산</small><b style="color:#2fa36b;font-size:54px">3,069만</b></div><div class="op">vs</div><div class="bx"><small>21% 단일세율</small><b style="color:#ff5c8a;font-size:54px">3,150만</b></div></div>
<div class="total" style="top:610px"><small>19% 때는 2,850만 원으로 유리</small><b>이젠 일반 계산</b><span>2027년 급여부터</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e">연봉 1억~2억 원이면<br><b style="color:#e0463c">꼭 다시 비교</b>하세요</div>
{FT(5, True, '조특법 제18조의2, 소득세법 제55조')}</div>""",
f"""<div class="c bg-night">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:34px">사장님 체크</div><div class="h1" style="margin-top:8px">1월 급여부터</div></div>
<div class="rows" style="top:390px">
 <div class="row"><div class="ic" style="background:#2fa36b">①</div><div class="tx">원천징수율<br><span style="color:#1f8a57">21%로 변경</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">일반 계산과<br><span style="color:#1b5fa8">세액 다시 비교</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">신규 채용 외국인<br><span style="color:#c0392b">첫 근무 여부 확인</span></div></div>
</div>
{FT(6, True, '조특법 제18조의2④⑤')}</div>""",
CTA('외국인 직원 세금,', '<span class="hl">21%</span>로 다시 계산해 보세요!', '2026.12.25'),
]
