import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]
CTA = runpy.run_path(os.path.join(_D, 'cta.py'))['CTA']

NUM = 464
SLUG = 'property-acquisition-debt-statement-notice-nts'
CAT = '증여세'
DATE = '2027-01-01'
TITLE = '집을 산 뒤 세무서에서 "재산 취득에 대한 채무내역 제출 안내"를 받으셨다면 — 신고된 소득·상속·증여·처분대금으로 취득가액이 설명되지 않아 보낸 안내입니다, 대출 내역을 기한 안에 내고 나중에 갚는 돈도 관리됩니다'
DESC = '국세청은 재산을 취득한 납세자 중 신고·과세된 소득금액, 신고·과세된 상속·수증재산가액, 재산 처분대금으로 취득에 직접 사용한 금액의 합계액이 취득재산 가액에 미달하는 경우 재산 취득에 직접 사용된 채무 내역 제출을 안내할 수 있고, 제출기간은 20일 범위에서 부여하며, 제출된 채무는 사후관리대상으로 입력해 안내합니다(상속세 및 증여세 사무처리규정 제17조~제20조, 국세청훈령 제2760호, 2026.8.3.). 입증되지 않는 금액이 취득가액의 20%와 2억 원 중 적은 금액 이상이면 재산 취득자금 증여추정이 문제될 수 있습니다(상속세 및 증여세법 제45조, 시행령 제34조). 2027-01-01 현행 법령 기준.'
OGDESC = '상속세 및 증여세법 제45조, 시행령 제34조, 상속세 및 증여세 사무처리규정(국세청훈령 제2760호) 제17조~제20조'
TAGS = ['증여세', '자금출처', '채무내역', '증여추정', '주택구입', '부산세무사']
ALTS = ['채무내역 제출 안내 (표지)', '채무내역 제출 안내 (상담 질문)', '안내 대상·절차 (목록)', '채무내역 제출 O·X 퀴즈', '증여추정 기준 (숫자 타일)', '증여추정 기준 계산 예시', '채무내역 제출 안내 (상담 안내)']

