import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]

NUM = 231
SLUG = 'membership-right-transfer-long-term-deduction'
CAT = '양도소득세'
DATE = '2026-12-04'
TITLE = '재개발·재건축 조합원입주권을 파신다면 — 양도차익은 관리처분계획인가 전·후로 나눠 계산, 장기보유특별공제는 인가 전 몫에만, 조합원에게서 산 입주권은 공제 없음'
DESC = '원조합원이 조합원입주권을 양도하면 양도차익을 관리처분계획인가 전(권리가액 − 기존 주택 취득가액)과 인가 후(양도가액 − 권리가액 − 납부 청산금)로 나눠 계산하고, 장기보유특별공제는 인가 전 양도차익에만, 기존 주택 취득일부터 인가일까지의 보유기간으로 적용합니다. 다른 조합원에게서 산 입주권은 장기보유특별공제가 없습니다. 소득세법 제95조, 같은 법 시행령 제166조 기준. 2026-12-04 현행 법령 기준.'
OGDESC = '소득세법 제95조제2항, 같은 법 시행령 제166조제1항·제4항·제5항'
TAGS = ['조합원입주권', '재개발', '재건축', '장기보유특별공제', '양도소득세', '부산세무사']
ALTS = ['조합원입주권 양도세 (표지)', '조합원입주권 양도세 (상담 질문)', '조합원입주권 양도세 (양도차익 나누기)', '조합원입주권 양도세 (O·X 퀴즈)', '조합원입주권 양도세 (세금 계산)', '조합원입주권 양도세 (확인할 점)', '조합원입주권 양도세 (상담 안내)']

