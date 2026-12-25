import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]
CTA = runpy.run_path(os.path.join(_D, 'cta.py'))['CTA']

NUM = 341
SLUG = 'low-pbr-listed-stock-valuation-2028'
CAT = '상속세·증여세'
DATE = '2026-12-25'
TITLE = '2028년부터 상장회사 대주주 주식을 상속·증여하시면 — 주가가 순자산가치의 80%보다 낮으면 주가 대신 비상장주식처럼 평가합니다, 예외(업종 내 PBR 상위 50%·밸류업·자본잠식)와 다시 신고하는 경우'
DESC = '2026년 12월 22일 공포된 개정 상속세 및 증여세법(법률 제22150호) 제63조④~⑥으로 2028년 1월 1일 이후 상속·증여분부터, 최대주주등으로서 대통령령으로 정하는 자의 상장주식을 거래소 시세 평균(앞뒤 2개월)으로 평가한 가액이 순자산가치의 80%보다 낮으면 비상장주식 평가 방법으로 평가합니다. 같은 업종 PBR 상위 50%(6반기 중 3반기 이상), 밸류업 공시·배당 확대 요건 충족, 자본잠식 등은 제외되며, 조세회피 목적이 없음을 증명하면 적용하지 않습니다. 신고 후 이 평가방법이 확정되면 상속세 6개월·증여세 3개월 안에 다시 신고합니다. 2026-12-25 공포 법령 기준.'
OGDESC = '상속세 및 증여세법 제63조④~⑥·제67조⑥·제68조③·제69조(2028.1.1. 시행), 법률 제22150호 부칙 제9~12조'
TAGS = ['상속세', '증여세', '상장주식평가', '최대주주', '2027세법개정', '부산세무사']
ALTS = ['상장주식 평가 특례 2028 (표지)', '상장주식 평가 특례 2028 (상담 질문)', '상장주식 평가 특례 2028 (요건)', '상장주식 평가 특례 2028 (O·X 퀴즈)', '상장주식 평가 특례 2028 (계산 예시)', '상장주식 평가 특례 2028 (챙길 것)', '상장주식 평가 특례 2028 (상담 안내)']

