import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]
CTA = runpy.run_path(os.path.join(_D, 'cta.py'))['CTA']

NUM = 426
SLUG = 'prize-reward-money-tax-free-or-other-income'
CAT = '종합소득세'
DATE = '2027-01-01'
TITLE = '상금·포상금을 받으셨다면 — 탈세 제보 포상금·신고 보상금·나라에서 받은 상금은 세금이 없고, 공모전 상금은 80%를 빼고 기타소득입니다'
DESC = '「국세기본법」 제84조의2에 따른 포상금 등 신고·고발로 국가·지방자치단체에서 받는 포상금·보상금, 범죄 신고 보상금, 국가·지방자치단체에서 받는 상금과 부상은 비과세 기타소득입니다(소득세법 제12조제5호다목, 시행령 제18조①). 다수가 순위 경쟁하는 대회의 상금은 받은 금액의 80%를 필요경비로 빼고 20% 원천징수하며, 기타소득금액이 건별 5만 원 이하이면 과세하지 않습니다(시행령 제87조1호, 소득세법 제84조). 2027-01-01 현행 법령 기준.'
OGDESC = '소득세법 제12조제5호, 시행령 제18조·제87조, 소득세법 제21조·제84조·제129조'
TAGS = ['기타소득', '상금', '포상금', '공모전', '비과세', '탈세제보', '부산세무사']
ALTS = ['상금·포상금 세금 (표지)', '상금·포상금 세금 (상담 질문)', '비과세되는 상금·포상금 (목록)', '공모전 상금 세금 (계산 예시)', '상금 세금 O·X 퀴즈', '상금 종류별 세금 (숫자 타일)', '상금·포상금 세금 (상담 안내)']

