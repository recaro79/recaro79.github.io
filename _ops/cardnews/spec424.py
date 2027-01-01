import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]
CTA = runpy.run_path(os.path.join(_D, 'cta.py'))['CTA']

NUM = 424
SLUG = 'lawsuit-award-wages-interest-costs-consolation-income-tax'
CAT = '종합소득세'
DATE = '2027-01-01'
TITLE = '소송에서 이겨 돈을 받으셨다면 — 밀린 임금은 근로소득, 판결 지연이자는 기타소득, 돌려받은 소송비용은 세금 없음, 위자료는 성격에 따라 다릅니다'
DESC = '국세청은 법원 판결에 따라 받는 근로소득 등에 대한 지연이자 상당액은 기타소득이고, 승소자가 패소자로부터 받는 소송비용은 소득세 과세대상이 아니며, 합의로 받는 위자료는 사례금이면 기타소득, 정신적 피해 등의 손해에 대한 위자료면 과세하지 않는다고 회신했습니다(사전-2024-법규소득-0691, 2024.12.18.). 기타소득은 20% 원천징수되고, 기타소득금액이 300만 원 이하이면 분리과세를 선택할 수 있습니다(소득세법 제14조③8호, 제129조). 2027-01-01 현행 법령 기준.'
OGDESC = '국세청 사전-2024-법규소득-0691, 소득세법 제21조·제14조·제129조'
TAGS = ['종합소득세', '기타소득', '지연이자', '소송비용', '위자료', '임금소송', '부산세무사']
ALTS = ['소송 승소금 소득세 (표지)', '소송 승소금 소득세 (상담 질문)', '받은 돈 종류별 세금 (숫자 타일)', '소송비용 소득세 (O·X 퀴즈)', '지연이자 원천징수 (계산 예시)', '신고 때 챙길 것 (목록)', '소송 승소금 소득세 (상담 안내)']

