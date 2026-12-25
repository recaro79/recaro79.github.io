import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]
CTA = runpy.run_path(os.path.join(_D, 'cta.py'))['CTA']

NUM = 347
SLUG = 'treasury-stock-uneven-gift-tax-2027'
CAT = '증여세'
DATE = '2026-12-25'
TITLE = '회사가 자기주식을 특정 주주에게만 싸게 팔거나, 가족 주식만 비싸게 사 주면 — 2027년부터 증여세 규정이 명확해집니다(자기주식 처분은 증자, 취득은 감자 규정 준용, 취득은 대금지급일이 증여일)'
DESC = '2026년 12월 22일 공포된 개정 상속세 및 증여세법(법률 제22150호) 제39조③과 제39조의2②가 신설되어, 2027년 1월 1일 이후 법인이 보유한 자기주식등을 시가와 다른 가액으로 불균등하게 처분하면 증자에 따른 이익의 증여 규정을, 자기주식등을 시가와 다른 대가로 취득하면 감자에 따른 이익의 증여 규정을 준용합니다. 취득의 경우 증여일은 대금지급일. 이익 계산방법은 대통령령. 부칙 제4조·제5조. 2026-12-25 공포 법령 기준.'
OGDESC = '상속세 및 증여세법 제39조③·제39조의2②(2027.1.1. 시행), 법률 제22150호 부칙 제4조·제5조'
TAGS = ['자기주식', '증여세', '불균등증자', '불균등감자', '2027세법개정', '부산세무사']
ALTS = ['자기주식 증여세 2027 (표지)', '자기주식 증여세 2027 (상담 질문)', '자기주식 증여세 2027 (두 가지 경우)', '자기주식 증여세 2027 (O·X 퀴즈)', '자기주식 증여세 2027 (예시)', '자기주식 증여세 2027 (챙길 것)', '자기주식 증여세 2027 (상담 안내)']

