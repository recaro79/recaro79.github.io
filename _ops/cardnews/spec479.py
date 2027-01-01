import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]
CTA = runpy.run_path(os.path.join(_D, 'cta.py'))['CTA']

NUM = 479
SERIES = '70'
SLUG = 'regulated-area-temporary-two-house-1year-move-in-2020-2022'
CAT = '양도소득세'
DATE = '2027-01-01'
TITLE = '2020~2022년 조정지역에서 집을 갈아타며 비과세를 받으셨다면 — 그때는 새 집으로 1년 안에 세대 전원이 전입해야 했습니다, 전입하지 않아 2억 8천만 원이 추징된 판결이 나왔습니다'
DESC = '조정대상지역 종전주택을 가진 1세대가 2019.12.17. 이후 조정대상지역 신규주택을 취득하고 2022.5.9.까지 종전주택을 양도한 경우, 일시적 2주택 비과세를 받으려면 신규주택 취득일부터 1년 안에 세대전원이 이사·전입하고 1년 안에 종전주택을 양도해야 했습니다(구 소득세법 시행령 제155조①2호, 부칙 제30395호 제15조·제32654호 제3조). 서울행정법원은 임차 보증금 반환 문제 등으로 전입하지 못한 사안에서 비과세 배제와 2억 8,359만 원 추징을 적법하다고 판결했고(2025구단54585, 2026.8.21.), 신규주택 취득 후 기존 임차인과 갱신한 임대차는 기한 연장 사유가 아니라고 보았습니다(대법원 2026두30078 인용). 2027-01-01 현행 법령 기준.'
OGDESC = '구 소득세법 시행령 제155조①2호(2020.2.11.~2022.5.30.), 부칙 제30395호 제15조·제32654호 제3조, 현행 제155조①1호, 국세기본법 제26조의2, 서울행정법원 2025구단54585, 대법원 2026두30078'
TAGS = ['양도소득세', '일시적2주택', '조정대상지역', '전입요건', '비과세추징', '부산세무사']
ALTS = ['조정지역 갈아타기 전입 요건 (표지)', '예전 비과세 문의 (상담 질문)', '전입 안 해도 비과세 O·X 퀴즈', '시기별 요건 (목록)', '핵심 숫자 (숫자 타일)', '추징 사례 (계산 예시)', '일시적 2주택 (상담 안내)']

