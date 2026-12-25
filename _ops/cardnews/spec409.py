import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]
CTA = runpy.run_path(os.path.join(_D, 'cta.py'))['CTA']

NUM = 409
SERIES = '54'
SLUG = 'public-project-easement-surface-right-compensation-tax'
CAT = '종합소득세·양도소득세'
DATE = '2026-12-25'
TITLE = '내 땅 위로 송전선, 땅 밑으로 지하철이 지나간다면 — 공익사업 구분지상권·지역권 설정 보상금은 기타소득(60% 필요경비, 원천징수 8.8%), 한 해 기타소득금액 300만 원 이하는 분리과세 선택'
DESC = '소득세법 제21조제1항제9호에 따라 토지보상법 제4조의 공익사업과 관련해 지역권·지상권(지하 또는 공중에 설정된 권리 포함)을 설정하거나 대여해 받는 보상금은 기타소득이며 사업소득(부동산업)에서는 제외됩니다(제19조제1항제12호 단서). 받은 금액의 60%를 필요경비로 보고(시행령 제87조제1호의2), 기타소득금액의 20%를 원천징수하고 지방소득세 10%를 더 뗍니다(제129조제1항제6호라목, 지방세법 제103조의13). 한 해 기타소득금액이 300만 원 이하이면 분리과세를 선택할 수 있고(제14조제3항제8호가목), 건별 5만 원 이하는 과세하지 않습니다(제84조). 지상권 자체를 양도하면 양도소득입니다(제94조제1항제2호나목). 2026-12-25 현행 법령 기준.'
OGDESC = '소득세법 제14조③8호·제19조①12호·제21조①9호·제84조·제94조①2호·제129조①6호, 시행령 제87조1호의2, 지방세법 제103조의13'
TAGS = ['구분지상권', '지역권', '송전선로보상', '기타소득', '분리과세', '부산세무사']
ALTS = ['구분지상권·지역권 보상금 세금 (표지)', '구분지상권·지역권 보상금 세금 (상담 질문)', '구분지상권·지역권 보상금 세금 (숫자로 보기)', '구분지상권·지역권 보상금 세금 (O·X 퀴즈)', '구분지상권·지역권 보상금 세금 (계산 예시)', '구분지상권·지역권 보상금 세금 (소득 구분)', '구분지상권·지역권 보상금 세금 (상담 안내)']