BODY = """<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
지난 글(<a href="/column/346-treasury-stock-deemed-dividend-2027.html">칼럼 346</a>)에서 2027년부터 회사가 주주의 주식을 사들이면(자기주식 취득) 주주가 받는 차익을 <b>배당소득</b>으로 본다는 내용을 정리해 드렸습니다. 같은 날 공포된 <b>개정 상속세 및 증여세법</b>에는 자기주식과 관련된 <b>증여세 규정</b>도 새로 들어갔습니다. 회사가 자기주식을 <b>특정 주주에게만 시가보다 싸게(또는 비싸게) 팔거나</b>, <b>특정 주주의 주식만 시가와 다른 값에 사들여</b> 다른 주주(가족)에게 이익이 넘어가는 경우입니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li><b>자기주식 처분</b>(회사가 갖고 있던 자기주식을 파는 경우): 시가와 다른 가액으로 불균등하게 배정하면 <b>증자에 따른 이익의 증여</b> 규정(제39조)을 준용 — 2027년 이후 처분분부터.</li><li><b>자기주식 취득</b>(회사가 주주 주식을 사들이는 경우): 시가보다 낮거나 높은 대가로 일부 주주의 주식만 취득하면 <b>감자에 따른 이익의 증여</b> 규정(제39조의2)을 준용, <b>증여일은 대금지급일</b> — 2027년 이후 취득분부터.</li><li>이익을 얻은 사람이 <b>특수관계인</b>이어야 하는 경우가 많고, 이익 계산 방법·기준금액은 <b>시행령</b>으로 정합니다.</li></ol>
<div class="small" style="margin-top:8px">(상속세 및 증여세법 제39조③④·제39조의2②③, 법률 제22150호(2026. 12. 22. 공포) 부칙 제1조·제4조·제5조 / 2026-12-25 공포 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"회사가 가진 자기주식을 아들에게만 싸게 넘기면 안 되나요? 회사 거래니까 괜찮지 않을까요?"</div>

<h2>1. 자기주식 처분 — 증자 규정을 준용합니다</h2>
<div class="tbl"><table>
<tr><th>상황</th><th>이익을 얻은 것으로 보는 사람(준용되는 규정)</th></tr>
<tr><td>시가보다 <b>낮은</b> 가액으로 처분</td><td>미배정된 자기주식을 배정받은 사람, 주주가 아닌데 직접 배정받은 사람, 지분 비율보다 많이 배정받은 사람 등(제39조①1호)</td></tr>
<tr><td>시가보다 <b>높은</b> 가액으로 처분</td><td>비싸게 산 사람의 <b>특수관계인</b>인 다른 주주 등(제39조①2호)</td></tr>
</table></div>
<p class="small">※ 조문은 제39조①②의 "신주"를 "자기주식등"으로, "발행"을 "처분"으로, "신주인수권"을 "자기주식등을 배정받을 수 있는 권리"로, "실권주"를 "취득을 포기하여 미배정된 자기주식등"으로 바꾸어 읽도록 정했습니다(제39조③). 주권상장법인이 자본시장법상 <b>매출 방법</b>으로 처분하는 경우 등은 제외 규정이 함께 준용됩니다. 여기서 시가는 상증법 제60조·제63조에 따라 평가한 가액입니다.</p>

<h2>2. 자기주식 취득 — 감자 규정을 준용합니다</h2>
<div class="tbl"><table>
<tr><th>상황</th><th>이익을 얻은 것으로 보는 사람</th><th>증여일</th></tr>
<tr><td>시가보다 <b>낮은</b> 대가로 일부 주주의 주식을 취득</td><td>주식을 판 주주의 특수관계인에 해당하는 <b>대주주등</b></td><td rowspan="2">대금지급일</td></tr>
<tr><td>시가보다 <b>높은</b> 대가로 일부 주주의 주식을 취득</td><td>대주주등의 특수관계인으로서 <b>주식을 회사에 판 주주등</b></td></tr>
</table></div>
<p class="small">※ 이익이 시행령으로 정하는 기준금액 미만이면 과세하지 않습니다(제39조의2① 단서 준용). 이 글을 쓰는 2026년 12월 25일 현재 자기주식 관련 시행령 개정은 아직 공포되지 않았으므로, 구체적인 이익 계산 방법과 기준금액은 시행령 공포 후 확인하셔야 합니다.</p>

<h2>3. 예시로 보면 (가상 사례)</h2>
<p>아버지가 대주주인 비상장 회사가, 상증법상 1주 평가액(시가)이 10만 원인 자기주식 1만 주를 <b>아들에게만 1주 5만 원</b>에 판다고 가정해 보겠습니다.</p>
<div class="tbl"><table>
<tr><th>구분</th><th>금액</th></tr>
<tr><td>시가 기준 가액 (10만 원 × 1만 주)</td><td>10억 원</td></tr>
<tr><td>아들이 낸 대가 (5만 원 × 1만 주)</td><td>5억 원</td></tr>
<tr><td>시가와의 차이</td><td><b>5억 원</b> — 2027년 이후 처분이면 제39조③에 따라 증여 이익 계산의 대상</td></tr>
</table></div>
<p class="small">※ python으로 계산·검산한 가상 사례입니다. 실제 증여재산가액은 처분 전후 주식 평가액 등을 반영해 시행령으로 정하는 방법으로 계산하므로 차이 금액과 다를 수 있습니다. 같은 이익에 소득세·법인세가 부과되면 증여세는 부과하지 않는 규정(상증법 제4조의2③)도 있어, 거래 구조에 따라 어느 세금이 적용되는지 함께 따져 보아야 합니다.</p>

<h2>4. 챙겨 두실 것</h2>
<ul class="check">
<li>☐ 자기주식을 처분하거나 취득할 때 <b>모든 주주에게 지분 비율대로 균등한 조건</b>인지 먼저 확인하세요.</li>
<li>☐ 가격은 <b>상증법상 평가액(시가)</b>을 기준으로 정하고, 평가 근거를 남겨 두세요.</li>
<li>☐ 회사가 주주 주식을 사들이는 경우 주주에게는 <b>배당소득(칼럼 346)</b>, 회사에는 <b>처분손익 자본거래</b> 문제가 함께 생깁니다.</li>
<li>☐ 2026년 12월 31일까지의 거래는 이 개정 규정이 아닌 종전 규정으로 판단합니다.</li>
</ul>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>주주명부(특수관계 표시)</td><td>대주주·특수관계인 여부</td></tr>
<tr><td>최근 3년 재무제표</td><td>비상장주식 평가(시가)</td></tr>
<tr><td>자기주식 취득·처분 계획서</td><td>배정 비율·가격·대금지급일</td></tr>
</table></div>
""" + _CTA

