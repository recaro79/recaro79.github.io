import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]
CTA = runpy.run_path(os.path.join(_D, 'cta.py'))['CTA']

NUM = 490
SERIES = '73'
SLUG = 'reconstruction-new-apartment-lived-in-old-house-long-term-deduction'
CAT = '양도세'
DATE = '2027-01-01'
TITLE = '재건축 전 집에서 오래 살았지만 새 아파트에선 안 살았다면 — 장기보유특별공제 표2는 기존건물분에만 적용되고, 청산금 낸 몫에는 적용되지 않습니다'
DESC = '재건축조합 원조합원이 받은 신축주택을 1세대1주택으로 양도할 때 양도차익은 기존건물분과 청산금납부분으로 나누고, 장기보유특별공제 보유기간도 기존건물분은 종전 주택 취득일부터, 청산금납부분은 관리처분계획인가일부터 셉니다(소득세법 시행령 제166조②⑤). 국세청은 기존주택에서 2년 이상 거주했으나 신축주택에서 2년 이상 거주하지 않았다면 기존건물분에는 표2 보유기간별 공제율을 적용하고, 청산금납부분에는 표2를 적용하지 않는다고 봅니다(서면-2021-부동산-1042·8390). 2027-01-01 현행 법령 기준.'
OGDESC = '소득세법 제95조②, 시행령 제159조의4·제166조②⑤, 국세청 서면-2021-부동산-1042, 서면-2021-부동산-8390'
TAGS = ['양도소득세', '재건축', '장기보유특별공제', '청산금', '고가주택', '부산세무사']
ALTS = ['재건축 신축주택 장특 (표지)', '재건축 아파트 문의 (상담 질문)', '새 집 거주 안 하면 표2 전부 불가 O·X 퀴즈', '양도차익 나누기 (목록)', '보유기간 기산일 (숫자 타일)', '양도차익 안분 예시 (계산 예시)', '양도세 상담 (상담 안내)']

