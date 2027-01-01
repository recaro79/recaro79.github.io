import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]
CTA = runpy.run_path(os.path.join(_D, 'cta.py'))['CTA']

NUM = 496
SERIES = '69'
SLUG = 'retirement-income-tax-settlement-combine-service-years'
CAT = '종합소득세'
DATE = '2027-01-01'
TITLE = '해외 파견·계열사 이동으로 퇴직금을 중간에 받으셨다면 — 최종 퇴사 때 "퇴직소득 세액정산"을 해야 근속연수를 입사일부터 인정받습니다'
DESC = '퇴직금을 이미 한 번 받은 뒤 최종 퇴사할 때 근속연수를 최초 입사일부터 계산하려면, 이미 받은 퇴직소득의 원천징수영수증을 회사에 내고 소득세법 제148조의 퇴직소득 세액정산을 적용받아야 합니다(국세청 서면-2023-원천-3820). 정산하면 이미 받은 퇴직소득과 합친 금액에 근속연수를 합산(중복 기간 제외)해 세액을 계산한 뒤 이미 낸 세금을 뺍니다(시행령 제203조). 2026.7.1. 이후 정산분부터는 국외에서 받은 퇴직소득도 확정신고 납부계산서로 정산할 수 있습니다. 2027-01-01 현행 법령 기준.'
OGDESC = '소득세법 제48조·제148조, 시행령 제43조·제203조, 국세청 서면-2023-원천-3820, 기획재정부 소득세제과-1100'
TAGS = ['퇴직소득세', '퇴직금', '근속연수', '세액정산', '해외파견', '부산세무사']
ALTS = ['퇴직소득 세액정산 (표지)', '해외 파견 후 퇴사 문의 (상담 질문)', '근속연수는 자동 통산 O·X 퀴즈', '정산 방법 (목록)', '핵심 숫자 (숫자 타일)', '세액 비교 예시 (계산 예시)', '퇴직소득 상담 (상담 안내)']

