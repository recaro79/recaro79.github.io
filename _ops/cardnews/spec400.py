import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]
CTA = runpy.run_path(os.path.join(_D, 'cta.py'))['CTA']

NUM = 400
SLUG = 'rent-reduction-landlord-tax-credit-2028'
CAT = '종합소득세·법인세'
DATE = '2026-12-25'
TITLE = '상가 월세를 깎아 주신 건물주라면 — "착한 임대인 세액공제" 인하액의 70%(기준소득금액 1억 원 초과는 50%)를 소득세·법인세에서 빼 드립니다, 2028년 12월 31일까지'
DESC = '조세특례제한법 제96조의3과 시행령 제96조의3에 따라 상가건물 부동산임대업 사업자가 2021.6.30. 이전부터 계속 임차해 영업 중인 소상공인(특수관계인 아닌 사업자, 제외 업종 아님)의 임대료를 2020.1.1.부터 2028.12.31.까지 인하하면 인하액의 70%(기준소득금액 1억 원 초과 시 50%)를 소득세·법인세에서 공제합니다. 인하 직전보다 임대료·보증금을 올리면(갱신 시 5% 초과) 공제하지 않거나 추징합니다. 2026-12-25 현행 법령 기준.'
OGDESC = '조세특례제한법 제96조의3, 시행령 제96조의3'
TAGS = ['착한임대인', '상가임대료', '임대료인하', '세액공제', '소상공인', '부산세무사']
ALTS = ['착한 임대인 세액공제 (표지)', '착한 임대인 세액공제 (상담 질문)', '착한 임대인 세액공제 (대상 임차인)', '착한 임대인 세액공제 (O·X 퀴즈)', '착한 임대인 세액공제 (계산 예시)', '착한 임대인 세액공제 (추징 주의)', '착한 임대인 세액공제 (상담 안내)']