BODY = """<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
오래 살던 집이 <b>재건축</b>되어 새 아파트를 받았는데, 입주 후에는 자녀에게 전세를 주거나 다른 곳에 살다가 파는 경우가 있습니다. 12억 원을 넘는 고가주택이면 <b>장기보유특별공제 표2(최대 80%)</b>를 받을 수 있는지가 세금을 크게 좌우합니다. 국세청은 양도차익을 <b>두 몫으로 나눠</b> 판단합니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li>재건축 신축주택의 양도차익은 <b>기존건물분</b>과 <b>청산금납부분</b>으로 나눠 계산합니다(시행령 제166조②).</li><li>보유기간은 기존건물분은 <b>종전 주택 취득일</b>부터, 청산금납부분은 <b>관리처분계획인가일</b>부터 셉니다(제166조⑤).</li><li>재건축 전 집에서 <b>2년 이상 거주</b>했다면 새 아파트에 살지 않았어도 기존건물분에는 <b>표2 보유기간별 공제율</b>, 청산금납부분에는 표2를 적용하지 않습니다.</li></ol>
<div class="small" style="margin-top:8px">(소득세법 제95조, 시행령 제159조의4·제166조, 국세청 서면-2021-부동산-1042 / 2027-01-01 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"1990년대에 산 집에서 10년 넘게 살았고, 재건축으로 받은 새 아파트엔 한 번도 안 살았습니다. 청산금도 꽤 냈는데, 팔 때 장기보유특별공제 80%를 받을 수 있나요?"</div>

<h2>1. 법은 이렇게 정하고 있습니다</h2>
<div class="tbl"><table>
<tr><th>조문</th><th>내용</th></tr>
<tr><td>소득세법 제95조②</td><td>1세대1주택(보유기간 중 거주 2년 이상, 시행령 제159조의4)이면 표2(보유기간별 + 거주기간별 공제율), 그 밖에는 표1 적용</td></tr>
<tr><td>시행령 제166조②1호</td><td>청산금을 낸 원조합원의 신축주택 양도차익 = <b>청산금납부분</b>[인가후 양도차익 × 납부 청산금 ÷ (기존 평가액 + 청산금)] + <b>기존건물분</b>[인가후 양도차익 × 기존 평가액 ÷ (기존 평가액 + 청산금) + 인가전 양도차익]</td></tr>
<tr><td>시행령 제166조⑤2호</td><td>장특 보유기간: 청산금납부분은 <b>관리처분계획등 인가일</b>부터, 기존건물분은 <b>기존건물과 부수토지 취득일</b>부터 신축주택 양도일까지</td></tr>
</table></div>

<h2>2. 국세청은 이렇게 봅니다</h2>
<div class="tbl"><table>
<tr><th>해석</th><th>내용</th></tr>
<tr><td>서면-2021-부동산-1042<br>(2021.3.11.)</td><td>원조합원이 관리처분계획에 따라 취득한 1세대1주택 신축주택을 양도하면서 <b>기존주택에서 2년 이상 거주</b>했으나 <b>신축주택에서는 2년 이상 거주하지 않은</b> 경우에도 표2 보유기간별 공제율 적용. 다만 <b>청산금납부분 양도차익에는 표2 보유기간별 공제율을 적용하지 않음</b></td></tr>
<tr><td>서면-2021-부동산-8390<br>(2022.2.22.)</td><td>같은 취지 — <b>기존건물분 양도차익</b>에 대해서는 표2 보유기간별 공제율 적용</td></tr>
</table></div>

<h2>3. 양도차익은 이렇게 나눕니다 (예시)</h2>
<div class="tbl"><table>
<tr><th>항목</th><th>금액</th></tr>
<tr><td>신축 아파트 양도가액</td><td>20억 원</td></tr>
<tr><td>기존 주택 권리가액(평가액) / 납부한 청산금</td><td>5억 원 / 2억 원</td></tr>
<tr><td>기존 주택 취득가액</td><td>1억 원</td></tr>
<tr><td>인가후 양도차익 (20억 − 7억)</td><td>13억 원</td></tr>
<tr><td>인가전 양도차익 (5억 − 1억)</td><td>4억 원</td></tr>
<tr><td><b>청산금납부분</b> (13억 × 2/7)</td><td><b>약 3억 7,143만 원</b> → 표2 미적용</td></tr>
<tr><td><b>기존건물분</b> (13억 × 5/7 + 4억)</td><td><b>약 13억 2,857만 원</b> → 표2 보유기간별 공제율</td></tr>
</table></div>
<p class="small">※ 필요경비는 생략한 단순 예시입니다. 실제로는 12억 원 초과분 비율(고가주택) 계산, 필요경비, 거주기간별 공제율 적용 여부를 함께 따져야 합니다.</p>

<h2>4. 이런 점을 꼭 확인하세요</h2>
<ul>
<li><b>관리처분계획인가일</b>과 <b>권리가액(종전자산 평가액)</b>, 납부 청산금 내역을 조합에서 받아 두세요.</li>
<li>재건축 전 집의 <b>거주 기간</b>을 주민등록초본 등으로 증명할 수 있어야 합니다.</li>
<li>조합원에게서 입주권을 산 <b>승계조합원</b>은 계산 방식이 다릅니다(<a href="/column/231-membership-right-transfer-long-term-deduction.html">칼럼 231</a>).</li>
<li>새 아파트에 2년 이상 살면 청산금납부분에도 표2를 받을 수 있는지 함께 검토해 보세요.</li>
</ul>

<h2>5. 챙겨 두실 것</h2>
<ul class="check">
<li>☐ 관리처분계획인가 고시문·권리가액 통지서</li>
<li>☐ 청산금(분담금) 납부 영수증</li>
<li>☐ 종전 주택 취득 계약서·등기부</li>
<li>☐ 주민등록초본(거주 기간)</li>
</ul>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>권리가액 통지서</td><td>기존 평가액</td></tr>
<tr><td>청산금 영수증</td><td>청산금납부분 비율</td></tr>
<tr><td>주민등록초본</td><td>재건축 전후 거주</td></tr>
</table></div>
""" + _CTA

BASIS = '2027.01.01 현행 법령 기준'
def HD(): return '<div class="ver">2027 Ver.</div><div class="brand"><img src="mark.png">세무법인 인성</div>'
def FT(n, basis=True, law=''): return (f'<div class="basis">{law + " · " if law else ""}{BASIS}</div>' if basis else '') + f'<div class="pg">{n} / 7</div>'

