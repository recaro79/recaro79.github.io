import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]

NUM = 285
SLUG = 'long-term-rental-housing-special-deduction-70'
CAT = '양도소득세'
DATE = '2026-12-11'
TITLE = '임대주택을 10년 넘게 세 놓고 파신다면 — 장기일반민간임대주택 장기보유특별공제 70% 특례, 지금은 민간건설임대주택만 2027년 12월 31일까지 등록분, 임대료 5% 증액 제한·국민주택규모·기준시가 요건'
DESC = '공공지원·장기일반 민간임대주택으로 등록해 10년 이상 임대하고 임대료 증액 5% 제한 등 요건을 지키면, 양도할 때 임대기간 중 양도차익에 장기보유특별공제 70%를 적용합니다(일반 공제는 10년 보유 20%). 2023년 이후 등록분은 직접 건설하거나 미분양으로 임대하는 민간건설임대주택만 대상이고 등록 기한은 2027년 12월 31일입니다. 2022년 이전 등록분은 종전 규정(8년 50%·10년 70%)이 적용됩니다. 조세특례제한법 제97조의3, 시행령 제97조의3, 소득세법 제95조, 민간임대주택법 제2조 기준. 2026-12-11 현행 법령 기준.'
OGDESC = '조세특례제한법 제97조의3, 시행령 제97조의3, 소득세법 제95조'
TAGS = ['장기보유특별공제', '장기일반민간임대주택', '임대사업자', '건설임대', '양도세70%', '부산세무사']
ALTS = ['장기일반민간임대주택 장특공 70% (표지)', '장기일반민간임대주택 장특공 70% (상담 질문)', '장기일반민간임대주택 장특공 70% (요건)', '장기일반민간임대주택 장특공 70% (O·X 퀴즈)', '장기일반민간임대주택 장특공 70% (세액 비교)', '장기일반민간임대주택 장특공 70% (등록 시기별)', '장기일반민간임대주택 장특공 70% (상담 안내)']