BODY = """<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
새해에는 좋은 일로 <b>상금</b>이나 <b>포상금</b>을 받으시는 분도 계실 겁니다. 그런데 같은 "상금"이라도 <b>누가, 왜 주느냐</b>에 따라 세금이 전혀 없기도 하고, 20%를 떼기도 합니다. 헷갈리기 쉬운 부분을 정리해 드리겠습니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li><b>탈세 제보 포상금</b>(국세기본법 제84조의2) 등 법규 준수를 위해 신고·고발하고 <b>국가·지방자치단체에서 받는 포상금·보상금</b>, <b>범죄 신고 보상금</b>, <b>국가·지방자치단체가 주는 상금과 부상</b>은 <b>비과세</b>입니다.</li><li><b>공모전처럼 여러 사람이 순위를 겨루는 대회</b>의 상금은 받은 금액의 <b>80%를 필요경비</b>로 빼고 나머지에 <b>20% 원천징수</b>(지방소득세 별도)합니다.</li><li>기타소득금액이 <b>건별 5만 원 이하</b>이면 세금이 없고, 한 해 기타소득금액이 <b>300만 원 이하</b>이면 분리과세로 끝낼지 합산할지 고를 수 있습니다.</li></ol>
<div class="small" style="margin-top:8px">(소득세법 제12조제5호다목·제21조①1호·제84조·제129조, 시행령 제18조①·제87조1호 / 2027-01-01 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"작년에 탈세 제보를 해서 포상금을 받게 됐고, 민간 기업 사진 공모전에서도 500만 원 상금을 받았습니다. 둘 다 세금을 내야 하나요?"</div>

<h2>1. 세금이 없는 상금·포상금</h2>
<div class="tbl"><table>
<tr><th>구분</th><th>근거(소득세법 시행령 제18조①)</th></tr>
<tr><td><b>탈세 제보 포상금</b> 등 법규 준수·사회질서 유지를 위해 신고·고발하고 국가·지방자치단체에서 받는 포상금·보상금</td><td>11호</td></tr>
<tr><td>경찰청장·해양경찰청장이 정하는 바에 따른 <b>범죄 신고 보상금</b></td><td>12호</td></tr>
<tr><td>그 밖에 <b>국가 또는 지방자치단체</b>로부터 받는 상금과 부상(공무원이 공무 수행과 관련해 받는 상금·부상은 근로소득이라 제외)</td><td>13호</td></tr>
<tr><td>학술원상·예술원상, 노벨상 등 외국 정부·국제기관의 상, 대한민국 문화예술상, 대한민국 미술대전, 체육상, 과학전람회 수상 상금 등</td><td>1~7호</td></tr>
<tr><td>「상훈법」에 따른 훈장과 관련해 받는 부상</td><td>소득세법 제12조제5호다목</td></tr>
</table></div>
<p class="small">※ 탈세 제보 외에도 국세기본법 제84조의2는 체납자 은닉재산 신고, 신용카드 결제·현금영수증 발급 거부 신고, 명의 위장 사업자 신고 등에 포상금을 지급할 수 있도록 정하고 있습니다. 이런 포상금도 같은 11호에 해당합니다.</p>

<h2>2. 세금을 내는 상금 (가상 사례)</h2>
<p>민간 기업·단체가 주는 상금은 기타소득(소득세법 제21조①1호)입니다. 다만 <b>다수가 순위 경쟁하는 대회</b>의 입상 상금과 공익법인이 주무관청 승인을 받아 주는 상금은 <b>80%를 필요경비</b>로 인정합니다(시행령 제87조1호가목).</p>
<div class="tbl"><table>
<tr><th>구분</th><th>받은 금액</th><th>필요경비</th><th>기타소득금액</th><th>원천징수 소득세(20%)</th></tr>
<tr><td>민간 사진 공모전 입상 상금</td><td>500만 원</td><td>400만 원(80%)</td><td>100만 원</td><td><b>20만 원</b></td></tr>
<tr><td>순위 경쟁이 아닌 민간 시상 상금</td><td>100만 원</td><td>없음</td><td>100만 원</td><td><b>20만 원</b></td></tr>
<tr><td>작은 공모전 입상 상금</td><td>25만 원</td><td>20만 원(80%)</td><td>5만 원</td><td><b>0원</b>(건별 5만 원 이하)</td></tr>
</table></div>
<p>사연의 탈세 제보 포상금은 <b>비과세</b>, 공모전 상금 500만 원은 원천징수 <b>20만 원</b>(지방소득세 별도)입니다. 그해 다른 기타소득이 없다면 기타소득금액 100만 원이 300만 원 이하라서 <b>분리과세로 끝내거나</b>, 소득이 적어 세율이 낮은 분은 5월에 <b>합산해 일부를 돌려받는</b> 쪽을 고를 수 있습니다.</p>
<p class="small">※ python으로 계산·검산한 가상 사례입니다. 기타소득 원천징수세율 20%(소득세법 제129조①6호라목), 과세최저한(제84조3호), 분리과세기타소득 300만 원(제14조③8호가목). 복권 당첨금 등은 별도 규정을 적용합니다.</p>

<h2>3. 이런 점을 꼭 확인하세요</h2>
<ul>
<li>상금을 <b>누가 주는지</b>(국가·지자체인지, 민간인지)와 <b>어떤 대회</b>인지(순위 경쟁 여부)를 안내문에서 확인하세요.</li>
<li>회사에서 받는 포상금은 근로소득이 될 수 있습니다. 회사 표창 상금 중 정부 시책 추진 실적 표창 등 일정한 것만 1인당 15만 원 이내 비과세입니다(시행령 제18조①9호).</li>
<li>상금을 물건(부상)으로 받았다면 그 물건의 가액도 상금과 같이 봅니다.</li>
<li>강연료·원고료는 60% 필요경비로 별도 규정입니다(<a href="/column/101-other-income-lecture-fee.html">칼럼 101</a>).</li>
</ul>

<h2>4. 챙겨 두실 것</h2>
<ul class="check">
<li>☐ 포상금·상금 <b>지급 통지서</b>(지급 기관·근거 법령)</li>
<li>☐ 민간 상금의 <b>기타소득 원천징수영수증</b></li>
<li>☐ 그해 다른 기타소득(강연료·원고료 등) 합계 — 300만 원 기준 확인</li>
<li>☐ 5월 종합소득세 신고 때 분리과세·합산 비교</li>
</ul>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>지급 통지서·공모 요강</td><td>비과세 여부, 80% 필요경비 대상 여부</td></tr>
<tr><td>원천징수영수증</td><td>원천징수세액</td></tr>
<tr><td>그해 소득 자료</td><td>합산 시 환급 가능성</td></tr>
</table></div>
""" + _CTA

