import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]

NUM = 239
SLUG = 'housing-rental-business-registration-penalty'
CAT = '종합소득세'
DATE = '2026-12-04'
TITLE = '월세 받는 집이 있다면 세무서 사업자등록도 하셨나요? — 주택임대사업자 미등록 가산세는 미등록 기간 임대수입의 0.2%, 구청 임대사업자 등록과는 별개, 2월 10일 사업장현황신고'
DESC = '과세 대상 주택임대소득이 있는 사업자가 사업 개시일부터 20일 이내에 세무서에 사업자등록을 신청하지 않으면 사업 개시일부터 등록 신청 전날까지의 주택임대수입금액의 0.2%를 가산세로 냅니다. 종합소득 산출세액이 없어도 부과되며, 지방자치단체(구청)의 민간임대주택 등록과 세무서 사업자등록은 별개입니다. 소득세법 제12조·제78조·제81조의12·제168조, 부가가치세법 제8조 기준. 2026-12-04 현행 법령 기준.'
OGDESC = '소득세법 제81조의12·제168조, 부가가치세법 제8조제1항'
TAGS = ['주택임대사업자', '사업자등록', '미등록가산세', '월세소득', '사업장현황신고', '부산세무사']
ALTS = ['주택임대 사업자등록 (표지)', '주택임대 사업자등록 (상담 질문)', '주택임대 사업자등록 (두 가지 등록)', '주택임대 사업자등록 (O·X 퀴즈)', '주택임대 사업자등록 (가산세 계산)', '주택임대 사업자등록 (확인할 점)', '주택임대 사업자등록 (상담 안내)']

