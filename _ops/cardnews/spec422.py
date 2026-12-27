import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]
CTA = runpy.run_path(os.path.join(_D, 'cta.py'))['CTA']

NUM = 422
SERIES = '36'
SLUG = 'ev-hybrid-excise-tax-relief-2027'
CAT = '개별소비세·기타(세법 개정)'
DATE = '2026-12-28'
TITLE = '[2027년 개정] 전기차 사실 계획이라면 — 개별소비세 감면 한도가 300만 원에서 2027년 200만 원·2028년 100만 원으로, 하이브리드차 감면(70만 원)은 2026년 반출분으로 끝, 기준은 계약일이 아니라 "공장에서 나간 날"'
DESC = '2026.12.22. 공포된 조세특례제한법(법률 제22152호) 제109조 개정으로 전기자동차 개별소비세 감면 한도가 2027년 제조장·보세구역 반출분 200만 원, 2028년 반출분 100만 원으로 줄고 적용기한이 2028.12.31.까지 연장되었습니다. 수소전기자동차는 400만 원에서 2027년 300만 원·2028년 150만 원입니다. 하이브리드자동차 감면(최대 70만 원)은 적용기한(2026.12.31. 반출분)이 연장되지 않았습니다. 2027.1.1. 전에 반출된 자동차는 종전 규정에 따릅니다(부칙 제66조). 승용차 개별소비세율 5%(탄력세율 3.5%, 차액 한도 100만 원)와 교육세 30%를 반영한 차값별 계산 예시를 python으로 검산했습니다. 2026-12-28 현행 법령 기준.'
OGDESC = '조특법 제109조(2027.1.1. 시행본 대조)·부칙 제66조, 개별소비세법 제1조·제8조, 시행령 제2조의2, 교육세법 제5조'
TAGS = ['전기차개별소비세', '하이브리드차', '수소차', '세법개정', '업무용승용차', '부산세무사']
ALTS = ['전기차·하이브리드차 개별소비세 감면 (표지)', '전기차 개별소비세 감면 (상담 질문)', '차종별 감면 한도 비교', '전기차 개별소비세 감면 (O·X 퀴즈)', '차값 8천만 원 전기차 계산 예시', '전기차 개별소비세 감면 (확인할 점)', '전기차 개별소비세 감면 (상담 안내)']