BODY = '''<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
부산에서도 재개발·재건축이 곳곳에서 진행되면서 <b>"입주 전에 입주권을 팔려는데 양도세가 얼마나 나올까요?"</b> 하는 상담이 많아졌습니다. 조합원입주권은 일반 주택과 계산 방법이 다릅니다. 양도차익을 <b>관리처분계획인가 전과 후로 나눠</b> 계산하고, <b>장기보유특별공제는 인가 전 몫에만</b> 적용되기 때문입니다. 오늘은 이 계산 구조를 쉽게 정리해 드리겠습니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li>원조합원이 입주권을 팔면 양도차익을 <b>① 인가 전</b>(권리가액 − 기존 주택 취득가액)과 <b>② 인가 후</b>(양도가액 − 권리가액 − 낸 청산금)로 나눕니다.</li><li><b>장기보유특별공제는 ①에만</b>, 기존 주택 취득일부터 <b>관리처분계획인가일까지</b>의 보유기간으로 적용합니다. ②에는 공제가 없습니다.</li><li>다른 조합원에게서 <b>사들인 입주권</b>(승계조합원)은 장기보유특별공제를 받을 수 없습니다.</li></ol>
<div class="small" style="margin-top:8px">(소득세법 제95조제2항, 같은 법 시행령 제166조 / 2026-12-04 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"12년 가지고 있던 집이 재개발돼서 입주권이 됐는데, 장기보유특별공제를 12년 치 다 받을 수 있나요?"</div>

<h2>사례로 먼저 보겠습니다</h2>
<p>정○○ 님(가칭)은 <b>2014년 3월</b> 부산의 낡은 주택을 <b>2억 원</b>에 사셨습니다. 이 지역이 재개발되어 <b>2022년 6월 관리처분계획인가</b>를 받았고, 관리처분계획상 기존 주택의 평가액(권리가액)은 <b>3억 5천만 원</b>, 새 아파트를 받으려고 낸 청산금(분담금)은 <b>1억 5천만 원</b>입니다. 정○○ 님은 이 입주권을 <b>2026년 12월 7억 원</b>에 파시려고 합니다. 다른 집이 한 채 더 있어 비과세 대상은 아닙니다.</p>
<p class="small">※ 이해를 돕기 위해 구성한 가상 사례입니다.</p>

<h2>1. 양도차익을 두 부분으로 나눕니다(청산금을 낸 경우)</h2>
<div class="tbl"><table>
<tr><th>구분</th><th>계산</th><th>장기보유특별공제</th></tr>
<tr><td>① 관리처분계획인가 <b>전</b> 양도차익</td><td>기존 주택·부수토지 평가액 − 취득가액 − 필요경비</td><td><b>적용</b>(취득일 ~ 인가일 보유기간)</td></tr>
<tr><td>② 관리처분계획인가 <b>후</b> 양도차익</td><td>양도가액 − (평가액 + 납부한 청산금) − 필요경비</td><td><b>없음</b></td></tr>
</table></div>
<p>여기서 <b>평가액</b>은 관리처분계획에서 정한 가격(변경되면 변경된 가격)입니다(시행령 제166조제4항). 기존 주택의 취득가액을 확인할 수 없으면 평가액에 기준시가 비율을 곱해 계산합니다(같은 조 제3항). 청산금을 <b>돌려받은</b> 경우에는 돌려받은 몫만큼 기존 주택을 판 것으로 보아 계산식이 달라집니다(같은 조 제1항제2호).</p>

<h2>2. 장기보유특별공제, 누가 얼마나 받나요</h2>
<div class="tbl"><table>
<tr><th>구분</th><th>내용</th><th>근거</th></tr>
<tr><td>원조합원(기존 주택 소유자)</td><td>인가 전 양도차익 × 보유기간별 공제율(3년 이상 6% ~ 15년 이상 30%)</td><td>법 제95조제2항 표 1</td></tr>
<tr><td>보유기간</td><td>기존 주택·부수토지 <b>취득일부터 관리처분계획인가일까지</b></td><td>시행령 제166조제5항제1호</td></tr>
<tr><td>승계조합원(입주권을 사신 분)</td><td>장기보유특별공제 <b>없음</b></td><td>법 제95조제2항</td></tr>
</table></div>
<p>정○○ 님은 집을 12년 넘게 가지고 계셨지만, 공제 기간은 <b>2014년 3월 ~ 2022년 6월(8년)</b>이라 공제율은 <b>16%</b>입니다. 입주권이 1세대1주택 비과세 특례 대상인지는 <a href="/column/58-redevelopment-membership-right.html">칼럼 58</a>에서 정리했습니다.</p>

<h2>3. 정○○ 님 사례 — 양도세 계산</h2>
<div class="tbl"><table>
<tr><th>구분</th><th>금액(원)</th></tr>
<tr><td>① 인가 전 양도차익(3.5억 − 2억)</td><td>150,000,000</td></tr>
<tr><td>② 인가 후 양도차익(7억 − 3.5억 − 1.5억)</td><td>200,000,000</td></tr>
<tr><td>장기보유특별공제(① × 16%)</td><td>△24,000,000</td></tr>
<tr><td>양도소득금액</td><td>326,000,000</td></tr>
<tr><td>양도소득기본공제</td><td>△2,500,000</td></tr>
<tr><td>과세표준</td><td>323,500,000</td></tr>
<tr><td>산출세액(× 40% − 2,594만 원)</td><td><b>103,460,000</b></td></tr>
</table></div>
<p>만약 전체 양도차익 3억 5천만 원에 16%를 적용할 수 있었다면 세금은 9,083만 원이었을 것입니다. 인가 후 몫에는 공제가 없어서 <b>1,263만 원</b>을 더 내는 셈입니다. 그래서 입주권 상태로 팔지, 준공 후 새 아파트로 팔지(이때는 계산 방법이 또 달라집니다, 시행령 제166조제2항)를 미리 비교해 보시는 것이 좋습니다.</p>
<p class="small">※ python으로 계산·검산했습니다. 필요경비는 없다고 가정했고, 지방소득세(산출세액의 10%)는 따로 내야 합니다. 보유기간 2년 이상으로 기본세율을 적용했습니다.</p>

<h2>4. 이렇게 점검하세요</h2>
<ul class="check">
<li>☐ 관리처분계획인가일과 <b>권리가액(평가액)</b>을 조합 서류로 확인했다.</li>
<li>☐ 청산금을 <b>낸 것</b>인지 <b>돌려받는 것</b>인지 확인했다.</li>
<li>☐ 기존 주택 <b>취득가액</b>과 취득 당시 계약서·취득세 영수증 등 필요경비 증빙을 챙겼다.</li>
<li>☐ 내가 <b>원조합원</b>인지, 입주권을 사들인 <b>승계조합원</b>인지 확인했다.</li>
<li>☐ 입주권 상태로 팔 때와 준공 후 팔 때 세금을 비교했다.</li>
</ul>
<p>입주권은 서류와 날짜가 세금을 좌우합니다. 매매계약 전에 조합 서류를 가지고 편하게 상담해 주세요.</p>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>관리처분계획(변경)인가 공고문, 조합원 권리가액 통지서</td><td>인가일·평가액</td></tr>
<tr><td>분양계약서, 청산금 납부 영수증</td><td>납부한 청산금</td></tr>
<tr><td>기존 주택 매매계약서·취득세 영수증</td><td>취득가액·필요경비</td></tr>
<tr><td>입주권 매매계약서</td><td>양도가액·잔금일</td></tr>
<tr><td>세대 주민등록표, 다른 주택 등기사항증명서</td><td>비과세 해당 여부</td></tr>
</table></div>
''' + _CTA

