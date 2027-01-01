import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]
CTA = runpy.run_path(os.path.join(_D, 'cta.py'))['CTA']

NUM = 448
SLUG = 'financial-asset-inheritance-deduction-scope-cases'
CAT = '상속세'
DATE = '2027-01-01'
TITLE = '금융재산 상속공제, 이것도 될까요? — 은행·보험사가 취급하는 예금·보험금은 대상, 교직원공제회 예치금은 대상 아님, 미리 증여해 상속세에 더해진 예금·회사가 사망 후 준 퇴직금도 제외'
DESC = '금융재산 상속공제는 상속개시일 현재 상속재산가액에 포함된 금융회사등이 취급하는 예금·적금·보험금·공제금·주식·채권 등에서 금융채무를 뺀 순금융재산의 20%(2천만 원 이하 전액, 최소 2천만 원, 최대 2억 원)를 공제합니다(상속세 및 증여세법 제22조, 시행령 제19조). 금융기관이 취급하는 보험금은 대상이고(재산세과-843), 한국교직원공제회 예치금은 대상이 아니며(재산세과-357), 상속세 과세가액에 가산하는 사전증여 금융재산과 상속개시 후 지급받은 퇴직금은 제외됩니다(재삼46014-1609). 2027-01-01 현행 법령 기준.'
OGDESC = '상속세 및 증여세법 제22조, 시행령 제19조, 국세청 재산세과-843·357·2098, 재삼46014-1609'
TAGS = ['상속세', '금융재산상속공제', '교직원공제회', '보험금', '상속공제', '부산세무사']
ALTS = ['금융재산 상속공제 대상 (표지)', '금융재산 상속공제 (상담 질문)', '공제 대상 판단 (목록)', '교직원공제회 예치금 O·X 퀴즈', '재산별 공제 대상 (숫자 타일)', '금융재산 상속공제 계산 예시', '금융재산 상속공제 (상담 안내)']

