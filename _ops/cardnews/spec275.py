import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]

NUM = 275
SLUG = 'foreign-worker-flat-tax-19'
CAT = '종합소득세'
DATE = '2026-12-11'
TITLE = '외국인 직원을 고용하셨다면 — 근로소득세 19% 단일세율 선택(국내 첫 근무일부터 20년), 비과세·공제는 적용 안 됨, 연봉 2억 원이면 유리·1억 원이면 불리, 현행 법률상 2026년 말까지 근무 시작분'
DESC = '외국인 임원·직원(일용근로자 제외)이 2026년 12월 31일 이전에 국내에서 처음 근로를 시작하면, 국내 첫 근무일부터 20년 이내에 끝나는 과세기간까지 근로소득에 19%를 곱한 금액을 소득세로 할 수 있습니다. 이 경우 비과세·공제·감면·세액공제는 적용하지 않고 종합소득에 합산하지 않으며, 회사는 매월 19%로 원천징수할 수 있습니다. 특수관계기업 근무분은 제외됩니다. 조세특례제한법 제18조의2, 소득세법 제47조·제55조·제59조 기준. 2026-12-11 현행 법령 기준.'
OGDESC = '조세특례제한법 제18조의2'
TAGS = ['외국인근로자', '단일세율19%', '외국인연말정산', '근로소득세', '조선업외국인', '부산세무사']
ALTS = ['외국인 근로자 19% 단일세율 (표지)', '외국인 근로자 19% 단일세율 (상담 질문)', '외국인 근로자 19% 단일세율 (요건)', '외국인 근로자 19% 단일세율 (O·X 퀴즈)', '외국인 근로자 19% 단일세율 (비교)', '외국인 근로자 19% 단일세율 (주의할 점)', '외국인 근로자 19% 단일세율 (상담 안내)']