BODY = """<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
아파트를 사고 몇 달 뒤 세무서에서 <b>「재산 취득에 대한 채무내역 제출 안내」</b>라는 우편을 받고 놀라 전화 주시는 분들이 있습니다. 세무조사 통지가 아니라, <b>집을 산 돈이 어디서 왔는지</b> 중 대출 부분을 확인하려는 안내입니다. 국세청 내부 규정(상속세 및 증여세 사무처리규정)과 법 조문으로 정리해 드립니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li>신고된 <b>소득</b>, 신고된 <b>상속·증여재산</b>, 판 재산의 <b>처분대금</b>을 합쳐도 <b>취득가액에 못 미치는</b> 분이 안내 대상입니다(사무처리규정 제18조).</li><li>제출기간은 <b>20일 범위</b>에서 정해지고, 원칙적으로 직접 만나지 않는 <b>서면 확인</b>입니다. 낸 채무는 <b>사후관리대상</b>으로 등록되어 나중에 누가 갚는지도 관리됩니다(제20조).</li><li>입증되지 않는 금액이 <b>취득가액의 20%와 2억 원 중 적은 금액 이상</b>이면 부모님 등에게 받은 돈으로 보는 <b>증여추정</b>이 문제될 수 있습니다(상증법 제45조, 시행령 제34조).</li></ol>
<div class="small" style="margin-top:8px">(상속세 및 증여세법 제45조, 시행령 제34조, 상속세 및 증여세 사무처리규정(국세청훈령 제2760호, 2026.8.3.) 제17조~제20조 / 2027-01-01 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"작년에 7억 원짜리 아파트를 샀는데 세무서에서 채무내역을 내라는 안내문이 왔어요. 대출 받은 것 말고는 제 월급과 부모님께 증여 신고한 돈이에요. 어떻게 해야 하나요?"</div>

<h2>1. 국세청 사무처리규정은 이렇게 정하고 있습니다</h2>
<div class="tbl"><table>
<tr><th>규정</th><th>내용</th></tr>
<tr><td>제17조(일반사항)</td><td>재산 취득자금 등의 증여추정 검토 등을 위해 재산을 취득한 납세자에게 <b>취득에 직접 사용된 채무 내역</b> 등을 제출하도록 안내할 수 있음</td></tr>
<tr><td>제18조(안내대상자 선정)</td><td>① 신고·과세된 <b>소득금액</b> ② 신고·과세된 <b>상속·수증재산 가액</b> ③ 재산 <b>처분대금</b> 중 취득에 직접 쓴 금액의 합계가 <b>취득재산 가액에 미달</b>하는 경우</td></tr>
<tr><td>제19조(처리기한)</td><td>명단 통지일부터 1개월 이내 종결(1개월 이내 연장 가능)</td></tr>
<tr><td>제20조(제출안내 등)</td><td>안내문과 「재산 취득에 사용된 채무 내역서」를 서면 발송, 제출기간은 <b>20일 범위</b>. <b>간접확인</b>(직접 접촉 없이)이 원칙. 제출된 채무는 <b>사후관리대상</b>으로 입력하고 안내</td></tr>
</table></div>
<p class="small">※ 국세청 내부 사무처리규정으로, 실제 안내문에 적힌 제출기한과 서식을 따르시면 됩니다.</p>

<h2>2. 왜 중요한가요 — 재산 취득자금 증여추정</h2>
<p>직업·나이·소득·재산 상태로 보아 스스로 샀다고 보기 어려우면 그 취득자금을 <b>증여받은 것으로 추정</b>할 수 있습니다(상증법 제45조①). 다만 입증되지 않는 금액이 <b>취득가액의 20%와 2억 원 중 적은 금액</b>에 못 미치면 추정하지 않습니다(시행령 제34조①). 출처를 충분히 소명하면 추정하지 않습니다(제45조③).</p>
<div class="tbl"><table>
<tr><th>가상 사례 (취득가액 7억 원)</th><th>금액</th></tr>
<tr><td>신고된 근로소득 누계</td><td>2억 원</td></tr>
<tr><td>부모님 증여 신고분</td><td>5천만 원</td></tr>
<tr><td>주택담보대출(취득에 직접 사용)</td><td>3억 원</td></tr>
<tr><td>입증 합계</td><td>5억 5천만 원</td></tr>
<tr><td><b>입증되지 않는 금액</b></td><td><b>1억 5천만 원</b></td></tr>
<tr><td>추정 제외 기준: min(7억 × 20%, 2억)</td><td>1억 4천만 원</td></tr>
</table></div>
<p>이 사례는 입증되지 않는 금액(1억 5천만 원)이 기준(1억 4천만 원) 이상이어서, 나머지 자금의 출처(예: 이전 전세보증금 반환금, 예금)를 <b>추가로 소명</b>해야 합니다. 1천만 원을 넘게 더 입증하면 기준 아래로 내려갑니다.</p>
<p class="small">※ 가상 사례입니다. 대출은 본인이 실제로 갚아야 하는 채무여야 입증 자료가 됩니다.</p>

<h2>3. 이런 점을 꼭 확인하세요</h2>
<ul>
<li>제출한 대출은 <b>사후관리</b>됩니다. 나중에 부모님이 대신 갚으면 그 상환자금도 증여 문제가 됩니다(<a href="/column/398-debt-repayment-funds-gift-presumption.html">칼럼 398</a>).</li>
<li>부모님께 빌린 돈이라면 <b>차용증과 이자 지급 내역</b>이 있어야 채무로 인정받기 쉽습니다(<a href="/column/30-source-of-funds-family-loan.html">칼럼 30</a>).</li>
<li>안내 기한을 넘기거나 자료를 내지 않으면 신고내용 확인·조사로 이어질 수 있으니 <b>기한 안에</b> 제출하세요.</li>
</ul>

<h2>4. 챙겨 두실 것</h2>
<ul class="check">
<li>☐ <b>매매계약서</b>·잔금 지급 내역</li>
<li>☐ 대출 약정서·대출금 입금 내역</li>
<li>☐ 소득금액증명원(최근 여러 해)</li>
<li>☐ 증여세 신고서, 종전 주택 처분·전세보증금 반환 내역</li>
</ul>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>안내문 원본</td><td>제출 기한·요구 서식</td></tr>
<tr><td>자금 흐름표</td><td>취득자금 출처별 합계</td></tr>
<tr><td>가족 차입 서류</td><td>차용증·이자 지급 내역</td></tr>
</table></div>
""" + _CTA

BASIS = '2027.01.01 현행 법령 기준'
def HD(): return '<div class="ver">2027 Ver.</div><div class="brand"><img src="mark.png">세무법인 인성</div>'
def FT(n, basis=True, law=''): return (f'<div class="basis">{law + " · " if law else ""}{BASIS}</div>' if basis else '') + f'<div class="pg">{n} / 7</div>'

