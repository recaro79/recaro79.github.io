import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]

NUM = 242
SLUG = 'first-home-acquisition-tax-relief'
CAT = '취득세'
DATE = '2026-12-04'
TITLE = '생애 처음 집을 사신다면 취득세 최대 200만 원(소형 빌라 등 300만 원) 감면 — 본인·배우자 무주택, 12억 원 이하, 2028년 12월 31일까지, 3년 안에 팔거나 임대하면 추징'
DESC = '본인과 배우자가 주택을 소유한 적이 없는 사람이 거주할 목적으로 취득당시가액 12억 원 이하 주택을 유상으로 사면 2028년 12월 31일까지 취득세를 200만 원까지 감면하고, 전용 60㎡ 이하·3억 원(수도권 6억 원) 이하 아파트 외 공동주택·도시형 생활주택 등과 인구감소지역 주택은 300만 원까지 감면합니다. 취득일부터 3년 안에 매각·증여하거나 임대 등 다른 용도로 쓰면 추징됩니다. 지방세특례제한법 제36조의3, 지방세법 제11조 기준. 2026-12-04 현행 법령 기준.'
OGDESC = '지방세특례제한법 제36조의3, 지방세법 제11조제1항제8호'
TAGS = ['생애최초', '취득세감면', '첫집', '신혼부부', '취득세', '부산세무사']
ALTS = ['생애최초 취득세 감면 (표지)', '생애최초 취득세 감면 (상담 질문)', '생애최초 취득세 감면 (요건)', '생애최초 취득세 감면 (O·X 퀴즈)', '생애최초 취득세 감면 (세금 계산)', '생애최초 취득세 감면 (감면 한도)', '생애최초 취득세 감면 (상담 안내)']