BODY = '''<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
조선·기계·IT 업체에서 외국인 엔지니어나 임원을 채용하는 경우가 늘고 있습니다. 외국인 근로자는 일반 근로자처럼 누진세율로 연말정산을 할 수도 있고, <b>급여 전체에 19% 단일세율</b>을 적용하는 특례를 선택할 수도 있습니다. 어느 쪽이 유리한지는 연봉에 따라 달라집니다. 오늘은 그 요건과 비교 방법을 정리해 드리겠습니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li>외국인 임원·직원(일용근로자 제외)이 <b>2026년 12월 31일 이전</b>에 국내에서 처음 근무를 시작했다면, 첫 근무일부터 <b>20년 이내</b> 과세기간의 근로소득에 <b>19% 단일세율</b>을 선택할 수 있습니다.</li><li>단일세율을 고르면 <b>비과세(일부 복리후생 급여 제외)·소득공제·세액공제가 적용되지 않고</b>, 급여 총액에 19%를 곱합니다(지방소득세 별도).</li><li>본인 공제만 있는 단순 계산으로는 연봉 <b>1억 원은 일반 계산이 유리</b>하고 <b>2억 원은 19%가 유리</b>합니다. 해마다 비교해 선택하세요.</li></ol>
<div class="small" style="margin-top:8px">(조세특례제한법 제18조의2, 소득세법 제47조·제55조·제59조 / 2026-12-11 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"외국인 엔지니어 연봉이 2억 원인데, 19%로 원천징수하는 게 맞나요?"</div>

<h2>사례로 먼저 보겠습니다</h2>
<p>부산의 조선 기자재 업체를 운영하시는 송○○ 대표님(가칭)은 2026년에 외국인 엔지니어를 연봉 <b>2억 원</b>, 외국인 관리자를 연봉 <b>1억 원</b>에 채용했습니다. 두 사람 모두 국내 첫 근무이고, 부양가족 없이 본인 공제만 받는다고 가정합니다.</p>
<p class="small">※ 이해를 돕기 위해 구성한 가상 사례입니다.</p>

<h2>1. 19% 단일세율 요건</h2>
<div class="tbl"><table>
<tr><th>구분</th><th>내용</th><th>근거</th></tr>
<tr><td>대상</td><td>외국인 임원·사용인(일용근로자 제외)</td><td>조특법 제18조의2②</td></tr>
<tr><td>근무 시작</td><td><b>2026년 12월 31일 이전</b>에 국내에서 최초로 근로 제공</td><td>같은 항</td></tr>
<tr><td>적용 기간</td><td>국내 최초 근무일부터 <b>20년 이내</b>에 끝나는 과세기간</td><td>같은 항</td></tr>
<tr><td>제외</td><td>외국인투자기업이 아닌 <b>특수관계기업</b>에 근로를 제공하는 경우</td><td>같은 항</td></tr>
<tr><td>효과</td><td>근로소득 × 19%. 비과세(시행령으로 정한 일부 복리후생 급여 비과세는 제외)·공제·감면·세액공제 미적용, 종합소득 합산 안 함</td><td>같은 조 ③</td></tr>
<tr><td>원천징수</td><td>매월 급여 × 19% 원천징수 가능, 신청 필요</td><td>같은 조 ④⑤</td></tr>
</table></div>
<p>2027년 이후 처음 입국해 근무를 시작하는 외국인은 현행 법률상 대상이 아닙니다. 적용기한 연장 여부는 세법 개정 공포 후 다시 확인해야 합니다.</p>

<h2>2. 연봉별 비교(본인 공제만 있는 단순 계산)</h2>
<div class="tbl"><table>
<tr><th>연봉</th><th>일반 계산 결정세액</th><th>19% 단일세율</th><th>유리한 쪽</th></tr>
<tr><td>1억 원</td><td>13,710,000</td><td>19,000,000</td><td>일반 계산</td></tr>
<tr><td>2억 원</td><td>48,795,000</td><td>38,000,000</td><td><b>19% 단일세율</b></td></tr>
<tr><td>3억 원</td><td>86,035,000</td><td>57,000,000</td><td><b>19% 단일세율</b></td></tr>
</table></div>
<p>일반 계산은 총급여에서 근로소득공제(제47조)와 본인 기본공제 150만 원을 빼고 기본세율(제55조)을 적용한 뒤 근로소득세액공제(제59조)와 표준세액공제 13만 원을 뺀 금액입니다. 부양가족·보험료·의료비·교육비 공제나 비과세 급여(식대 등)가 많으면 일반 계산이 더 유리해질 수 있습니다. 지방소득세(10%)는 양쪽 모두 별도입니다.</p>
<p class="small">※ python으로 계산·검산했습니다.</p>

<h2>3. 이렇게 점검하세요</h2>
<ul class="check">
<li>☐ 외국인 직원의 <b>국내 최초 근무일</b>(과거 국내 근무 이력 포함)을 확인했다.</li>
<li>☐ 연봉·부양가족·비과세 급여를 넣어 <b>두 방식의 세액을 비교</b>했다.</li>
<li>☐ 19%로 원천징수하려면 <b>신청서</b>를 받아 두었다.</li>
<li>☐ 관계사(특수관계기업)에서 근무하는지 확인했다.</li>
</ul>
<p>외국인 근로자의 연말정산은 거주자 여부, 조세조약까지 함께 봐야 하는 경우가 많습니다. 채용 단계부터 편하게 상담해 주세요.</p>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>근로계약서·급여대장</td><td>총급여·비과세 급여</td></tr>
<tr><td>여권·외국인등록증·출입국 기록</td><td>최초 근무일·거주자 여부</td></tr>
<tr><td>부양가족 자료</td><td>일반 계산 공제액</td></tr>
<tr><td>회사 간 관계 자료</td><td>특수관계기업 여부</td></tr>
</table></div>
''' + _CTA

BASIS = '2026.12.11 현행 법령 기준'
def HD(): return '<div class="ver">2026 Ver.</div><div class="brand"><img src="mark.png">세무법인 인성</div>'
def FT(n, basis=True, law=''): return (f'<div class="basis">{law + " · " if law else ""}{BASIS}</div>' if basis else '') + f'<div class="pg">{n} / 7</div>'

_S217 = runpy.run_path(os.path.join(_D, 'spec217.py'))

