import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]
CTA = runpy.run_path(os.path.join(_D, 'cta.py'))['CTA']

NUM = 342
SLUG = 'third-party-business-succession-tax-relief-2028'
CAT = '양도소득세·법인세'
DATE = '2026-12-25'
TITLE = '자녀가 아닌 직원·동종업체에 회사를 넘기셔도 세금 혜택 — 2028~2030년 기업승계 양도세 20% 감면(경영 연수 × 5천만 원 한도), 넘겨받은 회사는 5년간 소득·법인세 10% 감면(연 5억 원 한도)'
DESC = '2026년 12월 22일 공포된 개정 조세특례제한법(법률 제22152호)으로 신설된 제30조의8에 따라, 20년 이상 경영한 60세 이상 최대주주가 중소·중견기업의 주식등(또는 개인사업자의 사업용 자산)을 같은 업종을 10년 이상 경영한 내국인이나 5년 이상 근무한 임직원 등에게 2028년 1월 1일부터 2030년 12월 31일까지 기업승계를 위해 양도하면 양도소득세의 20%(경영 연수×5천만 원 한도)를 감면하고, 승계기업은 5년간 승계 사업장 소득에 대한 소득세·법인세의 10%(연 5억 원 한도)를 감면받습니다. 2026-12-25 공포 법령 기준.'
OGDESC = '조세특례제한법 제30조의8(2028.1.1. 시행), 법률 제22152호 부칙 제1조·제13조'
TAGS = ['기업승계', '양도소득세감면', '가업승계', '중소기업', '2027세법개정', '부산세무사']
ALTS = ['제3자 기업승계 감면 (표지)', '제3자 기업승계 감면 (상담 질문)', '제3자 기업승계 감면 (요건)', '제3자 기업승계 감면 (O·X 퀴즈)', '제3자 기업승계 감면 (계산 예시)', '제3자 기업승계 감면 (챙길 것)', '제3자 기업승계 감면 (상담 안내)']