BODY = """<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
경기가 어려워 세입자 사장님의 <b>월세를 깎아 주시는</b> 건물주분들이 계십니다. 이런 분들을 위해 세법에는 <b>"상가임대료를 인하한 임대사업자에 대한 세액공제"</b>, 흔히 말하는 <b>착한 임대인 세액공제</b>가 있습니다. 깎아 준 임대료의 <b>70%</b>를 세금에서 빼 주니, 사실상 인하액 대부분을 나라가 함께 부담하는 셈입니다. 현재 <b>2028년 12월 31일까지</b> 적용됩니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li>상가 임대업 사업자가 <b>소상공인 임차인</b>의 임대료를 <b>2028.12.31.까지</b> 인하하면, 인하액의 <b>70%</b>(기준소득금액 1억 원 초과 시 <b>50%</b>)를 소득세·법인세에서 공제합니다.</li><li>임차인은 <b>2021.6.30. 이전부터 계속</b> 그 상가를 빌려 영업 중인 소상공인이어야 하고, 특수관계인이 아니며 제외 업종이 아니어야 합니다.</li><li>인하 직전보다 임대료·보증금을 <b>올리면</b>(갱신·재계약 시 5% 초과) 공제하지 않거나, 과세연도 종료 후 6개월 안에 올리면 <b>추징</b>합니다.</li></ol>
<div class="small" style="margin-top:8px">(조세특례제한법 제96조의3, 시행령 제96조의3 / 2026-12-25 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"10년째 1층에서 식당을 하시는 사장님 사정이 어려워서 내년부터 월세를 300만 원에서 200만 원으로 깎아 드리려고 합니다. 세금 혜택이 있나요?"</div>

<h2>1. 대상 임차인(임차소상공인) 요건</h2>
<div class="tbl"><table>
<tr><th>요건</th><th>근거</th></tr>
<tr><td>「소상공인기본법」상 <b>소상공인</b>일 것</td><td>시행령 제96조의3③1호가목</td></tr>
<tr><td>그 상가를 <b>2021.6.30. 이전부터 계속</b> 임차해 영업용으로 쓰고 있을 것</td><td>같은 호 나목</td></tr>
<tr><td>시행령 <b>별표 14의 제외 업종</b>을 영위하지 않을 것</td><td>같은 호 다목</td></tr>
<tr><td>임대인과 <b>특수관계인이 아닐 것</b></td><td>같은 호 라목</td></tr>
<tr><td><b>사업자등록</b>을 했을 것</td><td>같은 호 마목</td></tr>
</table></div>
<p class="small">※ 임대인도 상가건물 부동산임대업 <b>사업자등록</b>을 해야 하고, 대상 건물은 「상가건물 임대차보호법」상 상가건물입니다(시행령 제96조의3①②). 임대차계약 종료 전에 폐업한 임차인도 일정 요건을 갖추면 대상입니다(같은 조 ③2호).</p>

<h2>2. 계산 예시 (가상 사례)</h2>
<p>사연처럼 월세 <b>300만 원</b>을 1년 내내 <b>200만 원</b>으로 깎아 주고, 임대인의 기준소득금액(종합소득금액 + 임대료 인하액)이 1억 원 이하라고 가정합니다.</p>
<div class="tbl"><table>
<tr><th>구분</th><th>금액</th></tr>
<tr><td>임대료 인하액(연간)</td><td>(300만 − 200만) × 12개월 = <b>1,200만 원</b></td></tr>
<tr><td>세액공제(70%)</td><td><b>840만 원</b></td></tr>
<tr><td>기준소득금액이 1억 원을 넘는다면(50%)</td><td>600만 원</td></tr>
</table></div>
<p class="small">※ python으로 계산·검산한 가상 사례입니다. 보증금을 임대료로 환산한 금액은 인하액에서 제외합니다(시행령 제96조의3④). 임대료가 줄면 임대소득도 줄어 소득세가 함께 줄어드는 효과는 별도입니다.</p>

<h2>3. 공제가 안 되거나 추징되는 경우</h2>
<ul>
<li>임대료를 <b>인하하기 직전</b>의 임대료나 보증금보다 <b>인상</b>한 경우(갱신·재계약 때는 직전 금액의 <b>5% 초과</b> 인상)에는 공제하지 않습니다(시행령 제96조의3⑥⑦).</li>
<li>해당 과세연도 종료일 이후 <b>6개월 안</b>에 이런 인상이 있으면 이미 공제받은 세액을 <b>추징</b>합니다(같은 조 ⑦).</li>
<li>공제를 받으려면 과세표준 신고 때 <b>세액공제신청서</b>와 아래 서류를 내야 합니다(같은 조 ⑧).</li>
</ul>

<h2>4. 챙겨 두실 것</h2>
<ul class="check">
<li>☐ <b>인하 직전 임대차계약서</b>(2020.1.1. 이후 갱신했다면 갱신 계약서도)를 보관하세요.</li>
<li>☐ 임대료 인하 <b>확약서·변경계약서</b>를 임차인과 작성하세요.</li>
<li>☐ <b>세금계산서·입금 내역</b>으로 실제 받은 임대료를 확인할 수 있게 하세요.</li>
<li>☐ 임차인에게 <b>소상공인시장진흥공단 확인서</b>(소상공인·업종 요건)를 받아 두세요.</li>
<li>☐ 상가 임대 부가세 처리는 <a href="/column/207-commercial-deposit-deemed-rent-vat.html">칼럼 207</a>을 보세요.</li>
</ul>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>임대차계약서(인하 전·후)</td><td>인하액·인상 여부</td></tr>
<tr><td>임대료 인하 합의서</td><td>공제기간 인하 사실</td></tr>
<tr><td>세금계산서·통장 내역</td><td>실제 수령 임대료</td></tr>
<tr><td>소상공인 확인서</td><td>임차인 요건</td></tr>
</table></div>
""" + _CTA

BASIS = '2026.12.25 현행 법령 기준'
def HD(): return '<div class="ver">2026 Ver.</div><div class="brand"><img src="mark.png">세무법인 인성</div>'
def FT(n, basis=True, law=''): return (f'<div class="basis">{law + " · " if law else ""}{BASIS}</div>' if basis else '') + f'<div class="pg">{n} / 7</div>'