BODY = """<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
일시적 2주택 비과세 요건은 지난 몇 년 동안 여러 번 바뀌었습니다. 특히 <b>2020년~2022년 5월</b> 사이에 조정대상지역 안에서 집을 갈아타신 분은, 지금과 달리 <b>새 집으로 1년 안에 세대 전원이 전입</b>해야 비과세가 되었습니다. 이 요건을 지키지 못해 수년 뒤 추징된 사건의 판결이 2026년에 나왔습니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li>조정지역 종전주택을 가진 세대가 <b>2019.12.17. 이후</b> 조정지역 신규주택을 사서 <b>2022.5.9. 이전</b>에 종전주택을 판 경우, 신규주택 취득일부터 <b>1년 안에 세대전원 전입 + 1년 안에 종전주택 양도</b>가 모두 필요했습니다.</li><li>전입하지 못해 비과세가 취소되고 <b>2억 8,359만 원</b>(가산세 포함)이 추징된 처분이 적법하다는 판결이 나왔습니다(서울행정법원 2025구단54585). 취득 후 기존 세입자와 <b>갱신한 임대차</b>는 기한 연장 사유로 인정되지 않습니다.</li><li>지금은 전입 요건이 없고, 2026.8.4. 이후 조정지역끼리 갈아타면 <b>2년 안 양도</b>가 기준입니다(현행 시행령 제155조①1호).</li></ol>
<div class="small" style="margin-top:8px">(소득세법 시행령 제155조, 부칙 제30395호·제32654호·제36737호, 국세기본법 제26조의2 / 2027-01-01 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"2021년에 살던 아파트를 팔고 비과세로 신고했습니다. 새로 산 집에 세입자가 있어서 아직 들어가 살지는 못했는데, 지금 와서 문제가 될 수 있나요?"</div>

<h2>1. 시기별로 요건이 달랐습니다</h2>
<div class="tbl"><table>
<tr><th>종전주택 양도 시기(조정→조정)</th><th>일시적 2주택 요건</th></tr>
<tr><td>2019.12.17. 이후 신규 취득 ~ <b>2022.5.9.</b> 양도</td><td>신규주택 취득일부터 <b>1년 안에 세대전원 이사·전입</b> + <b>1년 안에 종전주택 양도</b>. 취득 당시 기존 임차인이 있으면 그 임대차 종료일까지(최대 2년), <b>취득 후 갱신한 임대차는 불인정</b></td></tr>
<tr><td>2022.5.10. 이후 양도</td><td>전입 요건 삭제, 2년 안 양도(부칙 제32654호 제3조) → 이후 2023.1.12. 양도분부터 3년으로 통일</td></tr>
<tr><td>현행(2026.10.1. 시행)</td><td>2026.8.4. 이후 조정지역 신규주택 취득 + 2026.10.1. 이후 양도분은 <b>2년 안 양도</b>(전입 요건 없음), 그 밖은 3년(시행령 제155조①, 부칙 제36737호 제2조)</td></tr>
</table></div>
<p class="small">※ 양도소득세를 다시 부과할 수 있는 기간(부과제척기간)은 원칙적으로 5년이라(국세기본법 제26조의2①), 2021~2022년 양도분은 아직 세무서가 다시 볼 수 있습니다.</p>

<h2>2. 법원은 이렇게 판단했습니다</h2>
<div class="tbl"><table>
<tr><th>판결</th><th>내용</th></tr>
<tr><td>서울행정법원 2025구단54585<br>(2026.8.21., 기각)</td><td>2020.12.21. 조정지역 신규주택 취득(기존 임차인 거주, 임대차 만료 2021.10.30.), 2021.1.8. 종전주택 양도·비과세 신고. 원고는 부모 봉양, 본인 임차주택 보증금 미반환 등을 이유로 이사하지 못했다고 주장.<br>법원: 비과세 특례는 <b>엄격하게 해석</b>해야 하고, 예외는 취학·근무·질병 요양 등으로 <b>세대 일부</b>가 이사 못 한 경우뿐 → 세대 누구도 전입하지 않아 <b>비과세 배제 적법</b>(추징 2억 8,359만 5,380원, 가산세 포함)</td></tr>
<tr><td>대법원 2026두30078<br>(2026.6.5., 위 판결에서 인용)</td><td>"그 임대차기간이 끝나는 날"은 신규주택 취득 당시 존속하던 기존 임대차의 종료일을 뜻하고, <b>취득 후 연장·갱신한 임대차</b>의 종료일은 포함되지 않음</td></tr>
</table></div>

<h2>3. 이런 분은 꼭 점검하세요</h2>
<ul>
<li><b>2020년~2022년 5월</b> 사이 조정지역에서 종전주택을 비과세로 파신 분 중, 새 집으로 <b>1년 안에 전입하지 않은</b> 분</li>
<li>새 집 세입자와 <b>계약을 연장</b>해 준 뒤 그 만료일에 맞춰 들어가신 분</li>
<li>세대 일부만 전입했다면 그 사유가 <b>취학·근무·질병 요양</b> 등 인정 사유인지 증빙이 있는지</li>
</ul>
<p>해당된다면 세무서 안내를 기다리기보다 먼저 사실관계를 정리해 <b>수정신고</b> 여부를 검토하는 것이 가산세 부담을 줄이는 방법일 수 있습니다.</p>
<p class="small">※ 개별 사실관계에 따라 결론이 달라질 수 있습니다. 일시적 2주택 기본 요건은 <a href="/column/04-temporary-two-house.html">칼럼 04</a>를 참고하세요.</p>

<h2>4. 챙겨 두실 것</h2>
<ul class="check">
<li>☐ 종전주택 양도일·신규주택 취득일(잔금일·등기일)</li>
<li>☐ 세대원 주민등록초본(전입일)</li>
<li>☐ 신규주택 취득 당시 임대차계약서(만료일), 이후 갱신 여부</li>
<li>☐ 이사하지 못한 세대원의 취학·근무·요양 증빙</li>
</ul>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>양도소득세 신고서</td><td>비과세 적용 조문, 양도일</td></tr>
<tr><td>주민등록초본</td><td>1년 내 전입 여부</td></tr>
<tr><td>신규주택 임대차계약서</td><td>기존 임대차 종료일</td></tr>
</table></div>
""" + _CTA

BASIS = '2027.01.01 현행 법령 기준'
def HD(): return '<div class="ver">2027 Ver.</div><div class="brand"><img src="mark.png">세무법인 인성</div>'
def FT(n, basis=True, law=''): return (f'<div class="basis">{law + " · " if law else ""}{BASIS}</div>' if basis else '') + f'<div class="pg">{n} / 7</div>'