BASIS = '2026.12.25 공포 법령 기준'
def HD(): return '<div class="ver">2026 Ver.</div><div class="brand"><img src="mark.png">세무법인 인성</div>'
def FT(n, basis=True, law=''): return (f'<div class="basis">{law + " · " if law else ""}{BASIS}</div>' if basis else '') + f'<div class="pg">{n} / 7</div>'

CARDS = [
f"""<div class="c bg-lilac">{HD()}
<div class="bokeh" style="left:90px;top:220px;width:120px;height:120px;background:#fff;opacity:.3"></div>
<div class="bokeh" style="left:860px;top:260px;width:90px;height:90px;background:#ffe0f0;opacity:.35"></div>
<div class="cv-glow"></div>
<img class="ch" src="ch/wow-magnify.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">자기주식을 가족에게만 싸게?</div><div class="t">2027년부터<br>증여세 규정 명확</div><div class="series">세법 개정 series 19편</div></div>
{FT(1, False)}</div>""",
f"""<div class="c dk bg-cream">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#a0522d">대표님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:840px"><div class="who">김○○ 대표님</div><div class="say">자기주식을<br>아들에게만 싸게,<br><span class="mk">괜찮을까요?</span></div></div>
<div class="bub r" style="right:60px;top:690px;width:680px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">2027년부터는<br><span class="hl">증여세</span> 대상이에요</div></div>
<img class="ch" src="ch/smile-doc.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#a0522d">두 가지 경우 →</div>
{FT(2, False)}</div>""",
f"""<div class="c bg-forest">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">2027.1.1. 이후</div><div class="h1" style="margin-top:8px">두 가지 경우</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#e0463c">①</div><div class="tx">자기주식 처분<br><span style="color:#c0392b">증자 규정 준용</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">자기주식 취득<br><span style="color:#1b5fa8">감자 규정 준용</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">③</div><div class="tx">취득 시 증여일<br><span style="color:#1f8a57">대금지급일</span></div></div>
</div>
{FT(3, True, '상증법 제39조③·제39조의2②')}</div>""",
f"""<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:60px;font-weight:900;line-height:1.3;letter-spacing:-2px">모든 주주에게<br>지분 비율대로 팔면<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">문제가 적다?</span></div>
<div class="ox o" style="left:60px;top:640px"></div>
<img class="ch" src="ch/smile-thumb.svg" style="left:470px;top:620px;width:460px">
<div class="note" style="top:1020px">정답은 <b class="hl" style="font-weight:900">O</b>! 문제는<br><b style="font-weight:900">불균등 배정</b>일 때예요.</div>
{FT(4, True, '상증법 제39조①③')}</div>""",
f"""<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">시가 10만 원 주식 1만 주 (가상)</div><div class="h1" style="font-size:62px;margin-top:6px">아들에게 5만 원에</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>시가 기준</small><b style="color:#2fa36b;font-size:58px">10억</b></div><div class="op">−</div><div class="bx"><small>낸 대가</small><b style="color:#ff5c8a;font-size:58px">5억</b></div></div>
<div class="total" style="top:610px"><small>시가와의 차이</small><b>5억 원</b><span>실제 계산은 시행령 방법</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e">가격은<br><b style="color:#e0463c">상증법 평가액 기준</b></div>
{FT(5, True, '상증법 제39조③')}</div>""",
f"""<div class="c bg-night">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:34px">거래 전에</div><div class="h1" style="margin-top:8px">이렇게 확인</div></div>
<div class="rows" style="top:390px">
 <div class="row"><div class="ic" style="background:#2fa36b">①</div><div class="tx">배정 방식<br><span style="color:#1f8a57">지분 비율대로 균등</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">가격<br><span style="color:#1b5fa8">평가 근거 보관</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">주주 소득세<br><span style="color:#c0392b">의제배당도 함께</span></div></div>
</div>
{FT(6, True, '상증법 제39조의2, 부칙 제4조·제5조')}</div>""",
CTA('자기주식 거래,', '<span class="hl">균등 조건</span>부터 확인!', '2026.12.25'),
]
