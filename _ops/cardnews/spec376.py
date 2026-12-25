import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]
CTA = runpy.run_path(os.path.join(_D, 'cta.py'))['CTA']

NUM = 376
SLUG = 'profit-sharing-sme-bonus-tax-benefit-2027'
CAT = '법인세·종합소득세'
DATE = '2026-12-25'
TITLE = '직원에게 경영성과급을 주시는 중소기업 사장님께 — 성과공유 중소기업이면 회사는 성과급의 10% 세액공제, 직원은 성과급 소득세 50% 감면, 2027년 지급분부터 직원 감면 기준이 총급여 8천만 원 미만으로 넓어집니다(2027년 말까지)'
DESC = '조세특례제한법 제19조에 따라 「중소기업 인력지원 특별법」상 성과공유 중소기업이 상시근로자에게 2027년 12월 31일까지 경영성과급을 지급하면 회사는 성과급의 10%를 법인세(개인사업자는 사업소득세)에서 공제하고(상시근로자 수가 줄면 제외), 근로자는 성과급에 대한 소득세의 50%를 감면받습니다. 2026년 12월 22일 공포된 개정법(법률 제22152호)으로 2027년 1월 1일 이후 지급받는 성과급부터 근로자 감면 제외 기준이 "총급여 7천만 원 초과"에서 "8천만 원 이상"으로 바뀝니다(부칙 제6조). 최대주주·대표자와 그 가족은 제외. 2026-12-25 공포 법령 기준.'
OGDESC = '조세특례제한법 제19조(2027.1.1. 시행), 시행령 제17조, 법률 제22152호 부칙 제6조'
TAGS = ['경영성과급', '성과공유기업', '중소기업', '세액공제', '직원복지', '부산세무사']
ALTS = ['성과공유 경영성과급 (표지)', '성과공유 경영성과급 (상담 질문)', '성과공유 경영성과급 (혜택)', '성과공유 경영성과급 (O·X 퀴즈)', '성과공유 경영성과급 (계산 예시)', '성과공유 경영성과급 (챙길 것)', '성과공유 경영성과급 (상담 안내)']

