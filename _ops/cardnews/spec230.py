import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]

NUM = 230
SLUG = 'minimum-tax-sme-carryforward'
CAT = '법인세·종합소득세'
DATE = '2026-12-04'
TITLE = '세액공제를 많이 받아도 최소한 내는 세금이 있습니다 — 최저한세(중소기업 과세표준의 7%), 공제받지 못한 세액공제는 10년 이월, 중소기업 연구개발비 공제는 최저한세 밖'
DESC = '투자·고용 세액공제나 중소기업 특별세액감면을 받더라도 감면 후 법인세가 과세표준의 7%(중소기업, 일반기업 10~17%)보다 적으면 그 미달분은 공제·감면하지 않습니다. 개인사업자는 사업소득 산출세액의 35%(3천만 원 초과분 45%)입니다. 최저한세 때문에 공제받지 못한 세액공제는 10년간 이월공제되고, 중소기업의 연구·인력개발비 세액공제는 최저한세 대상이 아닙니다. 조세특례제한법 제132조·제144조, 법인세법 제55조 기준. 2026-12-04 현행 법령 기준.'
OGDESC = '조세특례제한법 제132조·제144조, 법인세법 제55조'
TAGS = ['최저한세', '세액공제이월', '통합투자세액공제', '통합고용세액공제', '법인세', '부산세무사']
ALTS = ['최저한세 (표지)', '최저한세 (상담 질문)', '최저한세 (세율 숫자)', '최저한세 (O·X 퀴즈)', '최저한세 (세금 계산)', '최저한세 (확인할 점)', '최저한세 (상담 안내)']