BODY = """<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
내 땅 <b>위로 고압 송전선</b>이 지나가거나, 땅 <b>밑으로 지하철·도로 터널</b>이 뚫리면 사업자가 땅을 사 가는 대신 <b>구분지상권</b>이나 <b>지역권</b>을 설정하고 보상금을 줍니다. 땅 주인은 그대로인데 돈은 들어오니, 이 돈에 어떤 세금이 붙는지 궁금해하시는 분이 많습니다. 결론부터 말씀드리면 <b>양도소득세가 아니라 기타소득</b>이고, 받은 금액의 <b>60%를 경비로 빼 준 뒤</b> 세금을 매깁니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li>철도·도로·전기 같은 <b>공익사업</b>과 관련해 지역권·지상권(땅 <b>위 공중·지하</b>에 설정한 구분지상권 포함)을 설정하고 받는 보상금은 <b>기타소득</b>입니다.</li><li>받은 금액의 <b>60%가 필요경비</b>로 인정되어, 지급할 때 받은 금액의 약 <b>8.8%</b>(소득세 8% + 지방소득세 0.8%)를 떼고 줍니다.</li><li>한 해 <b>기타소득금액이 300만 원 이하</b>(보상금 750만 원 이하)면 원천징수로 끝낼 수 있고, 넘으면 다음 해 5월 <b>종합소득세 신고</b>에 합산합니다.</li></ol>
<div class="small" style="margin-top:8px">(소득세법 제14조제3항제8호, 제21조제1항제9호, 제129조제1항제6호, 시행령 제87조제1호의2 / 2026-12-25 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"한전에서 우리 밭 위로 송전선이 지나간다며 구분지상권을 설정하고 보상금 4천만 원을 준다고 합니다. 땅을 판 것도 아닌데 양도세를 내야 하나요?"</div>

<h2>1. 받는 돈의 성격에 따라 세금이 다릅니다</h2>
<div class="tbl"><table>
<tr><th>상황</th><th>소득 구분</th><th>근거</th></tr>
<tr><td><b>공익사업</b>(철도·도로·전기·가스·통신 등)과 관련해 지역권·지상권(공중·지하 구분지상권 포함)을 <b>설정·대여</b>하고 받는 보상금</td><td><b>기타소득</b></td><td>소득세법 제21조①9호, 제19조①12호 단서</td></tr>
<tr><td>공익사업과 <b>관계없이</b> 다른 사람에게 지상권 등을 설정·대여하고 받는 대가</td><td>사업소득(부동산업)</td><td>소득세법 제19조①12호</td></tr>
<tr><td>이미 가진 <b>지상권 자체를 양도</b>하고 받는 대가</td><td>양도소득</td><td>소득세법 제94조①2호나목</td></tr>
<tr><td>땅(소유권)을 공익사업에 <b>수용·매도</b>하고 받는 보상금</td><td>양도소득</td><td>소득세법 제94조①1호 (<a href="/column/83-expropriation-land-tax-reduction.html">칼럼 83</a>)</td></tr>
</table></div>
<p class="small">※ 공익사업은 「공익사업을 위한 토지 등의 취득 및 보상에 관한 법률」 제4조에 열거된 사업(국방·군사, 철도·도로·전기·전기통신·가스·수도 등, 그 사업에 필요한 전선로 등 부속시설)을 말합니다.</p>

<h2>2. 세금은 이렇게 계산합니다</h2>
<div class="tbl"><table>
<tr><th>단계</th><th>내용</th></tr>
<tr><td>① 기타소득금액</td><td>받은 금액 − 필요경비(받은 금액의 <b>60%</b>, 실제 경비가 더 크면 실제 경비) (시행령 제87조제1호의2)</td></tr>
<tr><td>② 원천징수</td><td>기타소득금액 × <b>20%</b> + 지방소득세(소득세의 10%) → 받은 금액의 <b>8.8%</b> (제129조①6호라목, 지방세법 제103조의13)</td></tr>
<tr><td>③ 과세 방법</td><td>한 해 기타소득금액 합계 <b>300만 원 이하</b>: 분리과세(원천징수로 끝) 또는 종합과세 중 선택 / <b>300만 원 초과</b>: 다음 해 5월 종합소득세 합산 신고 (제14조③8호가목)</td></tr>
<tr><td>④ 과세최저한</td><td>기타소득금액이 <b>건별 5만 원 이하</b>(받은 금액 12만 5천 원 이하)면 과세하지 않습니다 (제84조제3호)</td></tr>
</table></div>

<h2>3. 계산 예시 (가상 사례)</h2>
<p>송전선로 구분지상권 설정 보상금을 한 번에 받는 경우입니다.</p>
<div class="tbl"><table>
<tr><th>구분</th><th>보상금 700만 원</th><th>보상금 4,000만 원</th></tr>
<tr><td>필요경비(60%)</td><td>420만 원</td><td>2,400만 원</td></tr>
<tr><td>기타소득금액</td><td>280만 원</td><td>1,600만 원</td></tr>
<tr><td>원천징수(소득세 20% + 지방소득세)</td><td>61만 6천 원</td><td>352만 원</td></tr>
<tr><td>그다음</td><td><b>분리과세 선택 시 끝</b></td><td><b>5월 종합소득세 합산 신고</b></td></tr>
</table></div>
<p>보상금 4,000만 원을 받은 분이 5월에 합산 신고하면 다른 소득에 따라 결과가 달라집니다(다른 공제는 같다고 가정한 단순 계산).</p>
<div class="tbl"><table>
<tr><th>다른 소득의 과세표준</th><th>합산으로 늘어나는 세금(지방소득세 포함)</th><th>이미 뗀 세금</th><th>결과</th></tr>
<tr><td>2,000만 원</td><td>264만 원</td><td>352만 원</td><td><b>88만 원 환급</b></td></tr>
<tr><td>9,000만 원</td><td>616만 원</td><td>352만 원</td><td><b>264만 원 추가 납부</b></td></tr>
</table></div>
<p class="small">※ python으로 계산·검산한 가상 사례입니다(종합소득세 기본세율, 소득세법 제55조). 실제 세액은 소득공제·세액공제에 따라 달라집니다.</p>

<h2>4. 확인하실 점</h2>
<ul>
<li>보상금 지급처가 원천징수를 하므로 <b>원천징수영수증(지급명세)</b>을 꼭 받아 두세요. 5월 신고 때 이미 낸 세금으로 빠집니다.</li>
<li>한 해 기타소득금액이 300만 원 이하라도 다른 소득이 적어 세율이 낮다면 <b>종합과세를 선택해 일부 돌려받는 것</b>이 나을 수 있습니다.</li>
<li>같은 해에 강연료·원고료 같은 다른 기타소득이 있으면 <b>모두 더해</b> 300만 원을 판단합니다(<a href="/column/101-other-income-lecture-fee.html">칼럼 101</a>).</li>
<li>땅의 일부를 아예 <b>사 가는 것</b>(소유권 이전)이라면 기타소득이 아니라 양도소득세 대상이고, 수용 감면을 검토합니다.</li>
<li>기타소득금액이 늘면 다음 해 <b>건강보험료</b>(피부양자 자격 등)에 영향을 줄 수 있으니 미리 확인하세요.</li>
</ul>

<h2>5. 챙겨 두실 것</h2>
<ul class="check">
<li>☐ 구분지상권·지역권 <b>설정 계약서</b>와 보상금 산정 내역</li>
<li>☐ 사업 시행자(한전·지자체·공사 등)가 공익사업 시행자인지 확인</li>
<li>☐ 보상금 입금 내역과 <b>원천징수영수증</b></li>
<li>☐ 실제 경비가 60%보다 많다면 그 <b>증빙</b>(감정·측량 비용 등)</li>
</ul>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>설정 계약서·등기사항증명서</td><td>지역권·지상권 설정인지, 소유권 이전인지</td></tr>
<tr><td>보상금 지급 내역·원천징수영수증</td><td>기타소득금액·이미 낸 세금</td></tr>
<tr><td>다른 소득 자료</td><td>분리과세·종합과세 중 유리한 쪽</td></tr>
</table></div>
""" + _CTA

