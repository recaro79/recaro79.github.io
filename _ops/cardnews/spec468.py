import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]
CTA = runpy.run_path(os.path.join(_D, 'cta.py'))['CTA']

NUM = 468
SERIES = '34'
SLUG = 'disability-employment-levy-deductible-refund-claim'
CAT = '법인세'
DATE = '2027-01-01'
TITLE = '회사가 낸 장애인고용부담금, 법인세를 돌려받을 수 있습니다 — 대법원이 2024년 고용분까지는 비용(손금)으로 인정, 2021 사업연도분 경정청구는 2027년 3월 31일까지입니다'
DESC = '대법원은 장애인고용부담금이 구 법인세법 제21조제5호의 "의무 불이행에 대한 제재로서 부과되는 공과금"에 해당하지 않아 손금에 산입된다고 판결했습니다(대법원 2026.3.12. 선고 2024두30809). 재정경제부도 2024.12.31. 개정 전 규정으로는 손금불산입 공과금이 아니고, 개정 규정은 2025.1.1. 이후 의무 불이행으로 부담금 의무가 발생하는 분부터 적용한다고 해석했습니다(재정경제부 법인세제과-415, 2026.5.29.). 부담금을 손금에 넣지 않고 신고했다면 법정신고기한 후 5년 안에 경정청구할 수 있습니다(국세기본법 제45조의2). 2027-01-01 현행 법령 기준.'
OGDESC = '법인세법 제21조제5호(2024.12.31. 개정 전·후), 국세기본법 제45조의2, 대법원 2024두30809, 재정경제부 법인세제과-415, 국세청 기준-2026-법규법인-0031, 조심 2026서0732'
TAGS = ['법인세', '장애인고용부담금', '손금산입', '경정청구', '공과금', '부산세무사']
ALTS = ['장애인고용부담금 법인세 환급 (표지)', '부담금 비용 처리 문의 (상담 질문)', '부담금은 늘 비용 안 됨 O·X 퀴즈', '기간별 정리 (목록)', '경정청구 핵심 숫자 (숫자 타일)', '환급 예시 (계산 예시)', '경정청구 (상담 안내)']

