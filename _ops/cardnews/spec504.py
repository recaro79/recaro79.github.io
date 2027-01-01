import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]
CTA = runpy.run_path(os.path.join(_D, 'cta.py'))['CTA']

NUM = 504
SERIES = '70'
SLUG = 'savings-insurance-10-year-tax-free-policyholder-change-resets'
CAT = '종합소득세'
DATE = '2027-01-01'
TITLE = '10년 넘게 유지한 저축성보험, 계약자를 자녀로 바꾸셨다면 — 바꾼 날부터 10년을 다시 세야 보험차익이 비과세됩니다'
DESC = '저축성보험의 보험차익(받는 보험금 − 낸 보험료)은 이자소득이지만, 최초 납입일부터 10년 이상 유지하고 일시납 1억 원 이하 또는 월적립식(5년 이상 납입, 월 150만 원 이하, 균등 납입) 요건을 갖추면 비과세입니다(소득세법 제16조①9호, 시행령 제25조③). 그런데 계약자 명의를 바꾸면(사망에 따른 변경은 제외) 그 변경일이 최초납입일로 바뀌어 10년을 다시 셉니다(시행령 제25조⑥1호). 2027-01-01 현행 법령 기준.'
OGDESC = '소득세법 제16조①9호·제129조, 소득세법 시행령 제25조'
TAGS = ['종합소득세', '저축성보험', '보험차익', '비과세', '계약자변경', '부산세무사']
ALTS = ['저축성보험 계약자 변경 (표지)', '보험 명의 자녀로 변경 문의 (상담 질문)', '계약자 바꿔도 10년 그대로 O·X 퀴즈', '비과세 요건 (목록)', '핵심 숫자 (숫자 타일)', '과세 시 세액 예시 (계산 예시)', '보험 세금 상담 (상담 안내)']