BODY = '''<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
첫 집 마련을 준비하시는 신혼부부·사회초년생분들께 꼭 챙기시라고 말씀드리는 혜택이 있습니다. 바로 <b>생애최초 주택 구입 취득세 감면</b>입니다. 요건이 맞으면 취득세를 <b>최대 200만 원</b>(소형 빌라 등은 <b>300만 원</b>)까지 줄여 줍니다. 다만 무주택 판단 범위와 사후 추징 요건이 있으니 계약 전에 꼭 확인하셔야 합니다. 오늘은 핵심만 쉽게 정리해 드리겠습니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li><b>본인과 배우자 모두</b> 주택을 가진 적이 없고, 거주할 목적으로 <b>12억 원 이하</b> 주택을 <b>사는(유상거래)</b> 경우 <b>2028년 12월 31일까지</b> 취득세를 감면합니다. 미성년자는 제외됩니다.</li><li>감면액은 <b>200만 원</b> 한도(세액이 200만 원 이하면 면제). 전용 60㎡ 이하·3억 원(수도권 6억 원) 이하 <b>아파트 외 공동주택·도시형 생활주택·다가구 호수</b>와 <b>인구감소지역</b> 주택은 <b>300만 원</b> 한도입니다.</li><li>취득일부터 <b>3년 안에</b> 팔거나 증여(배우자 지분 이전 제외)하거나 <b>임대 등 다른 용도</b>로 쓰면 감면세액을 추징합니다.</li></ol>
<div class="small" style="margin-top:8px">(지방세특례제한법 제36조의3, 지방세법 제11조제1항제8호 / 2026-12-04 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"결혼 전에 아내가 시골 집 지분을 상속받은 적이 있는데, 그래도 생애최초 감면이 되나요?"</div>

<h2>사례로 먼저 보겠습니다</h2>
<p>한○○ 님(가칭) 부부는 결혼 후 처음으로 부산의 <b>4억 원</b>짜리 아파트를 사서 들어가 살려고 합니다. 두 분 모두 집을 가진 적이 없습니다. 같은 부산에서 <b>2억 5천만 원</b>짜리 전용 59㎡ 빌라(아파트 아닌 공동주택)도 함께 비교하고 계십니다.</p>
<p class="small">※ 이해를 돕기 위해 구성한 가상 사례입니다.</p>

<h2>1. 감면 요건</h2>
<div class="tbl"><table>
<tr><th>요건</th><th>내용</th><th>근거</th></tr>
<tr><td>무주택</td><td>취득일 현재 <b>본인과 배우자</b>가 주택을 소유한 사실이 없을 것(본인은 대한민국 국민)</td><td>지특법 제36조의3제1항</td></tr>
<tr><td>목적·방법</td><td>본인이 <b>거주할 목적</b>, <b>유상거래</b>(부담부증여 제외), 미성년자 제외</td><td>같은 항</td></tr>
<tr><td>가격</td><td>취득당시가액 <b>12억 원 이하</b></td><td>같은 항</td></tr>
<tr><td>기한</td><td><b>2028년 12월 31일</b>까지 취득</td><td>같은 항</td></tr>
</table></div>
<p>예외적으로 <b>주택을 가진 적이 없는 것으로 보는 경우</b>도 있습니다. 상속받은 주택 공유지분을 모두 처분한 경우, 전용 20㎡ 이하 주택 1채만 가졌던 경우, 시가표준액 100만 원 이하 주택, 도시지역 밖 등의 오래된(20년 이상)·85㎡ 이하·상속 단독주택에 살다가 다른 지역으로 이주한 경우(감면 주택 취득 전 또는 취득 후 3개월 안에 처분) 등입니다(같은 조 제3항). 사례의 질문처럼 상속받은 지분을 <b>이미 모두 처분</b>했다면 무주택으로 봅니다.</p>

<h2>2. 감면 한도</h2>
<div class="tbl"><table>
<tr><th>주택</th><th>감면</th><th>근거</th></tr>
<tr><td>전용 60㎡ 이하·취득가 3억 원(수도권 6억 원) 이하의 아파트 외 공동주택, 도시형 생활주택, 다가구주택 호수 / 인구감소지역 주택</td><td>산출세액 <b>300만 원 이하 면제</b>, 초과 시 300만 원 공제</td><td>제1항제1호</td></tr>
<tr><td>그 밖의 주택(아파트 등)</td><td>산출세액 <b>200만 원 이하 면제</b>, 초과 시 200만 원 공제</td><td>제1항제2호</td></tr>
<tr><td>부부 공동 취득</td><td>두 사람 감면액 <b>합계</b>가 위 한도 이내</td><td>제2항</td></tr>
</table></div>

<h2>3. 한○○ 님 부부 사례</h2>
<div class="tbl"><table>
<tr><th>구분</th><th>4억 원 아파트</th><th>2.5억 원 빌라(59㎡)</th></tr>
<tr><td>취득세율(6억 원 이하)</td><td>1%</td><td>1%</td></tr>
<tr><td>산출 취득세</td><td>4,000,000</td><td>2,500,000</td></tr>
<tr><td>생애최초 감면</td><td>△2,000,000</td><td>△2,500,000(300만 원 이하 면제)</td></tr>
<tr><td>납부할 취득세</td><td><b>2,000,000</b></td><td><b>0</b></td></tr>
</table></div>
<p class="small">※ python으로 계산·검산했습니다. 취득세 본세만 계산했으며 지방교육세 등 함께 내는 세금과 감면 여부는 반영하지 않았습니다. 6억 원 초과 9억 원 이하 주택은 취득가액에 따라 1~3% 사이 세율이 적용됩니다(지방세법 제11조제1항제8호나목).</p>

<h2>4. 추징되는 경우</h2>
<p>감면을 받은 뒤 <b>취득일부터 3년 이내</b>에 해당 주택을 <b>매각·증여</b>(배우자에게 지분을 넘기는 경우는 제외)하거나 <b>임대 등 다른 용도</b>로 쓰면 감면받은 취득세를 다시 냅니다(같은 조 제4항). 기존 세입자가 있는 집을 사서 임대인 지위를 이어받은 경우에는 남은 임대기간(1년 이내)이 끝난 날부터 3년을 셉니다.</p>

<h2>5. 이렇게 점검하세요</h2>
<ul class="check">
<li>☐ 본인과 <b>배우자</b>의 과거 주택 소유 이력(상속 지분·분양권 포함 여부)을 확인했다.</li>
<li>☐ 취득가액이 <b>12억 원 이하</b>이고, 소형 공동주택(300만 원 한도) 요건에 해당하는지 확인했다.</li>
<li>☐ 취득세 신고 때 <b>감면 신청</b>을 함께 했다.</li>
<li>☐ 3년 안에 팔거나 세를 놓을 계획이 없는지 확인했다.</li>
</ul>
<p>첫 집은 대출·이사 일정까지 챙길 것이 많습니다. 계약 전에 감면 요건을 편하게 상담해 주세요. 상속·증여로 받는 집의 취득세는 <a href="/column/141-inheritance-acquisition-tax.html">칼럼 141</a>, <a href="/column/51-house-gift-acquisition-tax.html">칼럼 51</a>에서 다뤘습니다.</p>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>매매계약서</td><td>취득가액·잔금일</td></tr>
<tr><td>가족관계증명서·혼인관계증명서</td><td>배우자 확인</td></tr>
<tr><td>본인·배우자 주택 소유 이력(지방세 세목별 과세증명 등)</td><td>무주택 여부</td></tr>
<tr><td>건축물대장</td><td>전용면적·주택 종류</td></tr>
</table></div>
''' + _CTA