BODY = """<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
회사를 상대로 밀린 임금 소송을 하셨거나, 손해배상 소송에서 이기셔서 돈을 받으시는 분들이 "이 돈에도 세금이 붙느냐"고 많이 물으십니다. 판결문이나 합의서 한 장에 적힌 돈이라도 <b>어떤 명목이냐에 따라 세금이 전혀 다릅니다.</b> 국세청 해석을 중심으로 쉽게 정리해 드리겠습니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li>판결로 받는 <b>밀린 임금</b>은 원래 성격대로 <b>근로소득</b>, 그 임금에 붙는 <b>지연이자</b>는 <b>기타소득</b>입니다(국세청 사전-2024-법규소득-0691).</li><li>이긴 쪽이 진 쪽에서 받는 <b>소송비용</b>은 <b>소득세 과세대상이 아닙니다</b>. <b>위자료</b>는 정신적 피해 등의 손해에 대한 것이면 과세하지 않지만, 실제로 <b>사례금</b>이면 기타소득입니다.</li><li>기타소득은 지급할 때 <b>20% 원천징수</b>(지방소득세 별도)되고, 한 해 기타소득금액이 <b>300만 원 이하</b>이면 분리과세로 끝낼지 5월 종합소득세에 합산할지 고를 수 있습니다.</li></ol>
<div class="small" style="margin-top:8px">(소득세법 제21조제1항·제14조제3항제8호·제129조제1항제6호 / 2027-01-01 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"정년 전 임금피크제로 깎인 월급을 돌려 달라는 소송에서 이겼습니다. 회사가 임금과 지연이자, 소송비용, 위자료를 한꺼번에 주겠다는데 세금은 어떻게 되나요?"</div>

<h2>1. 국세청은 이렇게 답했습니다</h2>
<p>위 사연과 비슷한 실제 질의(임금피크제 무효 판결 후 합의로 돈을 받은 경우)에 대해 국세청은 다음과 같이 회신했습니다(<b>사전-2024-법규소득-0691</b>, 법규과-3154, 2024.12.18.).</p>
<div class="tbl"><table>
<tr><th>받은 돈</th><th>세금</th></tr>
<tr><td>판결에 따른 근로소득 등에 대한 <b>지연이자</b> 상당액</td><td><b>기타소득</b></td></tr>
<tr><td>소송 결과에 따라 승소자가 패소자로부터 받는 <b>소송비용</b></td><td><b>소득세 과세대상 아님</b></td></tr>
<tr><td>합의에 따라 받는 <b>위자료</b></td><td>명칭과 관계없이 <b>사례금</b>(소득세법 제21조①17호)에 해당하면 <b>기타소득</b>, <b>정신적 피해 등의 손해에 대한 위자료</b>면 <b>과세하지 않음</b><br><span class="small">→ 약정 동기와 경위, 위자료의 성격, 지급사유와 조건을 종합해 사실판단</span></td></tr>
</table></div>
<p class="small">※ 밀린 임금 자체는 회사가 근로소득으로 원천징수한 사실관계를 전제로 한 질의였습니다. 교통사고 등으로 피해보상으로 받는 사망·상해보상이나 위자료도 소득세 과세대상이 아니라는 해석이 있습니다(서이46013-10659, 2001.12.3.).</p>

<h2>2. 지연이자는 얼마나 떼나요? (가상 사례)</h2>
<div class="tbl"><table>
<tr><th>구분</th><th>받은 금액</th><th>세금</th></tr>
<tr><td>밀린 임금</td><td>3,000만 원</td><td>근로소득으로 원천징수(연말정산·종합소득세에 포함)</td></tr>
<tr><td>판결 지연이자</td><td>400만 원</td><td>기타소득 20% 원천징수 = <b>80만 원</b>(지방소득세 별도)</td></tr>
<tr><td>소송비용</td><td>500만 원</td><td><b>세금 없음</b></td></tr>
<tr><td>위자료(정신적 피해 보상)</td><td>1,000만 원</td><td><b>세금 없음</b></td></tr>
</table></div>
<p>지연이자 400만 원은 필요경비가 따로 없어 <b>기타소득금액도 400만 원</b>입니다. 300만 원을 넘으므로 분리과세를 고를 수 없고, 다음 해 <b>5월 종합소득세 신고 때 다른 소득과 합산</b>해 신고하셔야 합니다. 이미 떼인 80만 원은 기납부세액으로 빠집니다.</p>
<p>만약 지연이자가 <b>250만 원</b>이었다면 원천징수 50만 원으로 끝내거나(분리과세), 다른 소득이 적어 세율이 낮은 분은 합산해 5월에 일부를 돌려받는 쪽을 고를 수 있습니다(<a href="/column/101-other-income-lecture-fee.html">칼럼 101</a>).</p>
<p class="small">※ python으로 계산·검산한 가상 사례입니다. 기타소득 원천징수세율 20%(소득세법 제129조①6호라목), 분리과세기타소득 300만 원 기준(제14조③8호가목), 건별 기타소득금액 5만 원 이하 과세최저한(제84조3호).</p>

<h2>3. 이런 점을 꼭 확인하세요</h2>
<ul>
<li><b>합의서·조정조서에 명목을 나눠 적으세요.</b> 한 덩어리 금액만 적으면 임금·이자·소송비용·위자료를 나누어 설명하기 어렵습니다.</li>
<li>위자료라는 이름만으로 비과세가 되지는 않습니다. 실제로 정신적 피해에 대한 배상인지, 분쟁을 끝내는 대가(사례금)인지는 <b>사실판단</b> 사항입니다.</li>
<li>부동산 계약이 깨져 받은 <b>위약금·배상금</b>은 또 다른 기타소득 규정이 적용됩니다(<a href="/column/142-contract-penalty-other-income.html">칼럼 142</a>).</li>
<li>밀린 임금이 근로소득으로 지급되면 <b>원천징수영수증</b>을 받아 두시고, 이미 연말정산이 끝난 해의 임금이라면 회사에 처리 방법을 확인하세요.</li>
</ul>

<h2>4. 챙겨 두실 것</h2>
<ul class="check">
<li>☐ <b>판결문</b>(주문의 원금·이자율·기간)과 <b>합의서·조정조서</b></li>
<li>☐ 회사가 발급한 <b>근로소득·기타소득 원천징수영수증</b></li>
<li>☐ 소송비용 확정 결정문이나 지급 내역</li>
<li>☐ 그해 다른 소득(근로·사업·연금) 자료 — 분리과세와 합산 중 유리한 쪽 비교용</li>
</ul>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>판결문·합의서</td><td>지급 명목별 금액</td></tr>
<tr><td>원천징수영수증</td><td>소득 구분과 원천징수세액</td></tr>
<tr><td>그해 소득 자료</td><td>5월 합산 신고 필요 여부</td></tr>
</table></div>
""" + _CTA

BASIS = '2027.01.01 현행 법령 기준'
def HD(): return '<div class="ver">2027 Ver.</div><div class="brand"><img src="mark.png">세무법인 인성</div>'
def FT(n, basis=True, law=''): return (f'<div class="basis">{law + " · " if law else ""}{BASIS}</div>' if basis else '') + f'<div class="pg">{n} / 7</div>'