BODY = '''<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
"임대사업자로 등록하면 나중에 팔 때 양도세가 크게 줄어든다던데요?" 예전에 많이 듣던 이야기입니다. 실제로 <b>장기일반민간임대주택 장기보유특별공제 70% 특례</b>가 있지만, 법이 여러 번 바뀌어 <b>언제 어떤 주택을 등록했는지</b>에 따라 결과가 전혀 다릅니다. 오늘은 현재 기준으로 정리해 드리겠습니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li>공공지원·장기일반 민간임대주택으로 등록해 <b>10년 이상 임대</b>하고 요건을 지키면, <b>임대기간 중 양도차익</b>에 장기보유특별공제 <b>70%</b>를 적용합니다(일반은 10년 보유 시 20%).</li><li><b>2023년 이후 등록분</b>은 <b>민간건설임대주택</b>(직접 건설하거나 미분양으로 임대)만 대상이고, 등록 기한은 <b>2027년 12월 31일</b>입니다. 사서 임대하는 매입임대는 대상이 아닙니다.</li><li>임대료 증액 <b>5% 이하</b>, <b>국민주택규모 이하</b>, 임대개시일 기준시가 <b>6억 원(수도권 밖 3억 원) 이하</b> 요건을 모두 갖춰야 합니다.</li></ol>
<div class="small" style="margin-top:8px">(조세특례제한법 제97조의3, 시행령 제97조의3, 소득세법 제95조 / 2026-12-11 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"제가 지은 다세대주택을 임대로 등록해 10년 넘게 세를 놓았는데, 팔 때 혜택이 있나요?"</div>

<h2>1. 어떤 혜택인가요?</h2>
<p>양도소득세는 양도차익에서 <b>장기보유특별공제</b>를 뺀 금액에 세금을 매깁니다. 일반 주택·토지는 보유기간에 따라 3년 6%부터 연 2%씩, 15년 이상 최대 <b>30%</b>입니다(소득세법 제95조② 표1). 그런데 요건을 갖춘 장기일반민간임대주택 등은 <b>임대기간 중 발생한 양도차익</b>에 대해 <b>70%</b>를 공제합니다(조특법 제97조의3①).</p>
<p class="small">※ 70%는 임대기간 중 양도차익에만 적용되고, 그 양도차익은 기준시가 비율로 나누어 계산합니다(시행령 제97조의3⑤). 또 제97조의4(장기임대주택 장특공 추가공제)와 겹쳐 받을 수 없습니다(법 제97조의3②).</p>

<h2>2. 등록 시기에 따라 달라집니다</h2>
<div class="tbl"><table>
<tr><th>등록 시기</th><th>대상 주택</th><th>공제율</th></tr>
<tr><td>2023년 1월 1일 이후 ~ <b>2027년 12월 31일</b></td><td><b>민간건설임대주택</b>만(공공지원·장기일반)</td><td>10년 이상 임대 시 <b>70%</b></td></tr>
<tr><td>2022년 12월 31일 이전(종전 규정)</td><td>매입임대는 2020.12.31.까지, 건설임대는 2022.12.31.까지 등록분</td><td>8년 이상 <b>50%</b>, 10년 이상 <b>70%</b></td></tr>
</table></div>
<p class="small">※ 2023년 개정 전에 등록한 주택은 종전 규정에 따릅니다(법률 제19199호 부칙 제38조). 종전 규정에서도 2020년 7월 11일 이후 등록 신청한 아파트 매입임대, 2020년 7월 11일 이후 단기임대에서 장기임대로 변경 신고한 주택은 제외됩니다.</p>
<p><b>민간건설임대주택</b>이란 ① 임대사업자가 임대 목적으로 <b>건설</b>해 임대하는 주택, ② 주택건설사업자가 사업계획승인을 받아 지은 주택 중 사용검사 때까지 <b>분양되지 않아</b> 임대하는 주택을 말합니다(민간임대주택법 제2조제2호). 이미 지어진 집을 사서 임대하는 <b>매입임대</b>는 2023년 이후 등록분부터 이 특례 대상이 아닙니다.</p>

<h2>3. 지켜야 할 요건(시행령 제97조의3)</h2>
<ul class="check">
<li>☐ 거주자가 <b>민간임대주택법에 따른 임대사업자 등록 + 세무서 사업자등록</b>을 하고 장기일반민간임대주택 등으로 등록</li>
<li>☐ <b>10년 이상 계속 등록</b>되어 있고 그 기간 동안 통산 <b>10년 이상 임대</b></li>
<li>☐ 임대보증금·임대료 증가율 <b>5% 이하</b>, 증액 후 <b>1년 안에는 다시 증액 청구 불가</b></li>
<li>☐ <b>국민주택규모 이하</b>(다가구주택은 가구당 전용면적 기준)</li>
<li>☐ 주택과 부수토지의 기준시가 합계가 <b>임대개시일 당시 6억 원(수도권 밖 3억 원) 이하</b></li>
<li>☐ 양도세 예정·확정신고 때 <b>과세특례적용신청서</b> 제출</li>
</ul>
<p class="small">※ 재개발·재건축·소규모주택정비·리모델링으로 임대할 수 없는 기간은 일정 범위에서 계속 임대한 것으로 보지만, 임대기간 계산에는 실제 임대기간만 들어갑니다(시행령 제97조의3②). 기준시가 요건은 2018년 9월 13일 이전에 취득(계약금 지급 포함)한 주택에는 종전 규정이 적용됩니다(대통령령 제29241호 부칙 제2조).</p>

<h2>4. 얼마나 차이가 날까요?(가상 사례)</h2>
<p>부산에서 직접 지은 국민주택규모 다세대주택 1호(임대개시일 기준시가 2억 5천만 원)를 건설임대로 등록해 10년 임대한 뒤 양도, 양도차익 <b>2억 원</b>이라고 가정합니다(단순화를 위해 양도차익 전부가 임대기간 중 발생, 기본세율 적용, 다른 양도 없음).</p>
<div class="tbl"><table>
<tr><th>구분</th><th>일반 장특공(10년 20%)</th><th>특례 70%</th></tr>
<tr><td>양도차익</td><td>2억 원</td><td>2억 원</td></tr>
<tr><td>장기보유특별공제</td><td>4,000만 원</td><td>1억 4,000만 원</td></tr>
<tr><td>양도소득금액</td><td>1억 6,000만 원</td><td>6,000만 원</td></tr>
<tr><td>과세표준(기본공제 250만 원 차감)</td><td>1억 5,750만 원</td><td>5,750만 원</td></tr>
<tr><td>양도소득세</td><td>3,991만 원</td><td><b>804만 원</b></td></tr>
<tr><td>지방소득세 포함</td><td>4,390만 1천 원</td><td><b>884만 4천 원</b></td></tr>
</table></div>
<p>이 사례에서는 세금이 약 <b>3,500만 원</b> 줄어듭니다. 실제로는 임대기간 외 보유기간의 양도차익은 일반 공제율로 계산하고, 다주택 여부에 따라 세율이 달라질 수 있으니 개별 검토가 꼭 필요합니다.</p>
<p class="small">※ python으로 계산·검산했습니다.</p>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>임대사업자 등록증(구청)·사업자등록증</td><td>등록 시기·유형(건설/매입, 장기일반/공공지원)</td></tr>
<tr><td>임대차계약서 전체(최초~현재)</td><td>임대료 5% 증액 제한, 임대기간</td></tr>
<tr><td>건축물대장·사용승인서</td><td>건설임대 여부, 전용면적</td></tr>
<tr><td>임대개시일 당시 기준시가</td><td>6억 원(수도권 밖 3억 원) 이하 여부</td></tr>
</table></div>
<p>임대주택은 등록 시기와 임대료 관리에 따라 70% 공제가 통째로 사라질 수도 있습니다. 파시기 전에 꼭 함께 확인해 보세요. 장기보유특별공제 기본은 <a href="/column/36-long-term-holding-deduction-80.html">칼럼 36</a>, 임대주택 사업자 등록 관련 가산세는 <a href="/column/239-housing-rental-business-registration-penalty.html">칼럼 239</a>를 참고해 주세요.</p>
''' + _CTA