CARDS = [
f"""<div class="c bg-night">{HD()}
<div class="bokeh" style="left:90px;top:220px;width:120px;height:120px;background:#d9f2c4;opacity:.3"></div>
<div class="bokeh" style="left:860px;top:260px;width:90px;height:90px;background:#ffe3b0;opacity:.25"></div>
<div class="cv-glow"></div>
<img class="ch" src="ch/wow-magnify.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">재건축 새 아파트 장특</div><div class="t">옛집 거주로<br>표2 받아요</div><div class="series">양도세 절세 series {SERIES}편</div></div>
{FT(1, False)}</div>""",
f"""<div class="c dk bg-mint">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#11684a">고객님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:840px"><div class="who">서○○ 님</div><div class="say">옛집엔 10년 살았고<br>새 아파트엔 안 살았어요.<br><span class="mk">장특 80% 되나요?</span></div></div>
<div class="bub r" style="right:60px;top:690px;width:680px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">기존건물분은 표2,<br><span class="hl">청산금 몫은 표2 X</span></div></div>
<img class="ch" src="ch/smile-thumb.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#11684a">퀴즈로 확인 →</div>
{FT(2, False)}</div>""",
f"""<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:56px;font-weight:900;line-height:1.3;letter-spacing:-2px">새 아파트에 안 살면<br>표2를 <span style="background:linear-gradient(transparent 60%,#fff 60%)">전혀</span><br>못 받는다?</div>
<div class="ox x" style="left:60px;top:640px"></div>
<img class="ch" src="ch/wink-none.svg" style="left:470px;top:620px;width:460px">
<div class="note" style="top:1020px">정답은 <b class="hl" style="font-weight:900">X</b>! 옛집 2년 거주면<br><b style="font-weight:900">기존건물분은 표2</b></div>
{FT(3, True, '서면-2021-부동산-1042')}</div>""",
f"""<div class="c bg-navy">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">양도차익을 둘로</div><div class="h1" style="margin-top:8px">재건축 신축주택</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#2fa36b">①</div><div class="tx">기존건물분<br><span style="color:#1f8a57">옛집 거주로 표2</span></div></div>
 <div class="row"><div class="ic" style="background:#e08a1e">②</div><div class="tx">청산금납부분<br><span style="color:#b36b12">새집 미거주면 표2 X</span></div></div>
 <div class="row"><div class="ic" style="background:#3a6fd8">③</div><div class="tx">보유기간도<br>각각 따로 계산</div></div>
</div>
{FT(4, True, '소득령 제166조②')}</div>""",
f"""<div class="c bg-forest">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="font-size:34px;color:#fff3b0">보유기간 기산일</div><div class="h1" style="margin-top:8px">어디서부터?</div></div>
<div class="tiles" style="top:390px">
 <div class="tile t-blue"><div class="who">기존건물분</div><div class="amt" style="font-size:46px">옛집 취득일</div></div>
 <div class="tile t-green"><div class="who">청산금납부분</div><div class="amt" style="font-size:46px">인가일</div></div>
 <div class="tile t-orange"><div class="who">표2 거주요건</div><div class="amt" style="font-size:50px">2년</div></div>
 <div class="tile t-violet"><div class="who">고가주택</div><div class="amt" style="font-size:50px">12억 초과</div></div>
</div>
<div class="abs" style="left:60px;right:60px;top:1060px;font-size:32px;font-weight:800;color:#fff">관리처분계획인가일을 꼭 확인해요</div>
{FT(5, True, '소득령 제166조⑤')}</div>""",
f"""<div class="c dk bg-sky">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#1b5fa8">20억 양도 예시(필요경비 생략)</div><div class="h1" style="font-size:62px;margin-top:6px">차익 나누기</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>기존건물분</small><b style="font-size:46px">13.29억</b></div><div class="op">+</div><div class="bx"><small>청산금납부분</small><b style="font-size:46px">3.71억</b></div></div>
<div class="total" style="top:610px"><small>양도차익 합계</small><b>17억 원</b><span>기존분 표2 · 청산금분 표2 미적용</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e">권리가액 통지서<br><b style="color:#e0463c">꼭 챙기세요!</b></div>
{FT(6, True, '소득령 제166조②')}</div>""",
CTA('재건축 아파트를 파신다면,', '<span class="hl">공제율</span>부터 확인해요!', '2027.01.01').replace('2026 Ver.', '2027 Ver.'),
]