CARDS = [
# 1 표지
f'''<div class="c bg-navy">{HD()}
<div class="bokeh" style="left:90px;top:220px;width:120px;height:120px;background:#ffe3b0;opacity:.3"></div>
<div class="bokeh" style="left:860px;top:260px;width:90px;height:90px;background:#9fe0ff;opacity:.35"></div>
<div class="cv-glow"></div>
<img class="ch" src="ch/smile-wave.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">외국인 직원 근로소득세</div><div class="t">19% 단일세율,<br>고를 수 있어요</div><div class="series">종합소득세 절세 series 28편</div></div>
{FT(1, False)}</div>''',
# 2 대화
f'''<div class="c dk bg-sky">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#1b5fa8">대표님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:820px"><div class="who">송○○ 대표님</div><div class="say">외국인 엔지니어<br>연봉 2억 원,<br><span class="mk">19%</span>가 맞나요?</div></div>
<div class="bub r" style="right:60px;top:690px;width:660px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">2억 원이면<br><span class="hl">19%가 유리</span>해요</div></div>
<img class="ch" src="ch/wink-thumb.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#1b5fa8">요건 보기 →</div>
{FT(2, False)}</div>''',
# 3 요건
f'''<div class="c bg-forest">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">이런 외국인 직원이면</div><div class="h1" style="margin-top:8px">19% 선택 가능</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#e0463c">①</div><div class="tx">국내 첫 근무<br><span style="color:#c0392b">2026.12.31. 이전</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">첫 근무일부터<br><span style="color:#1b5fa8">20년 이내</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">③</div><div class="tx">일용직 · 특수관계기업<br><span style="color:#1f8a57">제외</span></div></div>
</div>
{FT(3, True, '조특법 제18조의2②')}</div>''',
# 4 OX
f'''<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:62px;font-weight:900;line-height:1.3;letter-spacing:-2px">19%를 선택해도<br>식대 비과세·의료비<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">공제는 받는다?</span></div>
<div class="ox x" style="left:60px;top:600px"></div>
<img class="ch" src="ch/wow-none.svg" style="left:470px;top:580px;width:480px">
<div class="note" style="top:1000px">정답은 <b class="hl" style="font-weight:900">X</b>! 단일세율이면<br><b style="font-weight:900">비과세·공제가 모두 빠져요.</b></div>
{FT(4, True, '조특법 제18조의2③')}</div>''',
# 5 비교
f'''<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">본인 공제만 있는 단순 계산 (가상 사례)</div><div class="h1" style="font-size:62px;margin-top:6px">연봉 2억 원</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>일반 계산</small><b style="color:#ff5c8a">4,880만</b></div><div class="op">vs</div><div class="bx"><small>19% 단일</small><b style="color:#2fa36b">3,800만</b></div></div>
<div class="total" style="top:610px"><small>연봉 1억 원이면 반대</small><b>약 1,080만 원 절세</b><span>1억: 일반 1,371만 vs 19% 1,900만</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e"><b style="color:#e0463c">참고</b><br>· 지방소득세 별도<br>· 공제가 많으면 결과 달라짐</div>
{FT(5, True, '소득세법 제47조·제55조·제59조')}</div>''',
# 6 주의
f'''<div class="c bg-orange">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#fff3c4;font-size:34px">이것만은 꼭</div><div class="h1" style="margin-top:8px">주의할 점</div></div>
<div class="rows" style="top:390px">
 <div class="row"><div class="ic" style="background:#e0463c">①</div><div class="tx">2027년 첫 입국자<br><span style="color:#c0392b">현행법상 대상 아님</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">매월 19% 원천징수<br><span style="color:#1b5fa8">신청서 필요</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">③</div><div class="tx">해마다<br><span style="color:#1f8a57">두 방식 비교</span></div></div>
</div>
{FT(6, True, '조특법 제18조의2②④⑤')}</div>''',
# 7 상담 안내
_S217['CARDS'][6].replace('공익 출연 전에', '외국인 직원 채용 시').replace('<span class="hl">기한</span> 확인!', '<span class="hl">세율</span> 비교!').replace('2026.11.27 현행', '2026.12.11 현행'),
]