BODY = """<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
"자녀가 회사를 이어받지 않겠다고 해서, 오래 함께한 직원이나 같은 업종 사장님께 넘기고 싶다"는 대표님들이 늘고 있습니다. 지금까지 세금 혜택은 주로 <b>자녀에게 물려주는 가업승계</b>(<a href="/column/336-family-business-inheritance-deduction-2027-reform.html">칼럼 336</a>·<a href="/column/338-family-business-succession-gift-2027-reform.html">칼럼 338</a>)에 있었는데, <b>2026년 12월 22일 공포된 개정 조세특례제한법</b>으로 <b>가족이 아닌 사람에게 회사를 넘기는 기업승계</b>에도 세금 감면이 새로 생겼습니다(제30조의8, <b>2028년 1월 1일 시행</b>).</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li><b>넘기는 대표님</b>: 20년 이상 경영한 60세 이상 최대주주가 <b>2028~2030년</b>에 기업승계를 위해 주식(또는 사업용 자산)을 양도하면 <b>양도소득세 20% 감면</b>(한도 <b>경영 연수 × 5천만 원</b>).</li><li><b>넘겨받는 사람</b>: 같은 업종(표준산업분류 대분류)을 <b>10년 이상 경영</b>한 내국인, 또는 그 회사에서 <b>5년 이상 근무</b>한 임직원 등.</li><li><b>넘겨받은 회사</b>: 다음 과세연도부터 5년간 승계 사업장 소득의 <b>소득세·법인세 10% 감면</b>(연 5억 원 한도), 지분 유지·고용 90% 등 사후관리.</li></ol>
<div class="small" style="margin-top:8px">(조세특례제한법 제30조의8(2028. 1. 1. 시행), 법률 제22152호(2026. 12. 22. 공포) 부칙 제1조제2호·제13조 / 2026-12-25 공포 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"자식들은 회사를 안 맡겠다고 하고, 20년 같이 일한 공장장에게 넘기고 싶습니다. 세금 혜택이 있나요?"</div>

<h2>1. 요건</h2>
<div class="tbl"><table>
<tr><th>구분</th><th>요건 (제30조의8①)</th></tr>
<tr><td>회사</td><td>상증법상 중소기업 또는 중견기업, 가업상속공제 별표 업종 등을 주된 사업으로 하는 기업(타인 기술·노하우로 하는 사업 등 제외)</td></tr>
<tr><td>양도인(넘기는 분)</td><td>그 회사를 <b>20년 이상</b> 계속 경영, <b>최대주주</b>, <b>60세 이상</b> 거주자</td></tr>
<tr><td>양수인(넘겨받는 분)</td><td>① 같은 업종을 주된 사업으로 하는 기업을 <b>10년 이상</b> 경영한 내국인 ② 그 회사 사업장에서 <b>5년 이상</b> 근무한 임원·직원 ③ 이와 유사한 자로서 시행령 요건 충족</td></tr>
<tr><td>양도 대상·기간</td><td>대통령령으로 정하는 비율 이상의 주식등을 <b>2028.1.1.~2030.12.31.</b>에 양도</td></tr>
</table></div>
<p class="small">※ 개인사업자는 사업용 자산을 같은 방식으로 양도하면 감면됩니다(제30조의8②, 최대주주 요건 제외). 감면 대상 소득은 사업용 자산 비중을 고려해 시행령으로 계산합니다.</p>

<h2>2. 감면 내용</h2>
<div class="tbl"><table>
<tr><th>대상</th><th>감면</th><th>한도</th><th>사후관리</th></tr>
<tr><td>넘기는 대표님</td><td>양도소득세의 <b>20%</b></td><td>경영 연수 × 5천만 원</td><td>양수인이 5년 안에 다시 양도인에게 되팔면 추징</td></tr>
<tr><td>넘겨받은 회사(승계기업)</td><td>승계 사업장 소득에 대한 소득세·법인세의 <b>10%</b>, 5년</td><td>연 5억 원</td><td>지분 감소, 자산 임대·40% 이상 처분, 정규직 수·총급여 평균 90% 미달, 1년 이상 휴업·폐업 등이면 추징</td></tr>
</table></div>

<h2>3. 계산 예시 (가상 사례)</h2>
<div class="tbl"><table>
<tr><th>양도인 경영 연수</th><th>감면 한도</th><th>감면 대상 양도소득세</th><th>감면액</th></tr>
<tr><td>20년</td><td>10억 원</td><td>3억 원</td><td>6천만 원</td></tr>
<tr><td>25년</td><td>12억 5천만 원</td><td>10억 원</td><td><b>2억 원</b></td></tr>
<tr><td>40년</td><td>20억 원</td><td>20억 원</td><td>4억 원</td></tr>
</table></div>
<p class="small">※ python으로 계산·검산한 가상 사례입니다. 감면 대상 양도소득세는 시행령으로 정하는 사업용 자산 비중 등을 반영한 금액이며, 농어촌특별세 등은 별도로 검토해야 합니다.</p>

<h2>4. 챙겨 두실 것</h2>
<ul class="check">
<li>☐ <b>2028년 1월 1일 이후</b> 양도분부터 적용됩니다. 그 전에 넘기시면 감면이 없습니다.</li>
<li>☐ 넘겨받을 분이 <b>같은 업종 10년 경영자</b> 또는 <b>5년 이상 근무 임직원</b>인지 확인하세요.</li>
<li>☐ 양도하는 지분 비율, 기업승계의 구체적인 방법은 시행령으로 정해집니다. 시행령이 나오면 이 글을 보완하겠습니다.</li>
<li>☐ 감면은 과세표준 신고 때 신청해야 합니다(제30조의8⑥).</li>
</ul>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>법인 등기부등본·주주명부</td><td>경영 기간·최대주주 여부</td></tr>
<tr><td>재무제표·자산 목록</td><td>사업용 자산 비중</td></tr>
<tr><td>양수인 경력 자료</td><td>동종업 경영 10년·근무 5년</td></tr>
</table></div>
""" + _CTA