BASIS = '2026.12.04 현행 법령 기준'
def HD(): return '<div class="ver">2026 Ver.</div><div class="brand"><img src="mark.png">세무법인 인성</div>'
def FT(n, basis=True, law=''): return (f'<div class="basis">{law + " · " if law else ""}{BASIS}</div>' if basis else '') + f'<div class="pg">{n} / 7</div>'

_S217 = runpy.run_path(os.path.join(_D, 'spec217.py'))

CARDS = [
# 1 표지
f'''<div class="c bg-navy">{HD()}
<div class="bokeh" style="left:90px;top:220px;width:120px;height:120px;background:#9fe0ff;opacity:.3"></div>
<div class="bokeh" style="left:860px;top:260px;width:90px;height:90px;background:#ffe3b0;opacity:.35"></div>
<div class="cv-glow"></div>
<img class="ch" src="ch/wow-magnify.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">재개발·재건축 조합원입주권</div><div class="t">팔 때 양도세는<br>인가 전·후로 나눠요</div><div class="series">양도세 절세 series 21편</div></div>
{FT(1, False)}</div>''',
# 2 대화
f'''<div class="c dk bg-sky">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#1b5fa8">조합원의 질문</div>
<div class="bub" style="left:60px;top:240px;width:820px"><div class="who">정○○ 님</div><div class="say">12년 가진 집,<br><span class="mk">장기보유공제</span><br>12년 치 되나요?</div></div>
<div class="bub r" style="right:60px;top:690px;width:660px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">인가일까지<br><span class="hl">8년 치만</span> 돼요!</div></div>
<img class="ch" src="ch/smile-doc.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#1b5fa8">어떻게 나누나? →</div>
{FT(2, False)}</div>''',
# 3 목록
f'''<div class="c bg-forest">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">양도차익을 둘로 나눠요</div><div class="h1" style="margin-top:8px">인가 전 · 인가 후</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#2fa36b">①</div><div class="tx">권리가액 − 취득가<br><span style="color:#1f8a57">장기보유공제 O</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">②</div><div class="tx">양도가 − 권리가 − 청산금<br><span style="color:#c0392b">장기보유공제 X</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">③</div><div class="tx">공제 기간<br><span style="color:#1b5fa8">취득일 ~ 인가일</span></div></div>
</div>
{FT(3, True, '소득세법 시행령 제166조①⑤')}</div>''',
# 4 OX
f'''<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:62px;font-weight:900;line-height:1.3;letter-spacing:-2px">다른 조합원에게서<br>산 입주권도<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">장기보유공제 된다?</span></div>
<div class="ox x" style="left:60px;top:600px"></div>
<img class="ch" src="ch/wow-none.svg" style="left:470px;top:580px;width:480px">
<div class="note" style="top:1000px">정답은 <b class="hl" style="font-weight:900">X</b>! 사들인 입주권(승계조합원)은<br><b style="font-weight:900">장기보유특별공제가 없어요.</b></div>
{FT(4, True, '소득세법 제95조②')}</div>''',
# 5 계산
f'''<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">2억 취득 · 권리가 3.5억 · 청산금 1.5억 · 7억 양도</div><div class="h1" style="font-size:62px;margin-top:6px">양도세 계산</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>① 인가 전</small><b style="color:#2fa36b">1.5억</b></div><div class="op">+</div><div class="bx"><small>② 인가 후</small><b style="color:#ff5c8a">2억</b></div></div>
<div class="total" style="top:610px"><small>산출세액 (가상 사례)</small><b>1억 346만</b><span>장기보유공제 ① × 16% = 2,400만</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e"><b style="color:#e0463c">가정</b><br>· 2주택, 비과세 대상 아님<br>· 필요경비 없음 · 지방세 별도</div>
{FT(5, True, '소득세법 제95조, 시행령 제166조')}</div>''',
# 6 확인
f'''<div class="c bg-orange">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#fff3c4;font-size:34px">입주권 팔기 전에 확인!</div><div class="h1" style="margin-top:8px">체크 포인트</div></div>
<div class="rows" style="top:390px">
 <div class="row"><div class="ic" style="background:#2fa36b">①</div><div class="tx">인가일·권리가액<br><span style="color:#1f8a57">조합 서류 확인</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">청산금<br><span style="color:#1b5fa8">냈나, 받나</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">입주권 vs 준공 후<br><span style="color:#c0392b">세금 비교</span></div></div>
</div>
{FT(6, True, '소득세법 시행령 제166조')}</div>''',
# 7 상담 안내
_S217['CARDS'][6].replace('공익 출연 전에', '입주권 매매 전에').replace('<span class="hl">기한</span> 확인!', '<span class="hl">세금</span> 확인!').replace('2026.11.27 현행', '2026.12.04 현행'),
]