BODY = """<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
오래 다닌 회사에서 <b>해외 파견, 조직 변경, 계열사 전출</b> 때문에 퇴직금을 중간에 한 번 받고, 몇 년 뒤 최종 퇴사하는 분들이 있습니다. 이때 회사가 근속연수를 <b>복귀 후 몇 년만</b> 적용해 퇴직소득세를 떼면 세금이 크게 늘어납니다. 근속연수를 <b>입사일부터</b> 인정받는 방법이 바로 <b>퇴직소득 세액정산</b>입니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li>최종 퇴사 때 근속연수를 최초 입사일부터 계산하려면 <b>퇴직소득 세액정산</b>(소득세법 제148조)을 적용해야 합니다(서면-2023-원천-3820).</li><li>이미 받은 퇴직소득의 <b>원천징수영수증을 회사에 제출</b>하면, 전부 합친 금액과 <b>합산 근속연수(중복 제외)</b>로 세금을 다시 계산하고 이미 낸 세금을 뺍니다.</li><li>근속연수가 길면 공제가 커져 세금이 줄어드는 경우가 많습니다. 2026.7.1. 이후 정산분부터는 <b>국외에서 받은 퇴직소득</b>도 정산에 넣을 수 있습니다.</li></ol>
<div class="small" style="margin-top:8px">(소득세법 제48조·제148조, 시행령 제203조 / 2027-01-01 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"입사 15년 만에 해외 법인으로 파견되면서 퇴직금을 한 번 받았고, 복귀 후 5년을 더 다니다 희망퇴직했습니다. 그런데 회사가 근속연수를 5년으로만 잡았어요."</div>

<h2>1. 법은 이렇게 정하고 있습니다</h2>
<div class="tbl"><table>
<tr><th>조문</th><th>내용</th></tr>
<tr><td>소득세법 제148조①</td><td>퇴직자가 ① 해당 과세기간에 이미 받은 퇴직소득 또는 ② 대통령령으로 정하는 근로계약에서 이미 받은 퇴직소득의 <b>원천징수영수증을 제출</b>하면, 회사는 이미 지급된 퇴직소득과 지급할 퇴직소득을 <b>합계한 금액으로 정산</b>해 원천징수</td></tr>
<tr><td>시행령 제203조①③</td><td>정산 세액 = 퇴직소득누계액의 세액 − 이미 지급된 퇴직소득의 세액. 근속연수는 양쪽 근속연수를 <b>합산한 월수에서 중복 기간을 뺀 월수</b></td></tr>
<tr><td>시행령 제203조④</td><td>"근로계약" = 같은 사용자와의 하나의 계약(임원 승진, 조직변경·계열사 전출, 비정규직의 정규직 전환 등 제43조① 사유로 체결한 계약 포함)</td></tr>
<tr><td>시행령 제203조⑦</td><td>이미 받은 퇴직소득에 <b>국외에서 발생한 퇴직소득</b>이 있으면, 그 퇴직소득 확정신고·납부계산서 제출로 원천징수영수증 제출을 갈음(2026.7.1. 이후 정산분부터, 부칙 제36129호 제12조)</td></tr>
<tr><td>소득세법 제48조</td><td>근속연수공제: 10년 초과 20년 이하 1,500만 원 + 250만 원×(근속연수 − 10) 등, 근속연수가 길수록 공제가 커짐</td></tr>
</table></div>

<h2>2. 국세청은 이렇게 봅니다</h2>
<div class="tbl"><table>
<tr><th>해석</th><th>내용</th></tr>
<tr><td>서면-2023-원천-3820<br>(2024.12.9.)</td><td>입사·국내근무(퇴직금 수령) → 조직변경(퇴직금 수령) → 해외 본사 파견·해외 전출 → 국내 복귀 후 최종 퇴사. 회사는 희망퇴직금은 전체 기간으로 산정했으나 근속연수는 복귀 후 기간만 적용 → 근속연수를 최초 입사일부터 기산하려면 <b>제148조의 퇴직소득 세액정산 특례를 적용해야 함</b></td></tr>
<tr><td>기획재정부 소득세제과-1100<br>(2023.12.15.)</td><td>퇴직금 중간정산 후 퇴직 시 퇴직일시금과 명예퇴직수당을 함께 받는 경우, 명예퇴직수당의 근속연수를 최초 입사일부터 기산하려면 제148조의 세액정산 특례를 적용해야 함</td></tr>
</table></div>

<h2>3. 세금은 이만큼 달라집니다 (예시)</h2>
<div class="tbl"><table>
<tr><th>구분</th><th>정산하지 않을 때</th><th>세액정산할 때</th></tr>
<tr><td>계산 대상</td><td>이번 퇴직금 2억 원, 근속 5년</td><td>합계 3억 원(이전 1억 원 + 이번 2억 원), 근속 20년</td></tr>
<tr><td>퇴직소득 산출세액</td><td>약 3,246만 원</td><td>약 1,804만 원 − 이미 낸 약 218만 원</td></tr>
<tr><td><b>이번에 내는 세금</b></td><td><b>약 3,246만 원</b></td><td><b>약 1,586만 원</b></td></tr>
</table></div>
<p class="small">※ 이전 퇴직금 1억 원(근속 15년, 세액 약 218만 원)을 받은 뒤 5년을 더 근무한 경우의 단순 예시(중복 기간 없음, 지방소득세 10% 별도)입니다. 약 1,660만 원 차이가 납니다. 실제 세액은 근속 월수·금액에 따라 다릅니다.</p>

<h2>4. 이런 점을 꼭 확인하세요</h2>
<ul>
<li>정산은 <b>퇴직자가 영수증을 제출해야</b> 적용됩니다. 퇴사 전에 예전 <b>퇴직소득 원천징수영수증</b>을 찾아 회사에 내세요.</li>
<li>이미 퇴사해 정산 없이 세금을 냈다면 <b>경정청구</b>로 바로잡을 수 있는지 검토해 보세요.</li>
<li>받은 퇴직금을 <b>IRP(연금계좌)</b>로 옮겼다면 연금계좌 관련 자료도 함께 필요합니다(시행령 제203조②).</li>
<li>퇴직소득세 계산의 기본은 <a href="/column/232-retirement-income-tax-irp-pension.html">칼럼 232</a>를 참고하세요.</li>
</ul>

<h2>5. 챙겨 두실 것</h2>
<ul class="check">
<li>☐ 예전 퇴직소득 원천징수영수증</li>
<li>☐ 입사·전출·복귀 발령 내역(경력증명서)</li>
<li>☐ 해외 퇴직소득 신고서·납부계산서(해당 시)</li>
<li>☐ IRP 입금 내역</li>
</ul>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>원천징수영수증</td><td>이전 퇴직소득·세액</td></tr>
<tr><td>경력증명서</td><td>합산 근속 월수</td></tr>
<tr><td>퇴직금 산정서</td><td>이번 지급액</td></tr>
</table></div>
""" + _CTA

