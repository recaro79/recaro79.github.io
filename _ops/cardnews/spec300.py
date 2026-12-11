import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]

NUM = 300
SLUG = 'new-corporation-first-fiscal-year-tax'
CAT = '법인세'
DATE = '2026-12-11'
TITLE = '올해 법인을 새로 세우셨다면 첫 법인세는 이렇게 — 첫 사업연도는 설립등기일부터, 1년이 안 되면 과세표준을 1년으로 환산해 세율 적용(10% 구간 2억 원이 줄어드는 효과), 첫해 중간예납 없음, 12월 결산이면 2027년 3월 31일 신고'
DESC = '새로 설립한 법인의 최초 사업연도는 설립등기일에 시작합니다. 사업연도가 1년 미만이면 과세표준을 월수로 나누고 12를 곱해 1년으로 환산한 금액에 세율을 적용한 뒤 다시 월수/12를 곱합니다(1개월 미만은 1개월). 그래서 6개월 사업연도라면 10% 세율 구간이 사실상 1억 원이 됩니다. 신설 법인의 최초 사업연도는 중간예납이 없습니다. 법인세법 제55조②·제63조, 시행령 제4조·제92조 기준. 2026-12-11 현행 법령 기준.'
OGDESC = '법인세법 제55조②·제60조·제63조, 시행령 제4조·제92조'
TAGS = ['신설법인', '첫사업연도', '법인세율', '사업연도환산', '법인설립', '부산세무사']
ALTS = ['신설 법인 첫 법인세 (표지)', '신설 법인 첫 법인세 (상담 질문)', '신설 법인 첫 법인세 (계산 방법)', '신설 법인 첫 법인세 (O·X 퀴즈)', '신설 법인 첫 법인세 (계산)', '신설 법인 첫 법인세 (일정)', '신설 법인 첫 법인세 (상담 안내)']