BODY = '''<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
집을 한두 채 세놓고 계신 분들께 "세무서 사업자등록은 하셨어요?" 하고 여쭤보면 <b>"구청에 임대사업자 등록했으니 된 것 아닌가요?"</b>, <b>"월세 조금 받는데 그것까지 해야 하나요?"</b> 하는 답을 많이 듣습니다. 과세 대상 주택임대소득이 있으면 <b>세무서 사업자등록</b>을 해야 하고, 늦으면 <b>미등록 가산세</b>가 붙습니다. 오늘은 이 부분을 쉽게 정리해 드리겠습니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li>과세 대상 주택임대소득이 있으면 <b>사업 개시일부터 20일 이내</b>에 세무서에 사업자등록을 신청해야 합니다.</li><li>늦게 등록하면 <b>사업 개시일부터 등록 신청 전날까지 임대수입의 0.2%</b>가 가산세입니다. 낼 소득세가 없어도 부과됩니다.</li><li><b>구청(지자체) 민간임대주택 등록</b>과 <b>세무서 사업자등록</b>은 별개입니다. 주택임대는 부가세 면세사업이라 매년 <b>2월 10일까지 사업장현황신고</b>도 합니다.</li></ol>
<div class="small" style="margin-top:8px">(소득세법 제12조·제78조·제81조의12·제168조, 부가가치세법 제8조 / 2026-12-04 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"작년 3월부터 아파트 한 채를 월세 100만 원에 놓고 있는데, 사업자등록을 안 했습니다."</div>

<h2>사례로 먼저 보겠습니다</h2>
<p>조○○ 님(가칭)은 사시는 집 외에 아파트를 한 채 더 가지고 계시고, <b>2025년 3월 1일</b>부터 월세 <b>100만 원</b>에 세를 놓고 계십니다. 세무서 사업자등록은 아직 하지 않으셨고, 이번 12월에 등록을 신청하려고 하십니다.</p>
<p class="small">※ 이해를 돕기 위해 구성한 가상 사례입니다.</p>

<h2>1. 누가, 언제까지 등록해야 하나요</h2>
<div class="tbl"><table>
<tr><th>구분</th><th>내용</th><th>근거</th></tr>
<tr><td>등록 의무</td><td>새로 사업을 시작하는 사업자는 사업장 관할 세무서에 등록</td><td>소득세법 제168조제1항</td></tr>
<tr><td>등록 기한</td><td><b>사업 개시일부터 20일 이내</b>(부가가치세법 제8조 준용)</td><td>같은 조 제3항, 부가가치세법 제8조제1항</td></tr>
<tr><td>미등록 가산세</td><td>사업 개시일 ~ 등록 신청 전날 <b>주택임대수입금액 × 0.2%</b>, 산출세액이 없어도 적용</td><td>소득세법 제81조의12</td></tr>
<tr><td>비과세 주택임대</td><td><b>1주택</b> 소유자의 주택임대소득은 비과세(기준시가 12억 원 초과·국외 주택 제외)</td><td>소득세법 제12조제2호나목</td></tr>
</table></div>
<p>주택 수 계산과 전세보증금 간주임대료, 2천만 원 이하 분리과세 선택은 <a href="/column/23-housing-rental-income-tax.html">칼럼 23</a>에서 자세히 다뤘습니다.</p>

<h2>2. 구청 등록과 세무서 등록은 다릅니다</h2>
<div class="tbl"><table>
<tr><th>구분</th><th>구청(지자체) 임대사업자 등록</th><th>세무서 사업자등록</th></tr>
<tr><td>근거</td><td>민간임대주택에 관한 특별법</td><td>소득세법·부가가치세법</td></tr>
<tr><td>의무 여부</td><td>선택(등록하면 임대료 증액 제한 등 의무)</td><td>과세 대상 임대소득이 있으면 <b>의무</b></td></tr>
<tr><td>안 하면</td><td>세제 혜택(분리과세 필요경비율 등) 차이</td><td><b>미등록 가산세 0.2%</b></td></tr>
</table></div>

<h2>3. 조○○ 님 사례 — 가산세 계산</h2>
<div class="tbl"><table>
<tr><th>과세기간</th><th>미등록 기간 임대수입(원)</th><th>가산세(0.2%)</th></tr>
<tr><td>2025년(3월~12월, 10개월)</td><td>10,000,000</td><td>20,000</td></tr>
<tr><td>2026년(1월~11월, 11개월)</td><td>11,000,000</td><td>22,000</td></tr>
<tr><td>합계</td><td>21,000,000</td><td><b>42,000</b></td></tr>
</table></div>
<p>가산세 자체는 크지 않지만, 각 과세기간의 종합소득 결정세액에 더해지고 <b>소득세가 없는 해에도</b> 부과됩니다. 등록이 늦을수록 커지니 지금이라도 바로 신청하시는 것이 좋습니다. 2025년 임대소득을 신고하지 않으셨다면 기한 후 신고도 함께 검토하셔야 합니다.</p>
<p class="small">※ python으로 계산·검산했습니다. 12월 중 등록 신청하는 것으로 보아 12월분은 제외했습니다. 실제 사업 개시일과 수입금액은 계약서·입금 내역으로 확인합니다.</p>

<h2>4. 이렇게 점검하세요</h2>
<ul class="check">
<li>☐ 우리 집 <b>주택 수</b>(부부 합산)와 임대 중인 주택의 기준시가를 확인했다.</li>
<li>☐ 과세 대상이라면 <b>세무서(홈택스) 사업자등록</b>을 신청했다.</li>
<li>☐ 매년 <b>2월 10일까지 사업장현황신고</b>(면세사업자)를 한다(소득세법 제78조).</li>
<li>☐ 5월 종합소득세 신고 때 분리과세·종합과세 중 유리한 방법을 비교했다.</li>
</ul>
<p>세를 놓기 시작하셨다면 등록부터 신고까지 한 번에 정리해 두시면 마음이 편합니다. 편하게 상담해 주세요.</p>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>임대차계약서</td><td>사업 개시일·월세·보증금</td></tr>
<tr><td>월세 입금 통장 내역</td><td>수입금액</td></tr>
<tr><td>세대 주택 등기사항증명서</td><td>주택 수</td></tr>
<tr><td>구청 임대사업자 등록증(있는 경우)</td><td>분리과세 필요경비율 등</td></tr>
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
<img class="ch" src="ch/wow-doc.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">월세 받는 집이 있다면</div><div class="t">세무서<br>사업자등록 하셨나요?</div><div class="series">종합소득세 절세 series 16편</div></div>
{FT(1, False)}</div>''',
# 2 대화
f'''<div class="c dk bg-sky">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#1b5fa8">집주인의 질문</div>
<div class="bub" style="left:60px;top:240px;width:820px"><div class="who">조○○ 님</div><div class="say">구청에 등록했으면<br><span class="mk">세무서</span>는<br>안 해도 되죠?</div></div>
<div class="bub r" style="right:60px;top:690px;width:660px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">둘은 <span class="hl">별개</span>예요!<br>세무서도 등록하세요</div></div>
<img class="ch" src="ch/smile-magnify.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#1b5fa8">차이 보기 →</div>
{FT(2, False)}</div>''',
# 3 목록
f'''<div class="c bg-forest">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">헷갈리는 두 가지 등록</div><div class="h1" style="margin-top:8px">구청 vs 세무서</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#3d8bff">①</div><div class="tx">구청 임대사업자<br><span style="color:#1b5fa8">선택 · 민간임대주택법</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">②</div><div class="tx">세무서 사업자등록<br><span style="color:#c0392b">과세 대상이면 의무</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">③</div><div class="tx">등록 기한<br><span style="color:#1f8a57">사업 개시 후 20일</span></div></div>
</div>
{FT(3, True, '소득세법 제168조, 부가가치세법 제8조')}</div>''',
# 4 OX
f'''<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:62px;font-weight:900;line-height:1.3;letter-spacing:-2px">낼 소득세가 없으면<br>미등록 가산세도<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">없다?</span></div>
<div class="ox x" style="left:60px;top:600px"></div>
<img class="ch" src="ch/wow-none.svg" style="left:470px;top:580px;width:480px">
<div class="note" style="top:1000px">정답은 <b class="hl" style="font-weight:900">X</b>! 산출세액이 없어도<br><b style="font-weight:900">임대수입의 0.2%</b>가 붙어요.</div>
{FT(4, True, '소득세법 제81조의12②')}</div>''',
# 5 계산
f'''<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">월세 100만 원 · 21개월 미등록 (가상 사례)</div><div class="h1" style="font-size:62px;margin-top:6px">가산세 계산</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>미등록 기간 수입</small><b style="color:#16213e">2,100만</b></div><div class="op">×</div><div class="bx"><small>가산세율</small><b style="color:#ff5c8a">0.2%</b></div></div>
<div class="total" style="top:610px"><small>미등록 가산세 (2개 연도 합계)</small><b>4만 2천 원</b><span>늦을수록 커져요 → 바로 등록!</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e"><b style="color:#e0463c">참고</b><br>· 1주택(12억 이하)은 비과세<br>· 소득세 신고는 별도</div>
{FT(5, True, '소득세법 제81조의12')}</div>''',
# 6 확인
f'''<div class="c bg-orange">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#fff3c4;font-size:34px">집주인 연간 일정</div><div class="h1" style="margin-top:8px">체크 포인트</div></div>
<div class="rows" style="top:390px">
 <div class="row"><div class="ic" style="background:#2fa36b">①</div><div class="tx">세 놓은 뒤 20일 안<br><span style="color:#1f8a57">사업자등록</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">매년 2월 10일<br><span style="color:#1b5fa8">사업장현황신고</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">매년 5월<br><span style="color:#c0392b">종합소득세 신고</span></div></div>
</div>
{FT(6, True, '소득세법 제70조·제78조·제168조')}</div>''',
# 7 상담 안내
_S217['CARDS'][6].replace('공익 출연 전에', '세를 놓으셨다면').replace('<span class="hl">기한</span> 확인!', '<span class="hl">등록</span> 확인!').replace('2026.11.27 현행', '2026.12.04 현행'),
]