CARDS = [
f"""<div class="c bg-night">{HD()}
<div class="bokeh" style="left:90px;top:220px;width:120px;height:120px;background:#ffe3b0;opacity:.25"></div>
<div class="bokeh" style="left:860px;top:260px;width:90px;height:90px;background:#ffc59e;opacity:.3"></div>
<div class="cv-glow"></div>
<img class="ch" src="ch/wink-thumb.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">상가 월세를 깎아 주셨다면</div><div class="t">인하액의 70%<br>세금에서 빼 드려요</div><div class="series">종합소득세 절세 series 51편</div></div>
{FT(1, False)}</div>""",
f"""<div class="c dk bg-cream">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#a0522d">건물주님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:840px"><div class="who">노○○ 건물주님</div><div class="say">식당 사장님 월세를<br>300만→200만 원으로.<br><span class="mk">세금 혜택 있나요?</span></div></div>
<div class="bub r" style="right:60px;top:690px;width:680px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px"><span class="hl">착한 임대인</span><br>세액공제가 있어요</div></div>
<img class="ch" src="ch/smile-thumb.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#a0522d">대상 보기 →</div>
{FT(2, False)}</div>""",
f"""<div class="c bg-navy">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">임차인 요건</div><div class="h1" style="margin-top:8px">이런 세입자</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#3d8bff">①</div><div class="tx">소상공인<br><span style="color:#1b5fa8">사업자등록</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">②</div><div class="tx">2021.6.30. 이전부터<br><span style="color:#1f8a57">계속 임차·영업</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">특수관계인 아님·<br><span style="color:#c0392b">제외 업종 아님</span></div></div>
</div>
{FT(3, True, '조특법 시행령 제96조의3③')}</div>""",
f"""<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:60px;font-weight:900;line-height:1.3;letter-spacing:-2px">착한 임대인 세액공제는<br>코로나 때 끝난<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">제도다?</span></div>
<div class="ox x" style="left:60px;top:640px"></div>
<img class="ch" src="ch/wow-none.svg" style="left:470px;top:620px;width:460px">
<div class="note" style="top:1020px">정답은 <b class="hl" style="font-weight:900">X</b>! 현재<br><b style="font-weight:900">2028년 12월 31일까지</b> 적용돼요.</div>
{FT(4, True, '조특법 제96조의3①')}</div>""",
f"""<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">월세 300만 → 200만 원, 1년 (가상)</div><div class="h1" style="font-size:62px;margin-top:6px">세액공제</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>연간 인하액</small><b style="font-size:54px">1,200만</b></div><div class="op">×</div><div class="bx"><small>공제율</small><b style="color:#2fa36b;font-size:54px">70%</b></div></div>
<div class="total" style="top:610px"><small>소득세·법인세에서 공제</small><b>840만 원</b><span>기준소득금액 1억 초과면 50%(600만 원)</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e">보증금 환산액은<br><b style="color:#e0463c">인하액에서 제외</b></div>
{FT(5, True, '조특법 제96조의3①, 시행령 제96조의3④⑤')}</div>""",
f"""<div class="c bg-sunset">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:34px">이러면 안 돼요</div><div class="h1" style="margin-top:8px">추징 주의</div></div>
<div class="rows" style="top:390px">
 <div class="row"><div class="ic" style="background:#3d8bff">①</div><div class="tx">인하 직전보다<br><span style="color:#1b5fa8">임대료·보증금 인상</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">②</div><div class="tx">갱신·재계약 시<br><span style="color:#1f8a57">5% 초과 인상</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">과세연도 끝나고<br><span style="color:#c0392b">6개월 안 인상 → 추징</span></div></div>
</div>
<div class="abs" style="left:60px;right:60px;top:1060px;font-size:34px;font-weight:800;color:#fff">인하 확약서·변경계약서 꼭 쓰세요!</div>
{FT(6, True, '조특법 시행령 제96조의3⑥⑦')}</div>""",
CTA('세입자 월세를 깎아 주셨다면,', '<span class="hl">세액공제</span> 신청!', '2026.12.25'),
]