BODY = """<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
상장회사 주식은 상속·증여할 때 <b>평가기준일 앞뒤 2개월 종가 평균</b>으로 평가합니다(최대주주는 20% 할증, 비상장주식 평가는 <a href="/column/63-unlisted-stock-valuation.html">칼럼 63</a>). 그런데 회사 장부상 순자산은 많은데 주가가 낮은 회사(이른바 <b>저PBR</b> 회사)는 주가로 평가하면 세금이 적게 나옵니다. <b>2026년 12월 22일 공포된 개정 상속세 및 증여세법</b>으로 <b>2028년 1월 1일 이후 상속·증여분</b>부터 이런 경우 대주주 주식을 <b>비상장주식처럼</b> 평가하는 규정이 새로 생겼습니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li><b>대상</b>: 최대주주등으로서 대통령령으로 정하는 자의 <b>상장주식</b>, 주가(앞뒤 2개월 평균)로 평가한 가액이 <b>1주당 순자산가치 × 80%</b>보다 낮은 경우.</li><li><b>평가</b>: 주가 대신 <b>비상장주식 평가 방법</b>(순손익가치·순자산가치 가중평균)으로 평가하고, 최대주주 할증 20%도 적용됩니다(중소·중견기업 등 제외).</li><li><b>예외</b>: 같은 업종 PBR 상위 50%(6반기 중 3반기 이상), PBR 하위 25%가 아니면서 <b>밸류업 공시·배당 확대</b> 등 요건 충족, <b>자본잠식</b> 등, 또는 조세회피 목적이 없음을 증명한 경우.</li></ol>
<div class="small" style="margin-top:8px">(상속세 및 증여세법 제63조③~⑥·제67조⑥·제68조③·제69조(2028. 1. 1. 시행), 법률 제22150호(2026. 12. 22. 공포) 부칙 제1조제2호·제9조~제12조 / 2026-12-25 공포 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"아버지가 코스닥 회사 대주주이신데, 주가가 많이 빠졌을 때 증여하면 유리하다고 들었어요."</div>

<h2>1. 언제, 누구에게 적용되나요</h2>
<ul class="check">
<li>☐ <b>2028년 1월 1일 이후</b> 상속이 개시되거나 증여받는 경우부터 적용합니다(부칙 제9조). 2027년 말까지는 지금처럼 주가 평균으로 평가합니다.</li>
<li>☐ 상장주식을 가진 모든 분이 아니라 <b>최대주주등 중 대통령령으로 정하는 자</b>가 대상입니다(구체적인 범위는 시행령).</li>
<li>☐ 주가 평균이 <b>1주당 순자산가치의 80%</b> 이상이면 지금처럼 주가로 평가합니다.</li>
</ul>

<h2>2. 이런 주식은 빠집니다 (제63조④ 각 호)</h2>
<div class="tbl"><table>
<tr><th>구분</th><th>내용</th></tr>
<tr><td>① PBR이 높은 편</td><td>주가순자산비율(PBR)이 최근 6반기 중 3반기 이상 <b>같은 업종 안에서 상위 50%</b></td></tr>
<tr><td>② 주주환원 노력</td><td>6반기 모두 같은 업종 PBR <b>하위 25%가 아니면서</b> 밸류업 공시·배당 확대 등 대통령령 요건 충족</td></tr>
<tr><td>③ 경영 어려움</td><td>자본잠식 등 정상적인 사업 수행에 중대한 어려움이 있는 법인</td></tr>
<tr><td>④ 증명</td><td>납세의무자가 조세회피 목적이 없음을 증명한 경우</td></tr>
</table></div>
<p class="small">※ 일부 증여 의제·추정 과세(제4조①4~6호·②)에는 이 평가 특례를 적용하지 않습니다(제63조⑤, 대통령령으로 정하는 예외 있음). PBR 계산법·업종 구분·상장 기간이 짧은 경우 등은 시행령으로 정합니다.</p>

<h2>3. 계산 예시 (가상 사례)</h2>
<p>대주주(중소·중견기업 아님)가 상장주식 <b>100만 주</b>를 자녀에게 증여. 앞뒤 2개월 주가 평균 <b>1만 원</b>, 1주당 순자산가치 <b>2만 원</b>, 1주당 순손익가치 <b>1만 2천 원</b>이고 예외에 해당하지 않는다고 가정합니다.</p>
<div class="tbl"><table>
<tr><th>구분</th><th>계산</th><th>1주 평가액</th><th>100만 주 (할증 20% 포함)</th></tr>
<tr><td>지금(주가 평균)</td><td>1만 원 × 1.2</td><td>1만 2천 원</td><td>120억 원</td></tr>
<tr><td rowspan="2">2028년 이후</td><td>주가 1만 원 &lt; 순자산 2만 원 × 80% = 1만 6천 원 → 비상장 방식<br>(1.2만 × 3 + 2만 × 2) ÷ 5 = 1만 5,200원 → 하한 순자산 80%</td><td>1만 6천 원</td><td rowspan="2"><b>192억 원</b></td></tr>
<tr><td>할증 20%</td><td>1만 9,200원</td></tr>
</table></div>
<p class="small">※ python으로 계산·검산한 가상 사례입니다. 비상장주식 평가는 현행 시행령 제54조(순손익가치 3 : 순자산가치 2, 순자산가치 80% 하한)를 가정했으며, 개정 시행령에 따라 달라질 수 있습니다.</p>

<h2>4. 신고는 이렇게 달라집니다</h2>
<ul class="check">
<li>☐ 처음 신고한 뒤 이 평가방법이 적용되는 것으로 <b>확정</b>되면, 확정된 날이 속하는 달의 말일부터 상속세는 <b>6개월</b>, 증여세는 <b>3개월</b> 안에 <b>다시 신고</b>해야 합니다(제67조⑥·제68조③).</li>
<li>☐ 이 다시 하는 신고에는 <b>신고세액공제 3%</b>가 적용되지 않습니다(제69조).</li>
<li>☐ 상장회사 대주주 일가의 상속·증여 계획은 2027년 안에 미리 검토하시는 것이 좋습니다.</li>
</ul>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>주주명부·특수관계인 지분 현황</td><td>최대주주등 해당 여부</td></tr>
<tr><td>최근 3년 재무제표</td><td>순자산가치·순손익가치</td></tr>
<tr><td>밸류업 공시·배당 내역</td><td>예외 요건</td></tr>
</table></div>
""" + _CTA