BODY = """<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
상시 근로자 100명 이상 회사가 장애인을 의무고용률만큼 고용하지 못하면 해마다 <b>장애인고용부담금</b>을 냅니다. 그동안 정부 해석에 따라 이 부담금은 법인세 계산에서 비용(손금)으로 인정되지 않았는데, <b>2026년 3월 대법원이 "비용으로 인정해야 한다"</b>고 판결했고 재정경제부도 해석을 바꿨습니다. 이미 낸 법인세를 <b>경정청구로 돌려받을 수 있는지</b> 정리해 드립니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li>대법원: 장애인고용부담금은 구 법인세법 제21조제5호의 <b>"제재로서 부과되는 공과금"이 아니므로 손금</b>에 해당합니다(대법원 2026.3.12. 선고 2024두30809).</li><li>재정경제부: 2024.12.31. 개정 전 규정으로는 손금불산입 공과금이 아니고, 개정 규정(손금불산입)은 <b>2025.1.1. 이후 의무 불이행으로 부담금 의무가 생기는 분부터</b> 적용합니다(법인세제과-415, 2026.5.29.).</li><li>그동안 손금에 넣지 않고 신고하셨다면 <b>법정신고기한 후 5년 안에 경정청구</b>할 수 있습니다. 12월 결산 법인의 <b>2021 사업연도분은 2027년 3월 31일까지</b>입니다.</li></ol>
<div class="small" style="margin-top:8px">(법인세법 제21조, 국세기본법 제45조의2 / 2027-01-01 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"저희 회사는 매년 1월 장애인고용부담금을 수천만 원씩 냅니다. 법인세 신고 때는 비용이 안 된다고 해서 늘 손금불산입했는데, 이제 돌려받을 수 있나요?"</div>

<h2>1. 법은 이렇게 바뀌었습니다</h2>
<div class="tbl"><table>
<tr><th>구분</th><th>법인세법 제21조제5호 문구</th></tr>
<tr><td>개정 전<br>(2024.12.31. 법률 제20613호로 개정되기 전)</td><td>법령에 따른 의무의 불이행 또는 금지·제한 등의 위반<b>에 대한 제재(制裁)로서</b> 부과되는 공과금 → 손금불산입</td></tr>
<tr><td>개정 후<br>(2025.1.1. 시행)</td><td>법령에 따른 의무의 불이행 또는 금지·제한 등의 위반<b>을 이유로</b> 부과되는 공과금 → 손금불산입</td></tr>
<tr><td>국세기본법 제45조의2①</td><td>법정신고기한까지 신고한 자는 <b>법정신고기한이 지난 후 5년 이내</b>에 과세표준·세액의 경정을 청구할 수 있음</td></tr>
</table></div>
<p class="small">※ 개인사업자의 필요경비 불산입 규정(소득세법 제33조①12호)도 2024.12.31. 같은 문구("위반을 이유로 부과되는 공과금")로 개정되어 있습니다. 개인사업자의 개정 전 기간분은 따로 검토가 필요합니다.</p>

<h2>2. 법원·정부는 이렇게 봅니다</h2>
<div class="tbl"><table>
<tr><th>근거</th><th>내용</th></tr>
<tr><td>대법원 2024두30809<br>(2026.3.12., 상고기각)</td><td>장애인고용부담금은 의무를 이행하지 않은 것을 이유로 부과되지만, 구 법인세법 제21조제5호의 <b>"제재로서 부과되는 공과금"에는 해당하지 않으므로</b> 손금불산입 대상이 아님(경정청구 거부처분 취소)</td></tr>
<tr><td>재정경제부 법인세제과-415<br>(2026.5.29.)</td><td>장애인고용부담금은 개정 전 제21조제5호 공과금에 <b>해당하지 않으나</b>, 개정된 제21조제5호 공과금에는 <b>해당</b>. 개정 규정은 <b>2025.1.1. 이후 장애인고용 의무 불이행에 따라 부담금 의무가 발생하는 분부터</b> 적용</td></tr>
<tr><td>국세청 기준-2026-법규법인-0031<br>(2026.6.2.)</td><td>기존 예규(2018.2.21. 이후 신고·납부분 손금불산입)와 대법원 판결이 상충해 경정청구가 잇따르자 위 재정경제부 해석을 따르도록 회신</td></tr>
<tr><td>조심 2026서0732<br>(2026.8.18.)</td><td>2019~2023 사업연도 부담금을 손금불산입하고 신고한 법인의 경정청구를 거부한 처분은 잘못(대법원 판결·재정경제부 해석 인용, 과세관청도 직권 감액 경정 중)</td></tr>
</table></div>

<h2>3. 얼마나 돌려받을 수 있을까요 (가상 사례)</h2>
<p>12월 결산 법인이 2023 사업연도에 부담금 1억 원을 손금불산입해 과세표준 10억 원으로 신고한 경우입니다(2023 사업연도 세율, 법인세법 제55조①).</p>
<div class="tbl"><table>
<tr><th>구분</th><th>당초 신고</th><th>경정청구 후</th></tr>
<tr><td>과세표준</td><td>10억 원</td><td>9억 원</td></tr>
<tr><td>법인세 산출세액</td><td>1억 7,000만 원</td><td>1억 5,100만 원</td></tr>
<tr><td>법인지방소득세(10% 가정)</td><td>1,700만 원</td><td>1,510만 원</td></tr>
<tr><td><b>환급 예상액</b></td><td colspan="2" style="text-align:center"><b>약 2,090만 원</b>(+ 환급가산금)</td></tr>
</table></div>
<p class="small">※ 가상 사례입니다. 세액공제·최저한세·이월결손금 등에 따라 실제 환급액은 달라집니다. 법인지방소득세는 지방자치단체에 따로 경정청구합니다.</p>

<h2>4. 이런 점을 꼭 확인하세요</h2>
<ul>
<li><b>2024년 고용분까지</b>(2024.12.31. 이전 의무 불이행 발생분)의 부담금이 손금 대상입니다. <b>2025년 고용분부터</b>는 개정 규정으로 손금불산입됩니다.</li>
<li>경정청구 기한은 <b>각 사업연도 법정신고기한부터 5년</b>입니다. 12월 결산 법인의 2021 사업연도분(신고기한 2022.3.31.)은 <b>2027.3.31.</b>이 마지막 날입니다.</li>
<li>그 부담금을 <b>어느 사업연도 손금으로 볼지</b>(부담금 발생·납부 시기)는 회사의 회계처리와 신고 내용에 따라 확인이 필요합니다.</li>
<li>벌금·과태료 등 다른 공과금의 손금 여부는 <a href="/column/198-corporate-fines-penalties-nondeductible.html">칼럼 198</a>을 참고하세요.</li>
</ul>

<h2>5. 챙겨 두실 것</h2>
<ul class="check">
<li>☐ 연도별 장애인고용부담금 신고서·납입영수증(한국장애인고용공단)</li>
<li>☐ 해당 사업연도 법인세 신고서, 세무조정계산서(손금불산입 내역)</li>
<li>☐ 법인지방소득세 신고서(지자체 경정청구용)</li>
</ul>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>부담금 납입영수증</td><td>부담금 귀속 연도, 금액</td></tr>
<tr><td>법인세 세무조정계산서</td><td>손금불산입 처리 여부, 경정청구 가능 연도</td></tr>
<tr><td>최근 5년 법인세 신고서</td><td>환급 예상액, 최저한세 영향</td></tr>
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
<img class="ch" src="ch/wow-piggy.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">장애인고용부담금</div><div class="t">법인세,<br>돌려받으세요</div><div class="series">법인세 절세 series {SERIES}편</div></div>
{FT(1, False)}</div>""",
f"""<div class="c dk bg-mint">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#11684a">대표님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:840px"><div class="who">한○○ 대표님</div><div class="say">매년 낸 부담금,<br>비용이 안 된다고 해서<br><span class="mk">늘 손금불산입했어요</span></div></div>
<div class="bub r" style="right:60px;top:690px;width:680px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">2024년분까지는<br><span class="hl">경정청구</span> 하세요!</div></div>
<img class="ch" src="ch/smile-thumb.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#11684a">퀴즈로 확인 →</div>
{FT(2, False)}</div>""",
f"""<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:58px;font-weight:900;line-height:1.3;letter-spacing:-2px">장애인고용부담금은<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">예전 것도</span> 비용이<br>안 된다?</div>
<div class="ox x" style="left:60px;top:640px"></div>
<img class="ch" src="ch/wink-none.svg" style="left:470px;top:620px;width:460px">
<div class="note" style="top:1020px">정답은 <b class="hl" style="font-weight:900">X</b>! 대법원이<br><b style="font-weight:900">손금이라고 판결</b>했어요</div>
{FT(3, True, '대법원 2024두30809')}</div>""",
f"""<div class="c bg-navy">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">어느 해 부담금인가요?</div><div class="h1" style="margin-top:8px">기간별로 달라요</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#2fa36b">①</div><div class="tx">2024년 고용분까지<br><span style="color:#1f8a57">손금 O → 경정청구</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">②</div><div class="tx">2025년 고용분부터<br><span style="color:#c0392b">손금 X (법 개정)</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">③</div><div class="tx">청구 기한<br><span style="color:#1b5fa8">신고기한 후 5년</span></div></div>
</div>
{FT(4, True, '재정경제부 법인세제과-415')}</div>""",
f"""<div class="c bg-sunset">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="font-size:34px;color:#fff3b0">경정청구, 서두르세요</div><div class="h1" style="margin-top:8px">숫자로 기억</div></div>
<div class="tiles" style="top:390px">
 <div class="tile t-blue"><div class="who">청구 기한</div><div class="amt" style="font-size:50px">5년</div></div>
 <div class="tile t-green"><div class="who">2021년분 마감</div><div class="amt" style="font-size:50px">27.3.31</div></div>
 <div class="tile t-orange"><div class="who">손금 대상</div><div class="amt" style="font-size:50px">~2024년분</div></div>
 <div class="tile t-violet"><div class="who">지방소득세</div><div class="amt" style="font-size:50px">따로 청구</div></div>
</div>
<div class="abs" style="left:60px;right:60px;top:1060px;font-size:32px;font-weight:800;color:#fff">12월 결산 법인 기준</div>
{FT(5, True, '국세기본법 제45조의2①')}</div>""",
f"""<div class="c dk bg-sky">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#1b5fa8">부담금 1억 원 (가상·2023 사업연도)</div><div class="h1" style="font-size:62px;margin-top:6px">얼마 돌려받나?</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>과세표준</small><b style="font-size:54px">10억</b></div><div class="op">→</div><div class="bx"><small>경정 후</small><b style="font-size:54px">9억</b></div></div>
<div class="total" style="top:610px"><small>환급 예상액</small><b>약 2,090만 원</b><span>법인세 19% 구간 + 지방소득세 · 환급가산금 별도</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e">부담금 납입영수증<br><b style="color:#e0463c">연도별로 모아 두세요!</b></div>
{FT(6, True, '법인세법 제55조①(2023 사업연도)')}</div>""",
CTA('장애인고용부담금을 내셨다면,', '<span class="hl">경정청구 기한</span>부터 확인해요!', '2027.01.01').replace('2026 Ver.', '2027 Ver.'),
]