BODY = """<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
오래 넣어 온 저축성보험을 자녀에게 물려주려고 <b>계약자 명의를 자녀로 바꾸는</b> 경우가 있습니다. 그런데 이렇게 바꾸면 <b>10년 유지 비과세</b>를 위한 기간이 처음부터 다시 시작될 수 있습니다. 정리해 드립니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li>저축성보험의 보험차익은 이자소득이지만, <b>10년 이상 유지</b>하고 <b>일시납 1억 원 이하</b> 또는 <b>월적립식 요건</b>을 갖추면 비과세입니다.</li><li>계약자 명의를 바꾸면(사망에 따른 변경은 제외) <b>바꾼 날이 새 최초납입일</b>이 되어 10년을 <b>다시</b> 셉니다(시행령 제25조⑥1호).</li><li>비과세가 안 되면 보험차익에 <b>14%(지방소득세 포함 15.4%)</b>를 원천징수하고, 금융소득이 연 2천만 원을 넘으면 종합과세됩니다.</li></ol>
<div class="small" style="margin-top:8px">(소득세법 제16조①9호·제129조, 시행령 제25조 / 2027-01-01 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"제가 8년 넣은 저축성보험을 아들 명의로 바꿔 주려고 합니다. 2년만 더 있으면 10년인데, 아들이 그때 해지하면 비과세 되나요?"</div>

<h2>1. 저축성보험 비과세, 이런 요건입니다</h2>
<div class="tbl"><table>
<tr><th>유형</th><th>요건 (2017.4.1. 이후 계약)</th></tr>
<tr><td>공통</td><td>최초로 보험료를 낸 날부터 만기일 또는 중도해지일까지 <b>10년 이상</b> (소득세법 제16조①9호가목)</td></tr>
<tr><td>일시납 등</td><td>계약자 1명당 모든 저축성보험 보험료 합계 <b>1억 원 이하</b>(2017.3.31.까지 계약은 2억 원). 다만 10년이 지나기 전에 확정기간 연금으로 나눠 받는 경우는 제외 (시행령 제25조③1호)</td></tr>
<tr><td>월적립식</td><td>① 납입기간 <b>5년 이상</b> ② 기본보험료 <b>균등</b>(최초 기본보험료의 1배 이내 증액 가능), 선납 6개월 이내 ③ 계약자 1명당 월 보험료 합계 <b>150만 원 이하</b> (시행령 제25조③2호)</td></tr>
<tr><td>종신형 연금보험</td><td>55세 이후 사망 시까지 연금으로만 수령, 계약자·피보험자·수익자 동일 등 (시행령 제25조④)</td></tr>
</table></div>

<h2>2. 계약자를 바꾸면 10년이 다시 시작됩니다</h2>
<div class="tbl"><table>
<tr><th>변경 사유</th><th>최초납입일</th></tr>
<tr><td><b>계약자 명의 변경</b> (사망에 따른 변경은 제외)</td><td><b>변경일</b>을 새 최초납입일로 봄</td></tr>
<tr><td>보장성보험을 저축성보험으로 변경</td><td>변경일</td></tr>
<tr><td>최초 기본보험료의 <b>1배를 넘게 증액</b></td><td>변경일</td></tr>
<tr><td>계약자 <b>사망</b>으로 상속인에게 명의 변경</td><td>바뀌지 않음(변경 사유에서 제외)</td></tr>
</table></div>
<p class="small">※ 소득세법 시행령 제25조⑥. 월적립식 보험은 변경일까지의 납입기간을 5년 납입기간에 포함하고, 변경 전 낸 보험료는 균등 요건을 갖춘 것으로 봅니다(같은 항 단서).</p>

<h2>3. 비과세가 안 되면 (가상 사례)</h2>
<p>일시납 <b>1억 원</b>을 넣고 8년째에 계약자를 아들로 바꾼 뒤, 2년 후(최초 납입일부터 10년) 해지해 <b>1억 3천만 원</b>을 받았다고 가정합니다. 바꾼 날부터는 2년뿐이라 비과세 요건을 갖추지 못합니다.</p>
<div class="tbl"><table>
<tr><th>구분</th><th>금액</th></tr>
<tr><td>보험차익 (1억 3천만 − 1억)</td><td>3,000만 원</td></tr>
<tr><td>이자소득세 원천징수 14%</td><td>420만 원</td></tr>
<tr><td>지방소득세 1.4%</td><td>42만 원</td></tr>
<tr><td>합계</td><td><b>462만 원</b></td></tr>
</table></div>
<p class="small">※ python으로 계산·검산한 가상 사례입니다. 다른 이자·배당과 합친 금융소득이 연 2천만 원을 넘으면 다른 소득과 합산해 종합과세됩니다. 계약자를 바꾸지 않고 10년을 채웠다면 비과세였을 금액입니다.</p>

<h2>4. 이런 점을 꼭 확인하세요</h2>
<ul>
<li>보험료를 부모님이 냈는데 자녀가 보험금을 받으면 <b>증여세</b> 문제도 따로 생깁니다(<a href="/column/65-insurance-proceeds-gift.html">칼럼 65</a>).</li>
<li>자녀에게 넘기실 계획이라면 <b>10년을 채운 뒤</b> 바꾸실지, 만기·해지 시점과 함께 비교해 보세요.</li>
<li>기본보험료를 크게 늘리거나 <b>추가납입</b>이 많으면 월 150만 원 한도·균등 요건을 다시 확인하세요.</li>
<li>보험회사에서 <b>최초납입일·계약변경 이력</b>을 확인서로 받아 두세요.</li>
</ul>

<h2>5. 챙겨 두실 것</h2>
<ul class="check">
<li>☐ 보험증권·계약 내용 확인서</li>
<li>☐ 최초 납입일·납입 내역</li>
<li>☐ 계약자·수익자 변경 이력</li>
<li>☐ 다른 저축성보험 가입 내역(한도 합산)</li>
</ul>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>보험계약 확인서</td><td>10년·납입 요건</td></tr>
<tr><td>해지환급금 예시표</td><td>보험차익 규모</td></tr>
<tr><td>금융소득 내역</td><td>종합과세 여부</td></tr>
</table></div>
""" + _CTA

BASIS = '2027.01.01 현행 법령 기준'
def HD(): return '<div class="ver">2027 Ver.</div><div class="brand"><img src="mark.png">세무법인 인성</div>'
def FT(n, basis=True, law=''): return (f'<div class="basis">{law + " · " if law else ""}{BASIS}</div>' if basis else '') + f'<div class="pg">{n} / 7</div>'