BASIS = '2026.12.11 현행 법령 기준'
def HD(): return '<div class="ver">2026 Ver.</div><div class="brand"><img src="mark.png">세무법인 인성</div>'
def FT(n, basis=True, law=''): return (f'<div class="basis">{law + " · " if law else ""}{BASIS}</div>' if basis else '') + f'<div class="pg">{n} / 7</div>'

_S217 = runpy.run_path(os.path.join(_D, 'spec217.py'))

CARDS = [
f'''<div class="c bg-forest">{HD()}
<div class="bokeh" style="left:90px;top:220px;width:120px;height:120px;background:#ffe3b0;opacity:.3"></div>
<div class="cv-glow"></div>
<img class="ch" src="ch/wink-thumb.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">임대주택 10년 넘게 세 놓으셨다면</div><div class="t">장기보유공제<br>70% 특례</div><div class="series">양도세 절세 series 28편</div></div>
{FT(1, False)}</div>''',
f'''<div class="c dk bg-cream">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#a0522d">사장님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:820px"><div class="who">정○○ 사장님</div><div class="say">직접 지은 집을<br><span class="mk">10년 임대</span>했는데<br>혜택이 있나요?</div></div>
<div class="bub r" style="right:60px;top:690px;width:660px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">요건 맞으면<br><span class="hl">장특공 70%</span></div></div>
<img class="ch" src="ch/smile-doc.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#a0522d">요건 보기 →</div>
{FT(2, False)}</div>''',
f'''<div class="c bg-navy">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">모두 갖춰야 해요</div><div class="h1" style="margin-top:8px">70% 요건</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#2fa36b">①</div><div class="tx">10년 이상 등록·임대<br><span style="color:#1f8a57">2023년~ 건설임대만</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">임대료 증액 5% 이하<br><span style="color:#1b5fa8">증액 후 1년 내 재증액 X</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">국민주택규모 이하<br><span style="color:#c0392b">기준시가 6억(지방 3억)</span></div></div>
</div>
{FT(3, True, '조특법 제97조의3①, 시행령 제97조의3②③')}</div>''',
f'''<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:62px;font-weight:900;line-height:1.3;letter-spacing:-2px">2024년에 산 빌라를<br>매입임대로 등록해도<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">70% 특례?</span></div>
<div class="ox x" style="left:60px;top:600px"></div>
<img class="ch" src="ch/wow-none.svg" style="left:470px;top:580px;width:480px">
<div class="note" style="top:1000px">정답은 <b class="hl" style="font-weight:900">X</b>! 2023년 이후 등록분은<br><b style="font-weight:900">민간건설임대주택</b>만 대상이에요.</div>
{FT(4, True, '조특법 제97조의3①')}</div>''',
f'''<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">양도차익 2억 원 · 10년 임대 (가상 사례)</div><div class="h1" style="font-size:62px;margin-top:6px">양도세 비교</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>일반 공제 20%</small><b style="color:#ff5c8a">3,991만</b></div><div class="op">→</div><div class="bx"><small>특례 70%</small><b style="color:#2fa36b">804만</b></div></div>
<div class="total" style="top:610px"><small>지방소득세 포함 절세액</small><b>약 3,500만 원</b><span>4,390.1만 → 884.4만 원</span></div>
<img class="ch" src="ch/smile-piggy.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e"><b style="color:#e0463c">가정</b><br>· 양도차익 전부 임대기간 중 발생<br>· 기본세율, 다른 양도 없음</div>
{FT(5, True, '조특법 제97조의3, 소득세법 제95조②·제55조')}</div>''',
f'''<div class="c bg-night">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:34px">언제 등록하셨나요?</div><div class="h1" style="margin-top:8px">등록 시기별</div></div>
<div class="rows" style="top:390px">
 <div class="row"><div class="ic" style="background:#2fa36b">①</div><div class="tx">2023~2027년 등록<br><span style="color:#1f8a57">건설임대 10년 70%</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">2022년 이전 등록<br><span style="color:#1b5fa8">8년 50% · 10년 70%</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">97조의4 추가공제와<br><span style="color:#c0392b">중복 적용 불가</span></div></div>
</div>
{FT(6, True, '조특법 제97조의3①②, 부칙(2022.12.31.) 제38조')}</div>''',
_S217['CARDS'][6].replace('공익 출연 전에', '임대주택 팔기 전에').replace('<span class="hl">기한</span> 확인!', '<span class="hl">요건</span> 점검!').replace('2026.11.27 현행', '2026.12.11 현행'),
]