CARDS = [
f"""<div class="c bg-forest">{HD()}
<div class="bokeh" style="left:90px;top:220px;width:120px;height:120px;background:#ffe3b0;opacity:.25"></div>
<div class="bokeh" style="left:860px;top:260px;width:90px;height:90px;background:#bfe3ff;opacity:.3"></div>
<div class="cv-glow"></div>
<img class="ch" src="ch/wink-doc.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">판결문 한 장, 세금은 제각각</div><div class="t">소송에서 이겨<br>받은 돈의 세금</div><div class="series">종합소득세 절세 series 57편</div></div>
{FT(1, False)}</div>""",
f"""<div class="c dk bg-cream">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#a0522d">고객님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:840px"><div class="who">박○○ 고객님</div><div class="say">임금 소송에서 이겨<br>임금·이자·소송비·위자료를<br><span class="mk">받는데 세금은요?</span></div></div>
<div class="bub r" style="right:60px;top:690px;width:680px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">돈의 <span class="hl">명목별로</span><br>세금이 달라요</div></div>
<img class="ch" src="ch/smile-thumb.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#a0522d">한눈에 →</div>
{FT(2, False)}</div>""",
f"""<div class="c bg-navy">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">받은 돈별</div><div class="h1" style="margin-top:8px">세금 구분</div></div>
<div class="tiles" style="top:390px">
 <div class="tile t-blue"><div class="who">밀린 임금</div><div class="amt" style="font-size:54px">근로소득</div></div>
 <div class="tile t-red"><div class="who">지연이자</div><div class="amt" style="font-size:54px">기타소득</div></div>
 <div class="tile t-green"><div class="who">소송비용</div><div class="amt" style="font-size:54px">세금 없음</div></div>
 <div class="tile t-green"><div class="who">정신적 피해 위자료</div><div class="amt" style="font-size:54px">세금 없음</div></div>
</div>
<div class="abs" style="left:60px;right:60px;top:1060px;font-size:32px;font-weight:700;color:#fff">사례금 성격 위자료는 기타소득</div>
{FT(3, True, '국세청 사전-2024-법규소득-0691')}</div>""",
f"""<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:60px;font-weight:900;line-height:1.3;letter-spacing:-2px">진 쪽에서 받은<br>소송비용도<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">소득세를 낸다?</span></div>
<div class="ox x" style="left:60px;top:640px"></div>
<img class="ch" src="ch/wow-none.svg" style="left:470px;top:620px;width:460px">
<div class="note" style="top:1020px">정답은 <b class="hl" style="font-weight:900">X</b>! 승소자가 받는 소송비용은<br><b style="font-weight:900">과세대상이 아니에요.</b></div>
{FT(4, True, '국세청 사전-2024-법규소득-0691')}</div>""",
f"""<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">판결 지연이자 400만 원 (가상)</div><div class="h1" style="font-size:62px;margin-top:6px">얼마 떼나요?</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>지연이자</small><b style="font-size:54px">400만</b></div><div class="op">×</div><div class="bx"><small>원천징수</small><b style="font-size:54px">20%</b></div></div>
<div class="total" style="top:610px"><small>원천징수 소득세</small><b>80만 원</b><span>300만 원 넘으면 5월 합산 신고</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e">300만 원 이하면<br><b style="color:#e0463c">분리과세 선택 가능</b></div>
{FT(5, True, '소득세법 제14조③8호, 제129조①6호')}</div>""",
f"""<div class="c bg-sunset">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:34px">돈 받기 전에</div><div class="h1" style="margin-top:8px">챙기실 것</div></div>
<div class="rows" style="top:390px">
 <div class="row"><div class="ic" style="background:#3d8bff">①</div><div class="tx">합의서에<br><span style="color:#1b5fa8">명목별 금액 기재</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">②</div><div class="tx">원천징수영수증<br><span style="color:#1f8a57">근로·기타소득</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">다음 해 5월<br><span style="color:#c0392b">합산 신고 확인</span></div></div>
</div>
<div class="abs" style="left:60px;right:60px;top:1060px;font-size:34px;font-weight:800;color:#fff">위자료 이름만으론 비과세 아님!</div>
{FT(6, True, '소득세법 제21조①17호')}</div>""",
CTA('소송에서 받은 돈,', '<span class="hl">명목별로</span> 나눠 보세요!', '2027.01.01').replace('2026 Ver.', '2027 Ver.'),
]