BASIS = '2027.01.01 현행 법령 기준'
def HD(): return '<div class="ver">2027 Ver.</div><div class="brand"><img src="mark.png">세무법인 인성</div>'
def FT(n, basis=True, law=''): return (f'<div class="basis">{law + " · " if law else ""}{BASIS}</div>' if basis else '') + f'<div class="pg">{n} / 7</div>'

CARDS = [
f"""<div class="c bg-orange">{HD()}
<div class="bokeh" style="left:90px;top:220px;width:120px;height:120px;background:#fff3b0;opacity:.3"></div>
<div class="bokeh" style="left:860px;top:260px;width:90px;height:90px;background:#ffe0e0;opacity:.3"></div>
<div class="cv-glow"></div>
<img class="ch" src="ch/wow-piggy.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">같은 상금, 세금은 달라요</div><div class="t">상금·포상금<br>세금 있나요?</div><div class="series">종합소득세 절세 series 58편</div></div>
{FT(1, False)}</div>""",
f"""<div class="c dk bg-cream">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#a0522d">고객님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:840px"><div class="who">이○○ 고객님</div><div class="say">탈세 제보 포상금이랑<br>공모전 상금 500만 원,<br><span class="mk">둘 다 세금 내나요?</span></div></div>
<div class="bub r" style="right:60px;top:690px;width:680px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">포상금은 <span class="hl">비과세</span>,<br>공모전은 20만 원!</div></div>
<img class="ch" src="ch/smile-thumb.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#a0522d">비과세 목록 →</div>
{FT(2, False)}</div>""",
f"""<div class="c bg-navy">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">세금 없어요</div><div class="h1" style="margin-top:8px">비과세 상금·포상금</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#2fa36b">①</div><div class="tx">탈세 제보·신고<br><span style="color:#1f8a57">포상금·보상금</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">범죄 신고<br><span style="color:#1b5fa8">보상금</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">국가·지자체가 주는<br><span style="color:#c0392b">상금과 부상</span></div></div>
</div>
{FT(3, True, '소득세법 시행령 제18조①11~13호')}</div>""",
f"""<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">민간 공모전 상금 500만 원 (가상)</div><div class="h1" style="font-size:62px;margin-top:6px">세금은?</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>상금</small><b style="font-size:54px">500만</b></div><div class="op">−</div><div class="bx"><small>필요경비 80%</small><b style="font-size:54px">400만</b></div></div>
<div class="total" style="top:610px"><small>원천징수 소득세(20%)</small><b>20만 원</b><span>기타소득금액 100만 원 × 20%</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e">300만 원 이하면<br><b style="color:#e0463c">분리과세 선택</b></div>
{FT(4, True, '소득세법 시행령 제87조1호, 소득세법 제129조')}</div>""",
f"""<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:60px;font-weight:900;line-height:1.3;letter-spacing:-2px">공모전 상금 25만 원,<br>5만 원은<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">세금으로 뗀다?</span></div>
<div class="ox x" style="left:60px;top:640px"></div>
<img class="ch" src="ch/wow-none.svg" style="left:470px;top:620px;width:460px">
<div class="note" style="top:1020px">정답은 <b class="hl" style="font-weight:900">X</b>! 기타소득금액 5만 원은<br><b style="font-weight:900">과세최저한이라 세금 0원</b></div>
{FT(5, True, '소득세법 제84조3호')}</div>""",
f"""<div class="c bg-sunset">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:34px">한눈에 보기</div><div class="h1" style="margin-top:8px">상금별 세금</div></div>
<div class="tiles" style="top:390px">
 <div class="tile t-green"><div class="who">탈세 제보 포상금</div><div class="amt" style="font-size:54px">0원</div></div>
 <div class="tile t-green"><div class="who">국가·지자체 상금</div><div class="amt" style="font-size:54px">0원</div></div>
 <div class="tile t-blue"><div class="who">공모전 500만 원</div><div class="amt" style="font-size:54px">20만</div></div>
 <div class="tile t-red"><div class="who">민간 시상 100만 원</div><div class="amt" style="font-size:54px">20만</div></div>
</div>
<div class="abs" style="left:60px;right:60px;top:1060px;font-size:32px;font-weight:800;color:#fff">지방소득세는 별도예요</div>
{FT(6, True, '소득세법 제12조5호·제21조①1호')}</div>""",
CTA('상금·포상금을 받으셨다면,', '<span class="hl">비과세</span>인지 확인!', '2027.01.01').replace('2026 Ver.', '2027 Ver.'),
]