BODY = """<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
요즘 전기차나 하이브리드차로 바꾸시려는 고객분들이 많습니다. 차를 살 때 차값 안에는 <b>개별소비세</b>와 <b>교육세</b>가 들어 있는데, 친환경차는 그동안 이 개별소비세를 깎아 주었습니다. 그런데 <b>2026년 12월 22일 공포된 개정 조세특례제한법</b>으로 2027년부터 깎아 주는 한도가 줄고, 하이브리드차는 감면이 연장되지 않았습니다. 차를 바꾸실 계획이 있으시면 꼭 알아 두셔야 할 내용이라 쉽게 정리해 드립니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li><b>전기차</b> 개별소비세 감면 한도: 지금 <b>300만 원</b> → <b>2027년 반출분 200만 원</b> → <b>2028년 반출분 100만 원</b>, 2029년부터는 감면이 없습니다(2028.12.31. 반출분까지).</li><li><b>수소전기차</b>는 400만 원 → 2027년 <b>300만 원</b> → 2028년 <b>150만 원</b>입니다. <b>하이브리드차</b> 감면(최대 70만 원)은 연장되지 않아 <b>2026년 12월 31일 반출분</b>까지만 적용됩니다.</li><li>기준은 계약일·출고 대기 순번·등록일이 아니라 차가 <b>공장(제조장)이나 보세구역에서 반출된 날</b>입니다. 2026년에 계약해도 2027년에 반출되면 새 한도가 적용됩니다.</li></ol>
<div class="small" style="margin-top:8px">(조세특례제한법 제109조, 법률 제22152호 부칙 제1조·제66조 / 2026-12-28 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"12월에 전기차 계약했는데 차는 1월에 나온대요. 세금 혜택이 줄어드는 건가요?"</div>

<h2>1. 차종별 개별소비세 감면 한도</h2>
<div class="tbl"><table>
<tr><th>차종</th><th>2026년까지 반출</th><th>2027년 반출</th><th>2028년 반출</th><th>2029년 이후</th></tr>
<tr><td>전기자동차</td><td>최대 300만 원</td><td><b>최대 200만 원</b></td><td><b>최대 100만 원</b></td><td>감면 없음</td></tr>
<tr><td>수소전기자동차</td><td>최대 400만 원</td><td><b>최대 300만 원</b></td><td><b>최대 150만 원</b></td><td>감면 없음</td></tr>
<tr><td>하이브리드자동차</td><td>최대 70만 원</td><td colspan="3"><b>감면 없음</b>(적용기한 2026.12.31. 반출분 — 연장 안 됨)</td></tr>
</table></div>
<p class="small">※ 조세특례제한법 제109조제1항~제9항(2027.1.1. 시행본). 「환경친화적 자동차의 개발 및 보급 촉진에 관한 법률」에 따른 요건을 갖춘 차량만 해당합니다. 한도 안에서는 개별소비세액 전액을 감면합니다. 2027.1.1. 전에 제조장·보세구역에서 반출된 차는 종전 한도를 따릅니다(법률 제22152호 부칙 제66조).</p>

<h2>2. 차값 안의 세금은 이렇게 계산됩니다</h2>
<div class="tbl"><table>
<tr><th>항목</th><th>내용</th></tr>
<tr><td>개별소비세</td><td>승용차는 <b>공장 반출 가격</b>(개별소비세·부가가치세 제외)의 <b>5%</b>(개별소비세법 제1조제2항제3호·제8조). 현재 탄력세율 <b>3.5%</b>가 적용되며, 5%와 3.5%로 계산한 세액 차이는 <b>1대당 100만 원</b>까지만 인정됩니다(같은 법 시행령 제2조의2제1항제7호·제3항).</td></tr>
<tr><td>교육세</td><td>실제로 내야 할 개별소비세의 <b>30%</b>(교육세법 제5조제1항제2호). 개별소비세를 감면받으면 교육세도 그만큼 줄어듭니다.</td></tr>
<tr><td>감면 기준일</td><td>국내 생산차는 <b>제조장 반출일</b>, 수입차는 <b>보세구역 반출일</b>(조특법 제109조제5항 각 호)</td></tr>
</table></div>
<p class="small">※ 공장 반출 가격은 소비자가 내는 최종 차값보다 낮습니다(최종 차값에는 개별소비세·교육세·부가가치세 등이 더해짐). 아래 예시는 이해를 돕기 위한 가상 금액입니다.</p>

<h2>3. 계산 예시 (가상 사례, 개별소비세 + 교육세)</h2>
<div class="tbl"><table>
<tr><th>차량(공장 반출 가격)</th><th>감면 전 개별소비세</th><th>2026년 반출</th><th>2027년 반출</th><th>2028년 반출</th></tr>
<tr><td>전기차 5,000만 원</td><td>175만 원</td><td>0원</td><td>0원</td><td>97만 5천 원</td></tr>
<tr><td>전기차 6,000만 원</td><td>210만 원</td><td>0원</td><td>13만 원</td><td>143만 원</td></tr>
<tr><td>전기차 8,000만 원</td><td>300만 원</td><td>0원</td><td><b>130만 원</b></td><td><b>260만 원</b></td></tr>
<tr><td>수소전기차 7,000만 원</td><td>250만 원</td><td>0원</td><td>0원</td><td>130만 원</td></tr>
<tr><td>하이브리드차 4,000만 원</td><td>140만 원</td><td>91만 원</td><td><b>182만 원</b></td><td>182만 원</td></tr>
</table></div>
<p class="small">※ 내야 할 세금 = (개별소비세 − 감면 한도, 0원 미만은 0원) × 1.3(교육세 30% 포함). 예: 8,000만 원 전기차는 5% 400만 원과 3.5% 280만 원의 차이가 100만 원 한도를 넘어 개별소비세 300만 원 → 2027년 반출이면 200만 원 감면 후 100만 원 + 교육세 30만 원 = 130만 원. 부가가치세 영향은 넣지 않았습니다. python으로 검산한 가상 사례입니다.</p>

<h2>4. 확인하실 점</h2>
<ul>
<li><b>반출일이 기준</b>입니다. 계약을 12월에 하셨어도 차가 1월에 공장에서 나오면 2027년 한도가 적용됩니다. 판매처에 <b>"제조장(수입차는 보세구역) 반출 예정일"</b>을 확인해 보세요.</li>
<li>공장 반출 가격이 약 <b>5,714만 원 이하</b>인 전기차는 개별소비세가 200만 원을 넘지 않아 2027년에도 감면 전액을 받습니다(3.5% 기준, python 계산). 차이는 <b>비싼 차일수록</b> 큽니다.</li>
<li>하이브리드차는 2027년 반출분부터 감면이 없어 <b>4,000만 원짜리 기준 약 91만 원</b>(교육세 포함) 세금이 늘어납니다.</li>
<li>사업용으로 사시는 경우 업무용승용차 <b>감가상각비 한도</b>도 2027년부터 바뀝니다(전기·수소차 1,000만 원, <a href="/column/326-business-car-depreciation-limit-7m-2027.html">칼럼 326</a>). 승용차 부가세 매입세액 불공제는 <a href="/column/07-vat-passenger-car.html">칼럼 07</a>을 보세요.</li>
<li>보조금·취득세 감면 등 다른 지원은 별개 제도이니 해당 기관 안내를 함께 확인하세요.</li>
</ul>

<h2>5. 챙겨 두실 것</h2>
<ul class="check">
<li>☐ 계약서·판매처 안내로 <b>반출(출고) 예정일</b> 확인</li>
<li>☐ 차량이 친환경차 요건을 갖춘 모델인지 확인</li>
<li>☐ 업무용이면 업무전용자동차보험·운행기록부 준비</li>
</ul>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>차량 계약서·견적서</td><td>차값 구성(개별소비세·교육세), 반출 예정일</td></tr>
<tr><td>사업자등록증(업무용인 경우)</td><td>감가상각비 한도·부가세 처리</td></tr>
</table></div>
""" + _CTA