BODY = '''<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
올해 개인사업자에서 법인으로 바꾸시거나 새로 법인을 세우신 대표님들께서 <b>"첫해 이익이 1억 5천만 원이면 2억 원 이하니까 10%만 내면 되죠?"</b>라고 물으십니다. 그런데 <b>첫 사업연도가 1년이 안 되면</b> 세율 구간도 그 기간만큼 줄어드는 효과가 있습니다. 오늘은 신설 법인의 첫 법인세를 정리해 드리겠습니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li>법인의 첫 사업연도는 <b>설립등기일</b>에 시작해 정관에서 정한 사업연도 종료일에 끝납니다.</li><li>사업연도가 1년 미만이면 과세표준을 <b>1년으로 환산</b>해 세율을 적용하고 다시 기간만큼 줄입니다. 6개월이면 10% 구간이 사실상 <b>1억 원</b>입니다(1개월 미만 일수는 1개월).</li><li>새로 설립한 법인의 <b>첫 사업연도는 중간예납이 없고</b>, 12월 결산이면 <b>2027년 3월 31일</b>까지 신고·납부합니다.</li></ol>
<div class="small" style="margin-top:8px">(법인세법 제55조②·제60조·제63조①, 법인세법 시행령 제4조①·제92조 / 2026-12-11 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"7월에 법인을 세웠고 올해 이익이 1억 5천만 원쯤 될 것 같습니다. 법인세는 1,500만 원이면 되나요?"</div>

<h2>사례로 먼저 보겠습니다</h2>
<p>㈜○○(가칭, 12월 결산)은 <b>2026년 7월 10일</b> 설립등기를 했고, 첫 사업연도(2026.7.10.~12.31.)의 과세표준이 <b>1억 5천만 원</b>으로 예상됩니다.</p>
<p class="small">※ 이해를 돕기 위해 구성한 가상 사례입니다. 세액공제·감면은 반영하지 않았습니다.</p>

<h2>1. 계산 방법</h2>
<div class="tbl"><table>
<tr><th>단계</th><th>내용</th><th>금액</th></tr>
<tr><td>① 사업연도 월수</td><td>7월 10일~12월 31일 = 5개월 22일 → 1개월 미만은 1개월(시행령 제92조)</td><td>6개월</td></tr>
<tr><td>② 1년 환산 과세표준</td><td>1억 5천만 원 ÷ 6 × 12</td><td>3억 원</td></tr>
<tr><td>③ 환산 과세표준 세액</td><td>2천만 원 + (3억 − 2억) × 20%</td><td>4,000만 원</td></tr>
<tr><td>④ <b>산출세액</b></td><td>4,000만 원 × 6/12</td><td><b>2,000만 원</b></td></tr>
<tr><td>참고</td><td>1억 5천만 원 × 10%로 단순 계산했다면</td><td>1,500만 원</td></tr>
</table></div>
<p class="small">※ python으로 계산·검산했습니다. 2026년 1월 1일 이후 개시하는 사업연도 세율(10·20·22·25%)을 적용했습니다(<a href="/column/144-corporate-tax-rate-2026.html">칼럼 144</a>).</p>
<p>즉 6개월짜리 첫 사업연도에서는 10% 세율이 적용되는 구간이 1년 기준 2억 원의 절반인 <b>1억 원</b>이 되는 셈입니다. 첫해 이익이 그보다 적다면(예: 과세표준 8천만 원 → 환산 1억 6천만 원) 결과는 단순 계산과 같은 <b>800만 원</b>입니다.</p>

<h2>2. 꼭 알아 두실 일정</h2>
<div class="tbl"><table>
<tr><th>구분</th><th>내용</th><th>근거</th></tr>
<tr><td>첫 사업연도 시작</td><td><b>설립등기일</b>(설립 전 손익을 법인에 귀속시킨 경우 1년을 넘지 않는 범위에서 예외)</td><td>시행령 제4조①②</td></tr>
<tr><td>중간예납</td><td>합병·분할이 아닌 <b>새로 설립된 법인의 최초 사업연도는 제외</b></td><td>법 제63조①</td></tr>
<tr><td>법인세 신고</td><td>사업연도 종료일이 속하는 달의 말일부터 <b>3개월 이내</b>(12월 결산: 2027년 3월 31일)</td><td>법 제60조①</td></tr>
<tr><td>사업연도 변경</td><td>바꾸려면 직전 사업연도 종료일부터 3개월 안에 신고</td><td>법 제7조①</td></tr>
</table></div>

<h2>3. 점검 포인트</h2>
<ul class="check">
<li>☐ 설립등기일과 정관상 <b>사업연도 종료일</b>을 확인했다.</li>
<li>☐ 첫해 이익을 <b>1년 환산</b>해 세율 구간을 미리 계산했다.</li>
<li>☐ 개인사업자에서 전환했다면 <b>창업중소기업 감면</b> 대상이 아닐 수 있다는 점을 확인했다(<a href="/column/129-startup-sme-tax-reduction.html">칼럼 129</a>, <a href="/column/16-incorporation-conversion.html">칼럼 16</a>).</li>
<li>☐ 12월 결산 전에 대표 급여·퇴직금 규정 등 <b>결산 점검</b>을 마쳤다(<a href="/column/286-year-end-corporate-closing-checklist.html">칼럼 286</a>).</li>
</ul>
<p>법인의 첫해는 장부·규정·신고 일정이 모두 처음이라 놓치기 쉽습니다. 첫 결산 전에 편하게 상담해 주세요.</p>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>법인 등기부등본·정관</td><td>설립등기일·사업연도</td></tr>
<tr><td>가결산 손익계산서</td><td>예상 과세표준</td></tr>
<tr><td>개인사업자 폐업·양수도 자료(전환한 경우)</td><td>감면·이월과세 검토</td></tr>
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
<img class="ch" src="ch/wink-thumb.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">신설 법인 첫 법인세</div><div class="t">첫해 1억 5천만 원,<br>10%면 될까요?</div><div class="series">법인세 절세 series 17편</div></div>
{FT(1, False)}</div>''',
# 2 대화
f'''<div class="c dk bg-cream">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#a0522d">대표님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:820px"><div class="who">㈜○○ 대표님</div><div class="say">7월 설립, 이익<br><span class="mk">1억 5천만 원</span>이면<br>10%죠?</div></div>
<div class="bub r" style="right:60px;top:690px;width:660px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">6개월이라 환산하면<br><span class="hl">2,000만 원</span>이에요</div></div>
<img class="ch" src="ch/smile-doc.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#a0522d">계산 보기 →</div>
{FT(2, False)}</div>''',
# 3 계산 방법
f'''<div class="c bg-forest">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">사업연도가 1년 미만이면</div><div class="h1" style="margin-top:8px">1년 환산 계산</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#e0463c">①</div><div class="tx">과세표준 ÷ 월수 × 12<br><span style="color:#c0392b">1개월 미만은 1개월</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">환산 금액에<br><span style="color:#1b5fa8">세율 적용</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">③</div><div class="tx">× 월수 ÷ 12<br><span style="color:#1f8a57">산출세액</span></div></div>
</div>
{FT(3, True, '법인세법 제55조②, 시행령 제92조')}</div>''',
# 4 OX
f'''<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:62px;font-weight:900;line-height:1.3;letter-spacing:-2px">새로 세운 법인도<br>첫해 8월에<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">중간예납한다?</span></div>
<div class="ox x" style="left:60px;top:600px"></div>
<img class="ch" src="ch/wow-none.svg" style="left:470px;top:580px;width:480px">
<div class="note" style="top:1000px">정답은 <b class="hl" style="font-weight:900">X</b>! 신설 법인의<br><b style="font-weight:900">최초 사업연도는 제외</b>예요.</div>
{FT(4, True, '법인세법 제63조①')}</div>''',
# 5 계산
f'''<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">7.10. 설립 · 과세표준 1.5억 (가상)</div><div class="h1" style="font-size:62px;margin-top:6px">첫 법인세</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>1년 환산</small><b style="color:#2fa36b">3억</b></div><div class="op">→</div><div class="bx"><small>환산 세액</small><b style="color:#ff5c8a">4,000만</b></div></div>
<div class="total" style="top:610px"><small>× 6/12</small><b>2,000만 원</b><span>단순 10% 계산 1,500만 원과 차이</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e"><b style="color:#e0463c">6개월 사업연도</b>면<br>10% 구간이 사실상<br>1억 원이에요</div>
{FT(5, True, '법인세법 제55조, 시행령 제92조')}</div>''',
# 6 일정
f'''<div class="c bg-night">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:34px">12월 결산 신설 법인</div><div class="h1" style="margin-top:8px">첫해 일정</div></div>
<div class="rows" style="top:390px">
 <div class="row"><div class="ic" style="background:#2fa36b">①</div><div class="tx">사업연도 시작<br><span style="color:#1f8a57">설립등기일</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">첫해 중간예납<br><span style="color:#1b5fa8">없음</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">법인세 신고·납부<br><span style="color:#c0392b">2027년 3월 31일</span></div></div>
</div>
{FT(6, True, '법인세법 제60조①·제63조①, 시행령 제4조①')}</div>''',
# 7 상담 안내
_S217['CARDS'][6].replace('공익 출연 전에', '첫 결산 전에').replace('<span class="hl">기한</span> 확인!', '<span class="hl">세액</span> 미리 계산!').replace('2026.11.27 현행', '2026.12.11 현행'),
]