BODY = '''<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
연말 결산을 앞두고 대표님들께 자주 듣는 말씀이 있습니다. "올해 기계도 사고 직원도 많이 뽑았으니 세액공제로 법인세가 거의 안 나오겠지요?" 투자·고용 세액공제는 분명 큰 혜택입니다. 그런데 세법에는 <b>"아무리 공제를 많이 받아도 이만큼은 내야 한다"</b>는 바닥선이 있습니다. 바로 <b>최저한세</b>입니다. 오늘은 최저한세가 무엇이고, 못 받은 공제는 어떻게 되는지 쉽게 정리해 드리겠습니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li>감면·세액공제를 받은 뒤 법인세가 <b>과세표준의 7%</b>(중소기업)보다 적으면, 그 모자란 만큼은 공제·감면을 해 주지 않습니다. 일반기업은 10%·12%·17%, 개인사업자는 사업소득 산출세액의 <b>35%(3천만 원 초과분 45%)</b>입니다.</li><li>최저한세 때문에 못 받은 <b>세액공제</b>(통합투자·통합고용 등)는 다음 해부터 <b>10년간 이월</b>해 공제받을 수 있습니다. 세액감면은 이월되지 않습니다.</li><li><b>중소기업의 연구·인력개발비 세액공제</b>는 최저한세 대상이 아니어서 7% 아래로도 공제됩니다.</li></ol>
<div class="small" style="margin-top:8px">(조세특례제한법 제132조·제144조, 법인세법 제55조 / 2026-12-04 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"세액공제가 6천만 원이나 되는데 왜 법인세를 3,500만 원이나 내야 하나요?"</div>

<h2>사례로 먼저 보겠습니다</h2>
<p>부산에서 제조업을 하는 ㈜○○(가칭, 중소기업, 12월 결산)은 2026년 사업연도 과세표준이 <b>5억 원</b>으로 예상됩니다. 올해 설비 투자와 신규 채용으로 <b>통합투자세액공제 3천만 원</b>, <b>통합고용세액공제 3천만 원</b>, 합계 6천만 원의 세액공제를 받을 수 있습니다.</p>
<p class="small">※ 이해를 돕기 위해 구성한 가상 사례입니다.</p>

<h2>1. 최저한세율 한눈에 보기</h2>
<div class="tbl"><table>
<tr><th>구분</th><th>최저한세 계산</th><th>근거</th></tr>
<tr><td>중소기업(법인)</td><td>과세표준 × <b>7%</b></td><td>조특법 제132조제1항</td></tr>
<tr><td>중소기업을 졸업한 법인</td><td>졸업 후 3년 이내 끝나는 사업연도 <b>8%</b>, 그다음 2년 <b>9%</b></td><td>같은 항</td></tr>
<tr><td>일반 법인</td><td>과세표준 100억 원 이하 부분 <b>10%</b>, 100억 원 초과 1천억 원 이하 부분 <b>12%</b>, 1천억 원 초과 부분 <b>17%</b></td><td>같은 항</td></tr>
<tr><td>개인사업자(사업소득)</td><td>사업소득 산출세액 × <b>35%</b>(산출세액 3천만 원 초과 부분은 <b>45%</b>)</td><td>같은 조 제2항</td></tr>
</table></div>
<p>여기서 과세표준은 조특법상 소득공제·손금산입 등을 하지 않은 경우의 과세표준입니다. 최저한세 대상 감면과 그 밖의 감면이 함께 있으면 <b>최저한세 대상 감면을 먼저</b> 적용합니다(같은 조 제3항).</p>

<h2>2. 최저한세 대상인 것과 아닌 것</h2>
<div class="tbl"><table>
<tr><th>최저한세 <b>대상</b>(7% 아래로 못 내려감)</th><th>최저한세 <b>대상 아님</b></th></tr>
<tr><td>통합투자세액공제(제24조), 통합고용세액공제(제29조의8), 중소기업 특별세액감면(제7조), 창업중소기업 세액감면(제6조, 100% 감면 연도 제외) 등</td><td><b>중소기업</b>의 연구·인력개발비 세액공제(제10조는 중소기업이 아닌 자만 최저한세 대상), 그 밖에 조특법 제132조에 열거되지 않은 공제·감면</td></tr>
</table></div>
<p class="small">※ 창업중소기업 세액감면은 100% 감면받는 과세연도에는 최저한세를 적용하지 않고, 50% 감면 연도에는 적용합니다(제132조제1항제4호 가목).</p>

<h2>3. ㈜○○ 사례 — 3,500만 원은 내야 합니다</h2>
<div class="tbl"><table>
<tr><th>구분</th><th>금액(원)</th></tr>
<tr><td>과세표준</td><td>500,000,000</td></tr>
<tr><td>산출세액(2천만 원 + 3억 원 × 20%)</td><td>80,000,000</td></tr>
<tr><td>최저한세(5억 원 × 7%)</td><td>35,000,000</td></tr>
<tr><td>세액공제 신청액(투자 3천만 + 고용 3천만)</td><td>60,000,000</td></tr>
<tr><td>실제 공제 가능액(8천만 − 3,500만)</td><td>△45,000,000</td></tr>
<tr><td>납부할 법인세</td><td><b>35,000,000</b></td></tr>
<tr><td>다음 해로 이월되는 세액공제</td><td><b>15,000,000</b></td></tr>
</table></div>
<p>6천만 원을 다 공제받으면 2천만 원만 내면 될 것 같지만, 최저한세 3,500만 원 아래로는 내려가지 않습니다. 못 받은 <b>1,500만 원</b>은 버려지는 것이 아니라 <b>다음 사업연도부터 10년 안에</b> 끝나는 사업연도의 법인세에서 공제받습니다(조특법 제144조제1항). 이월된 공제는 그해 새로 생긴 공제보다 먼저, 오래된 것부터 공제합니다(같은 조 제2항).</p>
<p>만약 ㈜○○에 <b>중소기업 연구·인력개발비 세액공제 1천만 원</b>이 더 있다면, 이 공제는 최저한세 대상이 아니므로 3,500만 원에서 더 빼 <b>2,500만 원</b>을 내게 됩니다.</p>
<p class="small">※ python으로 계산·검산했습니다. 2026년 1월 1일 이후 시작하는 사업연도 법인세율(2억 원 이하 10%, 2억 원 초과 200억 원 이하 20%)을 적용했고, 지방소득세·농어촌특별세는 반영하지 않았습니다. 실제 공제액은 각 공제의 요건·한도에 따라 달라집니다.</p>

<h2>4. 이렇게 점검하세요</h2>
<ul class="check">
<li>☐ 올해 받을 세액공제·감면이 <b>최저한세 대상</b>인지 하나씩 구분했다.</li>
<li>☐ 예상 과세표준으로 <b>최저한세(7%)</b>를 미리 계산해 공제가 얼마나 남는지 확인했다.</li>
<li>☐ 지난해까지 <b>이월된 세액공제</b>가 있는지, 10년 기한이 언제인지 확인했다.</li>
<li>☐ 중소기업 특별세액감면과 통합투자세액공제처럼 <b>중복 적용이 안 되는</b> 조합은 어느 쪽이 유리한지 비교했다.</li>
<li>☐ 연구전담부서가 있다면 최저한세 밖인 <b>연구·인력개발비 세액공제</b>를 빠뜨리지 않았다.</li>
</ul>
<p>최저한세는 "공제를 받을까 말까"가 아니라 <b>"올해 받을까, 내년 이후로 넘길까"</b>의 문제인 경우가 많습니다. 결산 전에 미리 계산해 보시면 자금 계획을 세우기 쉽습니다. 편하게 상담해 주세요. 관련 공제는 <a href="/column/194-integrated-investment-tax-credit-2026.html">칼럼 194(통합투자세액공제)</a>, <a href="/column/112-integrated-employment-credit-2026.html">칼럼 112(통합고용세액공제)</a>, <a href="/column/132-rnd-tax-credit-sme.html">칼럼 132(연구·인력개발비)</a>에서 자세히 다뤘습니다.</p>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>올해 가결산 손익계산서</td><td>예상 과세표준</td></tr>
<tr><td>설비 투자 내역(계약서·세금계산서)</td><td>통합투자세액공제</td></tr>
<tr><td>월별 상시근로자 명부</td><td>통합고용세액공제</td></tr>
<tr><td>직전 법인세 신고서(공제감면세액 및 추가납부세액합계표)</td><td>이월 세액공제 잔액</td></tr>
<tr><td>연구소·전담부서 인정서, 연구원 인건비 자료</td><td>연구·인력개발비 세액공제</td></tr>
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
<img class="ch" src="ch/wow-calc.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">세액공제를 많이 받아도</div><div class="t">최소한 내는 세금<br>최저한세 7%</div><div class="series">법인세 절세 series 9편</div></div>
{FT(1, False)}</div>''',
# 2 대화
f'''<div class="c dk bg-sky">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#1b5fa8">대표님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:820px"><div class="who">㈜○○ 대표님</div><div class="say">공제가 6천만 원인데<br>왜 <span class="mk">3,500만 원</span>을<br>내야 하죠?</div></div>
<div class="bub r" style="right:60px;top:690px;width:660px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">최저한세 때문이에요.<br>남은 공제는 <span class="hl">10년 이월</span>!</div></div>
<img class="ch" src="ch/smile-doc.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#1b5fa8">세율은? →</div>
{FT(2, False)}</div>''',
# 3 숫자 타일
f'''<div class="c bg-forest">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">이 아래로는 안 내려가요</div><div class="h1" style="margin-top:8px">최저한세율</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#2fa36b">7%</div><div class="tx">중소기업 법인<br><span style="color:#1f8a57">과세표준 × 7%</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">10%</div><div class="tx">일반 법인<br><span style="color:#1b5fa8">10%·12%·17%</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">35%</div><div class="tx">개인사업자<br><span style="color:#c0392b">산출세액의 35·45%</span></div></div>
</div>
{FT(3, True, '조특법 제132조')}</div>''',
# 4 OX
f'''<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:62px;font-weight:900;line-height:1.3;letter-spacing:-2px">최저한세 때문에<br>못 받은 세액공제는<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">그냥 사라진다?</span></div>
<div class="ox x" style="left:60px;top:600px"></div>
<img class="ch" src="ch/wink-thumb.svg" style="left:470px;top:580px;width:480px">
<div class="note" style="top:1000px">정답은 <b class="hl" style="font-weight:900">X</b>! 세액공제는<br><b style="font-weight:900">다음 해부터 10년간 이월공제</b>돼요.</div>
{FT(4, True, '조특법 제144조①')}</div>''',
# 5 계산
f'''<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">중소기업 과세표준 5억 원 (가상 사례)</div><div class="h1" style="font-size:62px;margin-top:6px">법인세 계산</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>산출세액</small><b style="color:#16213e">8,000만</b></div><div class="op">−</div><div class="bx"><small>공제 가능</small><b style="color:#2fa36b">4,500만</b></div></div>
<div class="total" style="top:610px"><small>납부할 법인세 (= 5억 × 7%)</small><b>3,500만 원</b><span>못 받은 1,500만 원은 10년 이월</span></div>
<img class="ch" src="ch/smile-piggy.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e"><b style="color:#e0463c">가정</b><br>· 투자 3천만 + 고용 3천만 공제<br>· 지방소득세 별도</div>
{FT(5, True, '조특법 제132조·제144조, 법인세법 제55조')}</div>''',
# 6 확인
f'''<div class="c bg-orange">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#fff3c4;font-size:34px">결산 전에 확인!</div><div class="h1" style="margin-top:8px">체크 포인트</div></div>
<div class="rows" style="top:390px">
 <div class="row"><div class="ic" style="background:#2fa36b">①</div><div class="tx">공제·감면<br><span style="color:#1f8a57">최저한세 대상 구분</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">이월 공제<br><span style="color:#1b5fa8">잔액·기한 확인</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">중소기업 R&amp;D<br><span style="color:#c0392b">최저한세 밖</span></div></div>
</div>
{FT(6, True, '조특법 제132조·제144조')}</div>''',
# 7 상담 안내
_S217['CARDS'][6].replace('공익 출연 전에', '법인 결산 전에').replace('<span class="hl">기한</span> 확인!', '<span class="hl">공제</span> 확인!').replace('2026.11.27 현행', '2026.12.04 현행'),
]