CARDS = [
f"""<div class="c bg-night">{HD()}
<div class="bokeh" style="left:90px;top:220px;width:120px;height:120px;background:#ffe3b0;opacity:.3"></div>
<div class="bokeh" style="left:860px;top:260px;width:90px;height:90px;background:#d9f2c4;opacity:.25"></div>
<div class="cv-glow"></div>
<img class="ch" src="ch/wow-piggy.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">저축성보험 계약자를 바꾸면</div><div class="t">비과세 10년<br>다시 시작돼요</div><div class="series">종합소득세 절세 series {SERIES}편</div></div>
{FT(1, False)}</div>""",
f"""<div class="c dk bg-cream">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#8a5a12">고객님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:840px"><div class="who">윤○○ 님</div><div class="say">8년 넣은 저축보험을<br>아들 명의로 바꾸면<br><span class="mk">2년 뒤 비과세 되나요?</span></div></div>
<div class="bub r" style="right:60px;top:690px;width:680px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">바꾼 날부터<br><span class="hl">10년을 다시 세요</span></div></div>
<img class="ch" src="ch/smile-thumb.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#8a5a12">퀴즈로 확인 →</div>
{FT(2, False)}</div>""",
f"""<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:56px;font-weight:900;line-height:1.3;letter-spacing:-2px">계약자를 자녀로<br>바꿔도 10년 기간은<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">그대로</span> 이어진다?</div>
<div class="ox x" style="left:60px;top:640px"></div>
<img class="ch" src="ch/wink-none.svg" style="left:470px;top:620px;width:460px">
<div class="note" style="top:1020px">정답은 <b class="hl" style="font-weight:900">X</b>! 바꾼 날이<br><b style="font-weight:900">새 최초납입일</b>이에요</div>
{FT(3, True, '소득세법 시행령 제25조⑥1호')}</div>""",
f"""<div class="c bg-navy">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">이럴 때 다시 세요</div><div class="h1" style="margin-top:8px">최초납입일 변경</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#e0463c">①</div><div class="tx">계약자 명의 변경<br>(사망 변경은 제외)</div></div>
 <div class="row"><div class="ic" style="background:#e08a1e">②</div><div class="tx">보장성 → 저축성<br>보험으로 변경</div></div>
 <div class="row"><div class="ic" style="background:#3a6fd8">③</div><div class="tx">기본보험료 1배 넘게<br><span style="color:#2456b3">증액한 경우</span></div></div>
</div>
{FT(4, True, '소득세법 시행령 제25조⑥')}</div>""",
f"""<div class="c bg-forest">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="font-size:34px;color:#fff3b0">저축성보험 비과세</div><div class="h1" style="margin-top:8px">숫자로 기억</div></div>
<div class="tiles" style="top:390px">
 <div class="tile t-blue"><div class="who">유지 기간</div><div class="amt">10년</div></div>
 <div class="tile t-green"><div class="who">일시납 한도</div><div class="amt">1억</div></div>
 <div class="tile t-orange"><div class="who">월적립 한도</div><div class="amt">150만</div></div>
 <div class="tile t-violet"><div class="who">월적립 납입</div><div class="amt">5년</div></div>
</div>
<div class="abs" style="left:60px;right:60px;top:1060px;font-size:32px;font-weight:800;color:#fff">한도는 계약자 1명당 모든 보험 합계</div>
{FT(5, True, '소득세법 제16조①9호, 시행령 제25조③')}</div>""",
f"""<div class="c dk bg-sky">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#1b5fa8">1억 넣고 1억 3천 받는 예시</div><div class="h1" style="font-size:62px;margin-top:6px">비과세가 깨지면?</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>보험차익</small><b style="font-size:50px">3,000만</b></div><div class="op">×</div><div class="bx"><small>원천징수</small><b style="font-size:50px">15.4%</b></div></div>
<div class="total" style="top:610px"><small>지방소득세 포함</small><b>462만 원</b><span>10년 채웠다면 0원</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e">명의 변경 전에<br><b style="color:#e0463c">꼭 상의하세요!</b></div>
{FT(6, True, '소득세법 제129조')}</div>""",
CTA('보험 명의를 바꾸실 계획이라면,', '<span class="hl">10년 기간</span>부터 확인해요!', '2027.01.01').replace('2026 Ver.', '2027 Ver.'),
]