BODY = """<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
부모님이 예금·보험·주식 같은 <b>금융재산</b>을 남기시면 상속세에서 <b>최대 2억 원</b>을 더 빼 주는 금융재산 상속공제가 있습니다(기본 내용은 <a href="/column/17-financial-asset-deduction.html">칼럼 17</a>). 그런데 상담을 하다 보면 "공제회 예치금도 되나요?", "사망보험금은요?", "퇴직금은요?" 하는 질문이 꼭 나옵니다. 국세청 해석으로 하나씩 정리해 드립니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li>공제 대상은 <b>상속개시일 현재 상속재산에 포함된</b> 것으로서 <b>금융회사등이 취급하는</b> 예금·적금·보험금·공제금·주식·채권 등입니다(상증법 제22조, 시행령 제19조①).</li><li>금융기관이 취급하는 <b>보험금</b>은 대상입니다(재산세과-843). 반면 <b>한국교직원공제회 예치금</b>은 대상이 아니라는 해석이 있습니다(재산세과-357).</li><li><b>미리 증여해</b> 상속세에 다시 더해진 금융재산과 <b>사망 후 회사가 준 퇴직금</b>은 공제 대상이 아닙니다(재삼46014-1609).</li></ol>
<div class="small" style="margin-top:8px">(상속세 및 증여세법 제22조, 시행령 제19조 / 2027-01-01 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"아버지가 교사로 퇴직하시면서 교직원공제회에 2억 원을 맡겨 두셨고, 은행 예금 3억 원, 보험사에서 나온 사망보험금 1억 원이 있습니다. 전부 금융재산 상속공제가 되나요?"</div>

<h2>1. 법은 이렇게 정하고 있습니다</h2>
<div class="tbl"><table>
<tr><th>조문</th><th>내용</th></tr>
<tr><td>상증법 제22조①</td><td>상속개시일 현재 상속재산가액 중 금융재산에서 금융채무를 뺀 <b>순금융재산</b>이 2천만 원 이하면 전액, 2천만 원 초과면 <b>20%와 2천만 원 중 큰 금액</b>(한도 <b>2억 원</b>)</td></tr>
<tr><td>시행령 제19조①</td><td>금융재산 = <b>금융회사등이 취급하는</b> 예금·적금·부금·계금·출자금·신탁재산(금전신탁)·보험금·공제금·주식·채권·수익증권·출자지분·어음 등</td></tr>
<tr><td>상증법 제22조②</td><td><b>최대주주</b>가 보유한 주식과 신고기한까지 신고하지 않은 <b>타인 명의 금융재산</b>은 제외</td></tr>
</table></div>

<h2>2. 국세청은 이렇게 봅니다</h2>
<div class="tbl"><table>
<tr><th>해석</th><th>내용</th></tr>
<tr><td>재산세과-843<br>(2009.11.24.)</td><td>상속재산가액에 포함된, 금융실명법 제2조제1호의 금융기관이 취급하는 <b>보험금은 금융재산</b>에 해당</td></tr>
<tr><td>재산세과-357<br>(2011.7.25.)</td><td><b>한국교직원공제회 예치금</b>은 금융재산 상속공제 대상에 <b>해당하지 않음</b></td></tr>
<tr><td>재삼46014-1609<br>(1999.8.2.)</td><td>상속세 과세가액에 가산하는 <b>증여재산인 금융재산</b>과 <b>상속개시 후 지급받은 퇴직금</b>은 공제 불가. 피상속인 돈을 배우자 명의 예금에 넣은 것이 명의만 빌린 것인지 증여인지는 사실 조사로 판단하며, 증여로 확인되면 공제 불가</td></tr>
<tr><td>재산세과-2098<br>(2008.8.1.)</td><td>세무서장이 상속세를 <b>결정할 때 상속재산가액에 포함된</b> 금융재산에도 공제 적용 가능</td></tr>
<tr><td>서면-2022-상속증여-4001<br>(2022.9.29.)</td><td>개인퇴직연금에 관한 질의에, 상속재산 중 금융재산이 있으면 <b>원천에 관계없이</b> 공제한다는 기존 해석(서면-2021-상속증여-4084)을 참고하도록 회신</td></tr>
</table></div>
<p class="small">※ 해석은 질의 당시 사실관계를 전제로 한 것입니다. 맡긴 곳이 금융회사등에 해당하는지, 상속재산에 포함되는 재산인지를 개별적으로 확인해야 합니다.</p>

<h2>3. 가상 사례로 계산해 보면</h2>
<div class="tbl"><table>
<tr><th>재산</th><th>금액</th><th>금융재산 상속공제</th></tr>
<tr><td>은행 예금</td><td>3억 원</td><td>대상</td></tr>
<tr><td>보험사 사망보험금(피상속인이 보험료 부담)</td><td>1억 원</td><td>대상</td></tr>
<tr><td>교직원공제회 예치금</td><td>2억 원</td><td><b>대상 아님</b>(상속재산에는 포함)</td></tr>
<tr><td>은행 대출(금융채무)</td><td>△5천만 원</td><td>차감</td></tr>
</table></div>
<p>순금융재산은 3억 + 1억 − 5천만 = <b>3억 5천만 원</b>이고, 공제액은 그 20%인 <b>7,000만 원</b>입니다. 공제회 예치금까지 대상이라고 잘못 보고 계산하면 5억 5천만 원의 20%인 1억 1,000만 원이 되어 <b>4,000만 원</b>을 더 공제한 셈이 되므로, 신고 후 가산세 문제가 생길 수 있습니다.</p>
<p class="small">※ 가상 사례입니다. 공제회 예치금은 금융재산 상속공제만 안 될 뿐 <b>상속재산에는 포함</b>됩니다.</p>

<h2>4. 이런 점을 꼭 확인하세요</h2>
<ul>
<li>돌아가시기 전 10년 안에 자녀·배우자에게 <b>예금을 증여</b>하셨다면 상속세에 더해지지만 금융재산 상속공제는 받지 못합니다(<a href="/column/15-prior-gift-inheritance-addition.html">칼럼 15</a>).</li>
<li>사망보험금·퇴직금처럼 상속재산으로 보는 재산은 <a href="/column/44-deemed-inheritance-insurance-retirement.html">칼럼 44</a>를 참고하세요.</li>
<li>가족 명의 통장에 부모님 돈이 있다면 <b>신고기한 안에 신고</b>해야 금융재산 상속공제를 받을 여지가 있습니다(상증법 제22조②).</li>
<li>금융재산 상속공제는 <b>금융재산상속공제신고서</b>를 상속세 신고와 함께 제출합니다(시행령 제19조③).</li>
</ul>

<h2>5. 챙겨 두실 것</h2>
<ul class="check">
<li>☐ 사망일 기준 <b>금융기관별 잔액증명서</b>(예금·보험·증권)</li>
<li>☐ 공제회·조합 등 <b>기타 기관 예치금</b> 내역</li>
<li>☐ 금융기관 <b>대출 잔액</b> 증명</li>
<li>☐ 10년 안 <b>증여 신고 내역</b>과 가족 명의 계좌 입출금 내역</li>
</ul>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>안심상속 조회 결과</td><td>금융재산·채무 전체</td></tr>
<tr><td>보험계약 내역</td><td>계약자·보험료 부담자</td></tr>
<tr><td>공제회 예치 증명</td><td>공제 대상 여부</td></tr>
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
<div class="cv-txt"><div class="kick">금융재산 상속공제 최대 2억</div><div class="t">이것도<br>공제될까요?</div><div class="series">상속세 절세 series 27편</div></div>
{FT(1, False)}</div>""",
f"""<div class="c dk bg-cream">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#a0522d">고객님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:840px"><div class="who">윤○○ 고객님</div><div class="say">예금 3억, 보험금 1억,<br>교직원공제회 2억이 있어요.<br><span class="mk">전부 공제되나요?</span></div></div>
<div class="bub r" style="right:60px;top:690px;width:680px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">공제회 예치금은<br><span class="hl">대상이 아니에요</span></div></div>
<img class="ch" src="ch/smile-thumb.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#a0522d">판단 기준 →</div>
{FT(2, False)}</div>""",
f"""<div class="c bg-navy">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">금융재산 상속공제</div><div class="h1" style="margin-top:8px">대상 판단 기준</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#2fa36b">①</div><div class="tx">금융회사가 취급하는<br><span style="color:#1f8a57">예금·보험금·주식</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">사망일 현재<br><span style="color:#1b5fa8">상속재산에 포함</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">사전증여 합산분·퇴직금<br><span style="color:#c0392b">제외</span></div></div>
</div>
{FT(3, True, '상증법 제22조, 시행령 제19조①')}</div>""",
f"""<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:58px;font-weight:900;line-height:1.3;letter-spacing:-2px">한국교직원공제회<br>예치금도<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">금융재산 상속공제?</span></div>
<div class="ox x" style="left:60px;top:640px"></div>
<img class="ch" src="ch/wow-none.svg" style="left:470px;top:620px;width:460px">
<div class="note" style="top:1020px">정답은 <b class="hl" style="font-weight:900">X</b>! 상속재산엔 들어가지만<br><b style="font-weight:900">이 공제는 안 된다</b>는 해석이에요</div>
{FT(4, True, '국세청 재산세과-357')}</div>""",
f"""<div class="c bg-sunset">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:34px">재산별 한눈에</div><div class="h1" style="margin-top:8px">공제 대상일까?</div></div>
<div class="tiles" style="top:390px">
 <div class="tile t-green"><div class="who">은행 예금·주식</div><div class="amt" style="font-size:54px">O</div></div>
 <div class="tile t-green"><div class="who">보험사 보험금</div><div class="amt" style="font-size:54px">O</div></div>
 <div class="tile t-red"><div class="who">교직원공제회</div><div class="amt" style="font-size:54px">X</div></div>
 <div class="tile t-red"><div class="who">사망 후 퇴직금</div><div class="amt" style="font-size:54px">X</div></div>
</div>
<div class="abs" style="left:60px;right:60px;top:1060px;font-size:32px;font-weight:800;color:#fff">10년 안 증여해 더해진 예금도 X</div>
{FT(5, True, '국세청 재산세과-843·357, 재삼46014-1609')}</div>""",
f"""<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">예금 3억 + 보험금 1억 − 대출 5천 (가상)</div><div class="h1" style="font-size:62px;margin-top:6px">공제액은?</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>순금융재산</small><b style="font-size:54px">3.5억</b></div><div class="op">×</div><div class="bx"><small>공제율</small><b style="font-size:54px">20%</b></div></div>
<div class="total" style="top:610px"><small>금융재산 상속공제</small><b>7,000만 원</b><span>공제회 2억은 빼고 계산해요</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e">최대 한도는<br><b style="color:#e0463c">2억 원</b></div>
{FT(6, True, '상속세 및 증여세법 제22조①')}</div>""",
CTA('예금·보험을 남기셨다면,', '<span class="hl">공제 대상</span>부터 확인하세요!', '2027.01.01').replace('2026 Ver.', '2027 Ver.'),
]