CARDS = [
f"""<div class="c bg-forest">{HD()}
<div class="bokeh" style="left:90px;top:220px;width:120px;height:120px;background:#ffe3b0;opacity:.25"></div>
<div class="bokeh" style="left:860px;top:260px;width:90px;height:90px;background:#d9f2c4;opacity:.3"></div>
<div class="cv-glow"></div>
<img class="ch" src="ch/smile-doc.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">세무서 "채무내역 제출 안내"</div><div class="t">당황 말고<br>기한 안에 제출</div><div class="series">증여세 절세 series 32편</div></div>
{FT(1, False)}</div>""",
f"""<div class="c dk bg-cream">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#a0522d">고객님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:840px"><div class="who">유○○ 고객님</div><div class="say">7억 아파트 샀더니<br>채무내역 내라는 안내문이…<br><span class="mk">세무조사인가요?</span></div></div>
<div class="bub r" style="right:60px;top:690px;width:680px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">조사가 아니라<br><span class="hl">자금 출처 확인</span>이에요</div></div>
<img class="ch" src="ch/smile-thumb.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#a0522d">절차 보기 →</div>
{FT(2, False)}</div>""",
f"""<div class="c bg-navy">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">채무내역 제출 안내</div><div class="h1" style="margin-top:8px">이렇게 진행돼요</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#e0463c">①</div><div class="tx">소득+증여+처분대금<br><span style="color:#c0392b">취득가액보다 적으면</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">채무 내역서<br><span style="color:#1b5fa8">20일 범위 안 제출</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">③</div><div class="tx">낸 대출은<br><span style="color:#1f8a57">사후관리 등록</span></div></div>
</div>
{FT(3, True, '상증세 사무처리규정 제18조·제20조')}</div>""",
f"""<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:58px;font-weight:900;line-height:1.3;letter-spacing:-2px">대출 내역만 내면<br>나중에 누가 갚든<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">상관없다?</span></div>
<div class="ox x" style="left:60px;top:640px"></div>
<img class="ch" src="ch/wow-none.svg" style="left:470px;top:620px;width:460px">
<div class="note" style="top:1020px">정답은 <b class="hl" style="font-weight:900">X</b>! 낸 채무는 <b style="font-weight:900">사후관리</b>돼요<br>부모님이 갚으면 증여 문제</div>
{FT(4, True, '상증세 사무처리규정 제20조③')}</div>""",
f"""<div class="c bg-sunset">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:34px">증여추정 제외 기준</div><div class="h1" style="margin-top:8px">미입증 금액이</div></div>
<div class="tiles" style="top:390px">
 <div class="tile t-blue"><div class="who">취득가액의</div><div class="amt" style="font-size:54px">20%</div></div>
 <div class="tile t-blue"><div class="who">또는</div><div class="amt" style="font-size:54px">2억 원</div></div>
 <div class="tile t-green"><div class="who">적은 금액 미만</div><div class="amt" style="font-size:50px">추정 X</div></div>
 <div class="tile t-red"><div class="who">이상이면</div><div class="amt" style="font-size:50px">소명 필요</div></div>
</div>
<div class="abs" style="left:60px;right:60px;top:1060px;font-size:32px;font-weight:800;color:#fff">출처를 충분히 소명하면 추정 안 해요</div>
{FT(5, True, '상증법 제45조, 시행령 제34조①')}</div>""",
f"""<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">7억 아파트, 입증 5.5억 (가상)</div><div class="h1" style="font-size:62px;margin-top:6px">미입증 금액은?</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>미입증</small><b style="font-size:54px">1.5억</b></div><div class="op">≥</div><div class="bx"><small>기준 min(20%,2억)</small><b style="font-size:54px">1.4억</b></div></div>
<div class="total" style="top:610px"><small>결과</small><b>추가 소명 필요</b><span>1천만 원 넘게 더 입증하면 기준 아래</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e">전세보증금·예금<br><b style="color:#e0463c">출처 자료 챙기기</b></div>
{FT(6, True, '상속세 및 증여세법 시행령 제34조①')}</div>""",
CTA('세무서 안내문을 받으셨다면,', '<span class="hl">기한 안에</span> 함께 준비해요!', '2027.01.01').replace('2026 Ver.', '2027 Ver.'),
]