BASIS = '2027.01.01 현행 법령 기준'
def HD(): return '<div class="ver">2027 Ver.</div><div class="brand"><img src="mark.png">세무법인 인성</div>'
def FT(n, basis=True, law=''): return (f'<div class="basis">{law + " · " if law else ""}{BASIS}</div>' if basis else '') + f'<div class="pg">{n} / 7</div>'

CARDS = [
f"""<div class="c bg-night">{HD()}
<div class="bokeh" style="left:90px;top:220px;width:120px;height:120px;background:#d9f2c4;opacity:.3"></div>
<div class="bokeh" style="left:860px;top:260px;width:90px;height:90px;background:#ffe3b0;opacity:.25"></div>
<div class="cv-glow"></div>
<img class="ch" src="ch/wow-magnify.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">퇴직금을 두 번 받는다면</div><div class="t">세액정산으로<br>근속연수 통산</div><div class="series">종합소득세 절세 series {SERIES}편</div></div>
{FT(1, False)}</div>""",
f"""<div class="c dk bg-mint">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#11684a">고객님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:840px"><div class="who">윤○○ 님</div><div class="say">해외 파견 때 한 번,<br>퇴사 때 또 받았어요.<br><span class="mk">근속 5년만 인정?</span></div></div>
<div class="bub r" style="right:60px;top:690px;width:680px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">세액정산하면<br><span class="hl">입사일부터 쳐요</span></div></div>
<img class="ch" src="ch/smile-thumb.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#11684a">퀴즈로 확인 →</div>
{FT(2, False)}</div>""",
f"""<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:56px;font-weight:900;line-height:1.3;letter-spacing:-2px">근속연수는 회사가<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">알아서</span> 입사일부터<br>계산해 준다?</div>
<div class="ox x" style="left:60px;top:640px"></div>
<img class="ch" src="ch/wink-none.svg" style="left:470px;top:620px;width:460px">
<div class="note" style="top:1020px">정답은 <b class="hl" style="font-weight:900">X</b>! 영수증을 내고<br><b style="font-weight:900">세액정산해야 해요</b></div>
{FT(3, True, '서면-2023-원천-3820')}</div>""",
f"""<div class="c bg-navy">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">세액정산 방법</div><div class="h1" style="margin-top:8px">이렇게 계산해요</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#3a6fd8">①</div><div class="tx">예전 퇴직소득<br>원천징수영수증 제출</div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">②</div><div class="tx">금액 합산, 근속연수<br>합산(중복 제외)</div></div>
 <div class="row"><div class="ic" style="background:#e08a1e">③</div><div class="tx">전체 세액에서<br>이미 낸 세금 차감</div></div>
</div>
{FT(4, True, '소득세법 제148조, 시행령 제203조')}</div>""",
f"""<div class="c bg-forest">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="font-size:34px;color:#fff3b0">근속연수공제</div><div class="h1" style="margin-top:8px">길수록 커져요</div></div>
<div class="tiles" style="top:390px">
 <div class="tile t-blue"><div class="who">근속 5년</div><div class="amt">500만</div></div>
 <div class="tile t-green"><div class="who">근속 10년</div><div class="amt" style="font-size:50px">1,500만</div></div>
 <div class="tile t-orange"><div class="who">근속 20년</div><div class="amt" style="font-size:50px">4,000만</div></div>
 <div class="tile t-violet"><div class="who">국외 퇴직소득</div><div class="amt" style="font-size:46px">정산 가능</div></div>
</div>
<div class="abs" style="left:60px;right:60px;top:1060px;font-size:32px;font-weight:800;color:#fff">국외분은 2026.7.1. 이후 정산분부터</div>
{FT(5, True, '소득세법 제48조, 시행령 제203조⑦')}</div>""",
f"""<div class="c dk bg-sky">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#1b5fa8">1억(15년) 후 2억(5년) 예시</div><div class="h1" style="font-size:62px;margin-top:6px">이번에 내는 세금</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>정산 안 함</small><b style="font-size:50px">3,246만</b></div><div class="op">→</div><div class="bx"><small>세액정산</small><b style="font-size:50px">1,586만</b></div></div>
<div class="total" style="top:610px"><small>줄어드는 세금</small><b>약 1,660만 원</b><span>지방소득세 별도 · 단순 예시</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e">퇴사 전에<br><b style="color:#e0463c">영수증부터 찾으세요!</b></div>
{FT(6, True, '소득세법 제48조·제55조')}</div>""",
CTA('퇴직금을 나눠 받으셨다면,', '<span class="hl">세액정산</span>부터 확인해요!', '2027.01.01').replace('2026 Ver.', '2027 Ver.'),
]