BODY = """<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
연말·연초에 직원들에게 성과급을 주시는 사장님이 많으십니다. 회사가 <b>「중소기업 인력지원 특별법」에 따른 성과공유 중소기업</b>이라면 성과급에 세금 혜택이 붙습니다. <b>회사는 성과급의 10%를 세액공제</b>받고, <b>직원은 성과급에 대한 소득세의 절반을 감면</b>받습니다. <b>2026년 12월 22일 공포된 개정 조세특례제한법</b>으로 <b>2027년 1월 1일 이후 받는 성과급</b>부터는 직원 감면 대상이 <b>총급여 8천만 원 미만</b>으로 조금 넓어졌습니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li><b>회사</b>: 성과공유 중소기업이 상시근로자에게 2027년 12월 31일까지 경영성과급을 주면 <b>성과급의 10%</b>를 법인세(개인사업자는 사업소득세)에서 공제합니다. 단, 그해 상시근로자 수가 전년보다 줄면 공제하지 않습니다.</li><li><b>직원</b>: 같은 기간 받은 경영성과급에 대한 <b>소득세의 50%를 감면</b>합니다. 2027년 지급분부터 제외 기준이 <b>총급여 7천만 원 초과 → 8천만 원 이상</b>으로 바뀝니다.</li><li>최대주주·대표자와 그 배우자·직계존비속·친족은 제외되고, 직원은 성과급을 받은 달의 다음 달 말일까지 회사에 감면신청서를 내야 합니다.</li></ol>
<div class="small" style="margin-top:8px">(조세특례제한법 제19조, 시행령 제17조, 법률 제22152호(2026. 12. 22. 공포) 부칙 제1조·제6조 / 2026-12-25 공포 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"연봉 7,500만 원인 팀장님에게도 성과급을 주는데, 이분도 소득세 감면을 받을 수 있나요?"</div>

<h2>1. 누가, 어떤 혜택을 받나요</h2>
<div class="tbl"><table>
<tr><th>구분</th><th>내용</th><th>근거</th></tr>
<tr><td>대상 회사</td><td>「중소기업 인력지원 특별법」 제27조의2①에 따른 성과공유 중소기업</td><td>조특법 제19조①</td></tr>
<tr><td>대상 성과급</td><td>같은 법 시행령 제26조의2①1호에 따른 성과급</td><td>시행령 제17조②</td></tr>
<tr><td>회사 혜택</td><td>성과급 × <b>10%</b> 세액공제(상시근로자 수 감소 시 제외, 공제 못 한 금액은 10년 이월)</td><td>제19조①, 제144조</td></tr>
<tr><td>직원 혜택</td><td>성과급에 대한 소득세 × <b>50%</b> 감면</td><td>제19조②</td></tr>
<tr><td>직원 제외</td><td>총급여 <b>8천만 원 이상</b>(2026년 지급분까지는 7천만 원 초과), 최대주주·대표자와 그 가족</td><td>제19조②, 시행령 제17조⑥</td></tr>
<tr><td>적용기한</td><td colspan="2">2027년 12월 31일까지 지급하는 성과급</td></tr>
</table></div>
<p class="small">※ 회사 공제의 "상시근로자"에서는 1년 미만 계약직, 월 60시간 미만 단시간근로자, 임원, 최대주주와 그 가족, 총급여 8천만 원 이상 근로자 등이 빠집니다(시행령 제17조①).</p>

<h2>2. 계산 예시 (가상 사례)</h2>
<p>총급여 <b>7,500만 원</b>(성과급 500만 원 포함)인 팀장님이 근로소득만 있고 소득공제는 본인 기본공제 150만 원만 있다고 가정하면,</p>
<div class="tbl"><table>
<tr><th>구분</th><th>계산</th><th>금액</th></tr>
<tr><td>근로소득금액</td><td>7,500만 − 근로소득공제 1,350만</td><td>6,150만 원</td></tr>
<tr><td>산출세액</td><td>과세표준 6,000만 원 → 624만 + 1,000만 × 24%</td><td>864만 원</td></tr>
<tr><td>직원 감면(2027년 지급분)</td><td>864만 × 500만/7,500만 × 50%</td><td><b>약 28만 8천 원</b></td></tr>
<tr><td>직원 감면(2026년 지급분)</td><td>총급여 7천만 원 초과로 제외</td><td>0원</td></tr>
<tr><td>회사 세액공제</td><td>500만 × 10%</td><td><b>50만 원</b></td></tr>
</table></div>
<p class="small">※ python으로 계산·검산한 가상 사례입니다(시행령 제17조⑦ 계산식). 다른 공제·감면, 지방소득세, 농어촌특별세 등에 따라 달라질 수 있습니다. 회사 세액공제는 이 팀장님이 시행령의 상시근로자(총급여 8천만 원 미만 등)에 해당한다고 본 금액입니다.</p>

<h2>3. 챙겨 두실 것</h2>
<ul class="check">
<li>☐ 회사가 <b>성과공유 중소기업</b>(「중소기업 인력지원 특별법」 제27조의2 요건)인지 먼저 확인하세요.</li>
<li>☐ 성과급이 같은 법 시행령의 <b>경영성과급</b>에 해당하도록 지급 기준을 갖춰 두세요.</li>
<li>☐ 직원은 성과급을 받은 달의 <b>다음 달 말일까지</b> 감면신청서를 회사에 내고, 회사는 그다음 달 말일까지 감면 대상 명세서를 세무서에 냅니다.</li>
<li>☐ 성과급을 주는 해에 <b>상시근로자 수가 줄면</b> 회사 공제가 없으니 인원 변동도 함께 보세요.</li>
<li>☐ 2028년 이후 지급분은 현행 법률상 대상이 아닙니다(적용기한 연장 여부 확인 필요).</li>
</ul>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>성과공유기업 확인 서류</td><td>대상 회사 여부</td></tr>
<tr><td>성과급 지급 규정·지급 명세</td><td>경영성과급 해당 여부·금액</td></tr>
<tr><td>급여대장(전년·당해)</td><td>상시근로자 수, 직원별 총급여</td></tr>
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
<img class="ch" src="ch/wink-piggy.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">성과공유 중소기업 성과급</div><div class="t">회사 10% 공제<br>직원 50% 감면</div><div class="series">법인세 절세 series 22편</div></div>
{FT(1, False)}</div>""",
f"""<div class="c dk bg-cream">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#a0522d">대표님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:840px"><div class="who">조○○ 대표님</div><div class="say">연봉 7,500만 원 팀장님도<br>성과급 소득세<br><span class="mk">감면되나요?</span></div></div>
<div class="bub r" style="right:60px;top:690px;width:680px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">2027년 지급분부터는<br><span class="hl">됩니다</span></div></div>
<img class="ch" src="ch/smile-thumb.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#a0522d">혜택 보기 →</div>
{FT(2, False)}</div>""",
f"""<div class="c bg-navy">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">2027년 말까지 지급하는 경영성과급</div><div class="h1" style="margin-top:8px">세금 혜택</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#e0463c">회</div><div class="tx">회사: 성과급의<br><span style="color:#c0392b">10% 세액공제</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">직</div><div class="tx">직원: 성과급 소득세<br><span style="color:#1b5fa8">50% 감면</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">↑</div><div class="tx">직원 기준 확대<br><span style="color:#1f8a57">총급여 8천만 원 미만</span></div></div>
</div>
{FT(3, True, '조특법 제19조①②')}</div>""",
f"""<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:60px;font-weight:900;line-height:1.3;letter-spacing:-2px">대표님 자녀인 직원도<br>성과급 소득세를<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">감면받는다?</span></div>
<div class="ox x" style="left:60px;top:640px"></div>
<img class="ch" src="ch/wow-none.svg" style="left:470px;top:620px;width:460px">
<div class="note" style="top:1020px">정답은 <b class="hl" style="font-weight:900">X</b>! 최대주주·대표자와<br><b style="font-weight:900">그 가족은 제외</b>예요.</div>
{FT(4, True, '시행령 제17조⑥')}</div>""",
f"""<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">총급여 7,500만·성과급 500만 원 (가상)</div><div class="h1" style="font-size:62px;margin-top:6px">세금 혜택</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>직원 감면</small><b style="color:#2fa36b;font-size:54px">약 28.8만</b></div><div class="op">+</div><div class="bx"><small>회사 공제</small><b style="color:#2fa36b;font-size:54px">50만</b></div></div>
<div class="total" style="top:610px"><small>864만 × 500/7,500 × 50%</small><b>직원 약 28만 원</b><span>2026년 지급분은 0원</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e">상시근로자 수가 줄면<br><b style="color:#e0463c">회사 공제는 없어요</b></div>
{FT(5, True, '시행령 제17조⑦')}</div>""",
f"""<div class="c bg-night">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:34px">성과급 주기 전에</div><div class="h1" style="margin-top:8px">이렇게 준비</div></div>
<div class="rows" style="top:390px">
 <div class="row"><div class="ic" style="background:#2fa36b">①</div><div class="tx">성과공유 중소기업<br><span style="color:#1f8a57">해당 여부 확인</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">경영성과급<br><span style="color:#1b5fa8">지급 기준 마련</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">직원 감면신청서<br><span style="color:#c0392b">다음 달 말일까지</span></div></div>
</div>
{FT(6, True, '조특법 제19조, 시행령 제17조⑨')}</div>""",
CTA('성과급 세금 혜택,', '<span class="hl">회사와 직원</span> 모두 챙기세요!', '2026.12.25'),
]