BASIS = '2026.12.25 현행 법령 기준'
def HD(): return '<div class="ver">2026 Ver.</div><div class="brand"><img src="mark.png">세무법인 인성</div>'
def FT(n, basis=True, law=''): return (f'<div class="basis">{law + " · " if law else ""}{BASIS}</div>' if basis else '') + f'<div class="pg">{n} / 7</div>'

CARDS = [
f"""<div class="c bg-night">{HD()}
<div class="bokeh" style="left:90px;top:220px;width:120px;height:120px;background:#ffe08a;opacity:.25"></div>
<div class="bokeh" style="left:860px;top:260px;width:90px;height:90px;background:#bfe3ff;opacity:.3"></div>
<div class="cv-glow"></div>
<img class="ch" src="ch/wow-doc.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">송전선·지하철 보상금</div><div class="t">양도세 아닌<br>기타소득!</div><div class="series">종합소득세 절세 series {SERIES}편</div></div>
{FT(1, False)}</div>""",
f"""<div class="c dk bg-cream">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#a0522d">고객님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:840px"><div class="who">정○○ 고객님</div><div class="say">밭 위로 송전선이 지나가<br>보상금 4천만 원을 받아요.<br><span class="mk">양도세 내나요?</span></div></div>
<div class="bub r" style="right:60px;top:690px;width:680px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">땅을 판 게 아니라<br><span class="hl">기타소득</span>입니다</div></div>
<img class="ch" src="ch/smile-thumb.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#a0522d">숫자로 보기 →</div>
{FT(2, False)}</div>""",
f"""<div class="c bg-forest">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">숫자 4개만 기억하세요</div><div class="h1" style="margin-top:8px">보상금 세금</div></div>
<div class="tiles" style="top:380px">
 <div class="tile t-green"><div class="who">필요경비 인정</div><div class="amt">60<small>%</small></div></div>
 <div class="tile t-blue"><div class="who">떼고 주는 세금</div><div class="amt">8.8<small>%</small></div></div>
 <div class="tile t-red"><div class="who">분리과세 선택</div><div class="amt" style="font-size:60px">300만<small>원</small></div></div>
 <div class="tile t-blue"><div class="who">과세 안 하는 금액</div><div class="amt" style="font-size:60px">5만<small>원</small></div></div>
</div>
<div class="abs" style="left:60px;right:60px;top:1060px;font-size:30px;font-weight:700;color:#fff">300만·5만 원은 기타소득금액(받은 돈의 40%) 기준</div>
{FT(3, True, '소득세법 제14조③8호·제84조·제129조, 시행령 제87조')}</div>""",
f"""<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:60px;font-weight:900;line-height:1.3;letter-spacing:-2px">보상금 700만 원,<br>꼭 5월에 종합소득세<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">신고해야 한다?</span></div>
<div class="ox x" style="left:60px;top:640px"></div>
<img class="ch" src="ch/wink-none.svg" style="left:470px;top:620px;width:460px">
<div class="note" style="top:1020px">정답은 <b class="hl" style="font-weight:900">X</b>! 기타소득금액 280만 원이라<br><b style="font-weight:900">분리과세 선택 시 원천징수로 끝</b></div>
{FT(4, True, '소득세법 제14조③8호가목')}</div>""",
f"""<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">보상금 4,000만 원 (가상)</div><div class="h1" style="font-size:62px;margin-top:6px">원천징수 계산</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>경비 60% 빼면</small><b style="font-size:54px">1,600만</b></div><div class="op">×</div><div class="bx"><small>소득세+지방</small><b style="color:#2fa36b;font-size:54px">22%</b></div></div>
<div class="total" style="top:610px"><small>떼고 주는 세금</small><b>352만 원</b><span>받은 금액의 8.8%</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e">300만 원 넘으니<br><b style="color:#e0463c">5월 합산 신고 → 환급 또는 추가</b></div>
{FT(5, True, '소득세법 제21조①9호·제129조①6호')}</div>""",
f"""<div class="c bg-sunset">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:34px">헷갈리기 쉬워요</div><div class="h1" style="margin-top:8px">받은 돈의 이름</div></div>
<div class="rows" style="top:390px">
 <div class="row"><div class="ic" style="background:#2fa36b">①</div><div class="tx">공익사업 권리 설정<br><span style="color:#1f8a57">기타소득</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">개인에게 지상권 대여<br><span style="color:#1b5fa8">사업소득(부동산업)</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">땅·지상권을 양도<br><span style="color:#c0392b">양도소득세</span></div></div>
</div>
<div class="abs" style="left:60px;right:60px;top:1060px;font-size:34px;font-weight:800;color:#fff">계약서와 원천징수영수증을 꼭 보관하세요!</div>
{FT(6, True, '소득세법 제19조①12호·제21조①9호·제94조①')}</div>""",
CTA('땅에 송전선·터널 보상금을 받으셨다면,', '<span class="hl">분리과세·환급</span> 확인!', '2026.12.25'),
]