CARDS = [
f"""<div class="c bg-night">{HD()}
<div class="bokeh" style="left:90px;top:220px;width:120px;height:120px;background:#ffe3b0;opacity:.25"></div>
<div class="bokeh" style="left:860px;top:260px;width:90px;height:90px;background:#f2c4d9;opacity:.3"></div>
<div class="cv-glow"></div>
<img class="ch" src="ch/wow-magnify.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">2020~2022년 조정지역 갈아타기</div><div class="t">1년 안 전입,<br>하셨나요?</div><div class="series">양도세 절세 series {SERIES}편</div></div>
{FT(1, False)}</div>""",
f"""<div class="c dk bg-cream">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#8a5a12">고객님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:840px"><div class="who">한○○ 고객님</div><div class="say">2021년에 비과세로 팔았는데<br>새 집엔 세입자가 있어서<br><span class="mk">아직 전입 못 했어요</span></div></div>
<div class="bub r" style="right:60px;top:690px;width:680px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">그 시기엔<br><span class="hl">1년 내 전입</span> 필수였어요</div></div>
<img class="ch" src="ch/smile-thumb.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#8a5a12">퀴즈로 확인 →</div>
{FT(2, False)}</div>""",
f"""<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:56px;font-weight:900;line-height:1.3;letter-spacing:-2px">새 집 세입자와 계약을<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">연장해 주면</span><br>전입 기한도 늘어난다?</div>
<div class="ox x" style="left:60px;top:640px"></div>
<img class="ch" src="ch/wink-none.svg" style="left:470px;top:620px;width:460px">
<div class="note" style="top:1020px">정답은 <b class="hl" style="font-weight:900">X</b>! 취득 후 갱신한<br><b style="font-weight:900">임대차는 인정 안 돼요</b></div>
{FT(3, True, '대법원 2026두30078')}</div>""",
f"""<div class="c bg-navy">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">조정→조정 갈아타기</div><div class="h1" style="margin-top:8px">시기별 요건</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#e0463c">①</div><div class="tx">~2022.5.9. 양도<br><span style="color:#c0392b">1년 내 전입 + 1년 내 양도</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">2022.5.10.~ 양도<br><span style="color:#1b5fa8">전입 요건 없음</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">③</div><div class="tx">현행(2026.10.~)<br><span style="color:#1f8a57">2년 안 양도</span></div></div>
</div>
{FT(4, True, '구 시행령 제155조①2호, 현행 제155조①1호')}</div>""",
f"""<div class="c bg-sunset">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="font-size:34px;color:#fff3b0">예전 비과세 점검</div><div class="h1" style="margin-top:8px">숫자로 기억</div></div>
<div class="tiles" style="top:390px">
 <div class="tile t-blue"><div class="who">전입 기한</div><div class="amt" style="font-size:50px">1년</div></div>
 <div class="tile t-green"><div class="who">세입자 있으면</div><div class="amt" style="font-size:50px">최대 2년</div></div>
 <div class="tile t-orange"><div class="who">부과제척기간</div><div class="amt" style="font-size:50px">5년</div></div>
 <div class="tile t-violet"><div class="who">인정 사유</div><div class="amt" style="font-size:50px">취학·근무</div></div>
</div>
<div class="abs" style="left:60px;right:60px;top:1060px;font-size:32px;font-weight:800;color:#fff">세대 일부만 이사 못 한 경우만 예외</div>
{FT(5, True, '국세기본법 제26조의2①')}</div>""",
f"""<div class="c dk bg-sky">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#1b5fa8">실제 판결 사례</div><div class="h1" style="font-size:62px;margin-top:6px">추징된 세금</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>신고</small><b style="font-size:54px">비과세</b></div><div class="op">→</div><div class="bx"><small>4년 뒤</small><b style="font-size:50px">추징</b></div></div>
<div class="total" style="top:610px"><small>가산세 포함 추징액</small><b>2억 8,359만 원</b><span>서울행정법원 2025구단54585</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e">해당된다면<br><b style="color:#e0463c">먼저 상담하세요!</b></div>
{FT(6, True, '서울행정법원 2025구단54585')}</div>""",
CTA('예전에 집을 갈아타셨다면,', '<span class="hl">전입 날짜</span>부터 확인해요!', '2027.01.01').replace('2026 Ver.', '2027 Ver.'),
]