BASIS = '2026.12.25 공포 법령 기준'
def HD(): return '<div class="ver">2026 Ver.</div><div class="brand"><img src="mark.png">세무법인 인성</div>'
def FT(n, basis=True, law=''): return (f'<div class="basis">{law + " · " if law else ""}{BASIS}</div>' if basis else '') + f'<div class="pg">{n} / 7</div>'

CARDS = [
f"""<div class="c bg-forest">{HD()}
<div class="bokeh" style="left:90px;top:220px;width:120px;height:120px;background:#d9ffb0;opacity:.3"></div>
<div class="bokeh" style="left:860px;top:260px;width:90px;height:90px;background:#ffffff;opacity:.25"></div>
<div class="cv-glow"></div>
<img class="ch" src="ch/smile-wave.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">직원·동종업체에 회사 넘기면</div><div class="t">기업승계<br>양도세 20% 감면</div><div class="series">세법 개정 series 14편</div></div>
{FT(1, False)}</div>""",
f"""<div class="c dk bg-cream">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#a0522d">대표님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:840px"><div class="who">박○○ 대표님</div><div class="say">자녀 대신<br>공장장에게 넘기면<br><span class="mk">혜택 있나요?</span></div></div>
<div class="bub r" style="right:60px;top:690px;width:680px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">2028년부터<br><span class="hl">20% 감면</span>돼요</div></div>
<img class="ch" src="ch/smile-doc.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#a0522d">요건은? →</div>
{FT(2, False)}</div>""",
f"""<div class="c bg-navy">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">2028~2030년 양도</div><div class="h1" style="margin-top:8px">요건 3가지</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#2fa36b">①</div><div class="tx">넘기는 분<br><span style="color:#1f8a57">20년 경영·60세 이상</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">받는 분<br><span style="color:#1b5fa8">동종 10년·근무 5년</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">회사<br><span style="color:#c0392b">중소·중견기업</span></div></div>
</div>
{FT(3, True, '조특법 제30조의8①')}</div>""",
f"""<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:60px;font-weight:900;line-height:1.3;letter-spacing:-2px">2027년에 직원에게<br>회사를 넘겨도<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">20% 감면된다?</span></div>
<div class="ox x" style="left:60px;top:640px"></div>
<img class="ch" src="ch/wow-none.svg" style="left:470px;top:620px;width:460px">
<div class="note" style="top:1020px">정답은 <b class="hl" style="font-weight:900">X</b>! <b style="font-weight:900">2028년 1월 1일</b>부터<br>2030년 말까지 양도분이에요.</div>
{FT(4, True, '조특법 제30조의8, 부칙 제13조')}</div>""",
f"""<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">경영 25년 대표님 (가상)</div><div class="h1" style="font-size:62px;margin-top:6px">양도세 감면</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>양도소득세</small><b style="color:#ff5c8a;font-size:58px">10억</b></div><div class="op">×20%</div><div class="bx"><small>감면액</small><b style="color:#2fa36b;font-size:58px">2억</b></div></div>
<div class="total" style="top:610px"><small>감면 한도</small><b>12억 5천만 원</b><span>경영 연수 25년 × 5천만 원</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e">받은 회사는<br><b style="color:#e0463c">5년간 10% 감면</b></div>
{FT(5, True, '조특법 제30조의8①④')}</div>""",
f"""<div class="c bg-night">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:34px">승계 전</div><div class="h1" style="margin-top:8px">챙길 것</div></div>
<div class="rows" style="top:390px">
 <div class="row"><div class="ic" style="background:#2fa36b">①</div><div class="tx">양도 시기<br><span style="color:#1f8a57">2028.1.1. 이후</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">양수인 자격<br><span style="color:#1b5fa8">경력·근무 증빙</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">사후관리 5년<br><span style="color:#c0392b">지분·고용 유지</span></div></div>
</div>
{FT(6, True, '조특법 제30조의8③⑤')}</div>""",
CTA('회사 넘기실 계획,', '<span class="hl">미리</span> 설계하세요!', '2026.12.25'),
]