BASIS = '2026.12.28 현행 법령 기준'
def HD(): return '<div class="ver">2026 Ver.</div><div class="brand"><img src="mark.png">세무법인 인성</div>'
def FT(n, basis=True, law=''): return (f'<div class="basis">{law + " · " if law else ""}{BASIS}</div>' if basis else '') + f'<div class="pg">{n} / 7</div>'

CARDS = [
f"""<div class="c bg-night">{HD()}
<div class="bokeh" style="left:90px;top:220px;width:120px;height:120px;background:#8affc1;opacity:.25"></div>
<div class="bokeh" style="left:860px;top:260px;width:90px;height:90px;background:#bfe3ff;opacity:.3"></div>
<div class="cv-glow"></div>
<img class="ch" src="ch/wow-calc.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">2027년 전기차·하이브리드차</div><div class="t">개별소비세 감면<br>줄어듭니다</div><div class="series">세법 개정 series {SERIES}편</div></div>
{FT(1, False)}</div>""",
f"""<div class="c dk bg-cream">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#a0522d">고객님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:840px"><div class="who">윤○○ 고객님</div><div class="say">12월에 전기차 계약,<br>차는 1월에 나와요.<br><span class="mk">혜택이 줄어드나요?</span></div></div>
<div class="bub r" style="right:60px;top:690px;width:680px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">공장에서 나간 날이<br><span class="hl">기준이에요</span></div></div>
<img class="ch" src="ch/smile-doc.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#a0522d">한도 보기 →</div>
{FT(2, False)}</div>""",
f"""<div class="c bg-forest">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">개별소비세 감면 한도</div><div class="h1" style="margin-top:8px">반출 연도별</div></div>
<div class="tiles" style="top:380px">
 <div class="tile t-blue"><div class="who">전기차 2027</div><div class="amt" style="font-size:60px">200만<small>원</small></div></div>
 <div class="tile t-blue"><div class="who">전기차 2028</div><div class="amt" style="font-size:60px">100만<small>원</small></div></div>
 <div class="tile t-green"><div class="who">수소차 2027·28</div><div class="amt" style="font-size:52px">300·150만</div></div>
 <div class="tile t-red"><div class="who">하이브리드 2027</div><div class="amt" style="font-size:60px">0<small>원</small></div></div>
</div>
<div class="abs" style="left:60px;right:60px;top:1060px;font-size:30px;font-weight:700;color:#fff">지금: 전기 300만·수소 400만·하이브리드 70만 원</div>
{FT(3, True, '조특법 제109조')}</div>""",
f"""<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:60px;font-weight:900;line-height:1.3;letter-spacing:-2px">2026년 12월에 계약하면<br>차가 2027년에 나와도<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">300만 원 한도다?</span></div>
<div class="ox x" style="left:60px;top:640px"></div>
<img class="ch" src="ch/wink-none.svg" style="left:470px;top:620px;width:460px">
<div class="note" style="top:1020px">정답은 <b class="hl" style="font-weight:900">X</b>! 계약일이 아니라<br><b style="font-weight:900">공장·보세구역 반출일</b> 기준</div>
{FT(4, True, '조특법 제109조⑤, 부칙 제66조')}</div>""",
f"""<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">공장 반출가 8천만 원 전기차 (가상)</div><div class="h1" style="font-size:62px;margin-top:6px">개소세 + 교육세</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>2026년 반출</small><b style="font-size:54px">0원</b></div><div class="op">→</div><div class="bx"><small>2027년 반출</small><b style="color:#e0463c;font-size:54px">130만</b></div></div>
<div class="total" style="top:610px"><small>2028년 반출이면</small><b>260만 원</b><span>개소세 300만 원 − 감면 한도, × 1.3</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e">반출가 약 5,714만 원 이하는<br><b style="color:#2fa36b">2027년에도 세금 0원</b></div>
{FT(5, True, '개별소비세법 시행령 제2조의2, 교육세법 제5조')}</div>""",
f"""<div class="c bg-sunset">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:34px">알아 두세요</div><div class="h1" style="margin-top:8px">확인할 점</div></div>
<div class="rows" style="top:390px">
 <div class="row"><div class="ic" style="background:#3d8bff">①</div><div class="tx">판매처에<br><span style="color:#1b5fa8">반출 예정일 확인</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">②</div><div class="tx">하이브리드차<br><span style="color:#1f8a57">2027년 감면 없음</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">전기차 감면은<br><span style="color:#c0392b">2028년 반출분까지</span></div></div>
</div>
<div class="abs" style="left:60px;right:60px;top:1060px;font-size:34px;font-weight:800;color:#fff">업무용이면 감가상각 한도도 함께!</div>
{FT(6, True, '조특법 제109조③⑥⑨')}</div>""",
CTA('차 바꾸실 계획이 있으시다면,', '<span class="hl">반출일</span>부터 확인!', '2026.12.28'),
]