BASIS = '2026.12.04 현행 법령 기준'
def HD(): return '<div class="ver">2026 Ver.</div><div class="brand"><img src="mark.png">세무법인 인성</div>'
def FT(n, basis=True, law=''): return (f'<div class="basis">{law + " · " if law else ""}{BASIS}</div>' if basis else '') + f'<div class="pg">{n} / 7</div>'

_S217 = runpy.run_path(os.path.join(_D, 'spec217.py'))

CARDS = [
# 1 표지
f'''<div class="c bg-navy">{HD()}
<div class="bokeh" style="left:90px;top:220px;width:120px;height:120px;background:#ffe3b0;opacity:.3"></div>
<div class="bokeh" style="left:860px;top:260px;width:90px;height:90px;background:#9fe0ff;opacity:.35"></div>
<div class="cv-glow"></div>
<img class="ch" src="ch/wow-thumb.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">생애 처음 집을 사신다면</div><div class="t">취득세<br>200만~300만 원 감면</div><div class="series">부가세·기타 series 6편</div></div>
{FT(1, False)}</div>''',
# 2 대화
f'''<div class="c dk bg-sky">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#1b5fa8">신혼부부의 질문</div>
<div class="bub" style="left:60px;top:240px;width:820px"><div class="who">한○○ 님</div><div class="say">첫 집 4억 원,<br><span class="mk">취득세</span> 감면<br>되나요?</div></div>
<div class="bub r" style="right:60px;top:690px;width:660px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">부부 모두 무주택이면<br><span class="hl">200만 원</span> 감면!</div></div>
<img class="ch" src="ch/smile-doc.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#1b5fa8">요건 보기 →</div>
{FT(2, False)}</div>''',
# 3 목록
f'''<div class="c bg-forest">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">이 세 가지면 감면</div><div class="h1" style="margin-top:8px">감면 요건</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#3d8bff">①</div><div class="tx">본인 · 배우자<br><span style="color:#1b5fa8">주택 소유 이력 없음</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">②</div><div class="tx">12억 원 이하<br><span style="color:#1f8a57">거주 목적 매수</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">취득 기한<br><span style="color:#c0392b">2028년 12월 31일</span></div></div>
</div>
{FT(3, True, '지특법 제36조의3①')}</div>''',
# 4 OX
f'''<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:62px;font-weight:900;line-height:1.3;letter-spacing:-2px">감면받은 집을<br>2년 뒤 세놓고 이사해도<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">괜찮다?</span></div>
<div class="ox x" style="left:60px;top:600px"></div>
<img class="ch" src="ch/wow-none.svg" style="left:470px;top:580px;width:480px">
<div class="note" style="top:1000px">정답은 <b class="hl" style="font-weight:900">X</b>! 3년 안에 <b style="font-weight:900">임대 등 다른 용도</b>로<br>쓰면 감면세액을 추징해요.</div>
{FT(4, True, '지특법 제36조의3④')}</div>''',
# 5 계산
f'''<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">부산 아파트 4억 원 (가상 사례)</div><div class="h1" style="font-size:62px;margin-top:6px">취득세 계산</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>산출 취득세 1%</small><b style="color:#16213e">400만</b></div><div class="op">−</div><div class="bx"><small>생애최초</small><b style="color:#2fa36b">200만</b></div></div>
<div class="total" style="top:610px"><small>납부할 취득세</small><b>200만 원</b><span>2.5억 소형 빌라면 0원</span></div>
<img class="ch" src="ch/smile-piggy.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e"><b style="color:#e0463c">참고</b><br>· 취득세 본세만 계산<br>· 지방교육세 등 별도</div>
{FT(5, True, '지방세법 제11조, 지특법 제36조의3')}</div>''',
# 6 숫자 타일
f'''<div class="c bg-orange">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#fff3c4;font-size:34px">주택에 따라 다른</div><div class="h1" style="margin-top:8px">감면 한도</div></div>
<div class="rows" style="top:390px">
 <div class="row"><div class="ic" style="background:#2fa36b">300</div><div class="tx">소형 빌라·도시형 등<br><span style="color:#1f8a57">60㎡·3억 이하</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">300</div><div class="tx">인구감소지역<br><span style="color:#1b5fa8">주택</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">200</div><div class="tx">그 밖의 주택<br><span style="color:#c0392b">아파트 등</span></div></div>
</div>
{FT(6, True, '지특법 제36조의3①②')}</div>''',
# 7 상담 안내
_S217['CARDS'][6].replace('공익 출연 전에', '첫 집 계약 전에').replace('<span class="hl">기한</span> 확인!', '<span class="hl">감면</span> 확인!').replace('2026.11.27 현행', '2026.12.04 현행'),
]