BASIS = '2026.12.25 공포 법령 기준'
def HD(): return '<div class="ver">2026 Ver.</div><div class="brand"><img src="mark.png">세무법인 인성</div>'
def FT(n, basis=True, law=''): return (f'<div class="basis">{law + " · " if law else ""}{BASIS}</div>' if basis else '') + f'<div class="pg">{n} / 7</div>'

CARDS = [
f"""<div class="c bg-navy">{HD()}
<div class="bokeh" style="left:90px;top:220px;width:120px;height:120px;background:#b0d8ff;opacity:.3"></div>
<div class="bokeh" style="left:860px;top:260px;width:90px;height:90px;background:#ffe3b0;opacity:.3"></div>
<div class="cv-glow"></div>
<img class="ch" src="ch/wow-calc.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">2028년 상장주식 상속·증여</div><div class="t">주가가 너무 낮으면<br>비상장처럼 평가</div><div class="series">세법 개정 series 13편</div></div>
{FT(1, False)}</div>""",
f"""<div class="c dk bg-cream">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#a0522d">대주주 가족의 질문</div>
<div class="bub" style="left:60px;top:240px;width:840px"><div class="who">조○○ 님</div><div class="say">주가 빠졌을 때<br>증여하면<br><span class="mk">유리하죠?</span></div></div>
<div class="bub r" style="right:60px;top:690px;width:680px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">2028년부터는<br><span class="hl">순자산 80%</span> 확인</div></div>
<img class="ch" src="ch/smile-doc.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#a0522d">요건은? →</div>
{FT(2, False)}</div>""",
f"""<div class="c bg-forest">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">2028.1.1. 상속·증여분부터</div><div class="h1" style="margin-top:8px">이럴 때 적용</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#2fa36b">①</div><div class="tx">대상<br><span style="color:#1f8a57">최대주주등 상장주식</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">조건<br><span style="color:#1b5fa8">주가 &lt; 순자산 × 80%</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">평가<br><span style="color:#c0392b">비상장주식 방법</span></div></div>
</div>
{FT(3, True, '상증법 제63조④')}</div>""",
f"""<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:60px;font-weight:900;line-height:1.3;letter-spacing:-2px">PBR이 낮아도 업종 내<br>상위 50%면<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">주가로 평가?</span></div>
<div class="ox o" style="left:60px;top:640px"></div>
<img class="ch" src="ch/smile-thumb.svg" style="left:470px;top:620px;width:460px">
<div class="note" style="top:1020px">정답은 <b class="hl" style="font-weight:900">O</b>! 6반기 중 3반기 이상<br>업종 상위 50%면 <b style="font-weight:900">예외</b>예요.</div>
{FT(4, True, '상증법 제63조④1호')}</div>""",
f"""<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">대주주 100만 주 증여 (가상)</div><div class="h1" style="font-size:62px;margin-top:6px">평가액</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>지금 (주가)</small><b style="color:#2fa36b;font-size:58px">120억</b></div><div class="op">→</div><div class="bx"><small>2028년 이후</small><b style="color:#ff5c8a;font-size:58px">192억</b></div></div>
<div class="total" style="top:610px"><small>1주 평가</small><b>1만 → 1만 6천 원</b><span>순자산 2만 원 × 80% 하한, 할증 20%</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e">확정되면<br><b style="color:#e0463c">다시 신고</b>해야 해요</div>
{FT(5, True, '상증법 제63조, 시행령 제54조')}</div>""",
f"""<div class="c bg-night">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:34px">대주주라면</div><div class="h1" style="margin-top:8px">챙길 것</div></div>
<div class="rows" style="top:390px">
 <div class="row"><div class="ic" style="background:#2fa36b">①</div><div class="tx">PBR 확인<br><span style="color:#1f8a57">순자산 80% 미만?</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">예외 요건<br><span style="color:#1b5fa8">업종 순위·밸류업</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">재신고<br><span style="color:#c0392b">신고세액공제 없음</span></div></div>
</div>
{FT(6, True, '상증법 제67조⑥·제68조③·제69조')}</div>""",
CTA('대주주 주식 승계,', '<span class="hl">2027년</span>에 검토하세요!', '2026.12.25'),
]
