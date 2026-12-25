import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]
CTA = runpy.run_path(os.path.join(_D, 'cta.py'))['CTA']

NUM = 375
SLUG = 'family-house-purchase-acquisition-tax-deemed-gift'
CAT = '취득세'
DATE = '2026-12-25'
TITLE = '부모님 집을 자녀가 돈 주고 사도 취득세는 "증여"로 봅니다 — 대가를 낸 사실을 증명하면 매매(1~3%), 다만 2026년부터는 시가보다 3억 원 또는 30% 이상 싸게 사면 증여(3.5%), 5% 이상 싸면 시가로 과세'
DESC = '지방세법 제7조⑪에 따라 배우자·직계존비속의 부동산을 취득하면 증여로 취득한 것으로 보고, 취득자의 소득·재산 처분·상속·증여재산 등으로 대가를 지급한 사실이 증명되면 유상취득으로 봅니다. 2025.12.31. 개정으로 2026년 1월 1일 이후 취득분부터는 대가가 시가인정액보다 3억 원 이상 또는 30% 이상 낮으면(시행령 제11조의3) 대가를 냈어도 증여로 봅니다. 유상취득이라도 특수관계인에게서 시가인정액보다 3억 원 이상 또는 5% 이상 싸게 사면 시가인정액을 과세표준으로 합니다(제10조의3②, 시행령 제18조의2). 2026-12-25 현행 법령 기준.'
OGDESC = '지방세법 제7조⑪·제10조의3②, 시행령 제11조의3·제18조의2, 법률 제21308호 부칙 제3조'
TAGS = ['취득세', '가족간매매', '저가양수', '증여의제', '부모자녀거래', '부산세무사']
ALTS = ['가족 간 매매 취득세 (표지)', '가족 간 매매 취득세 (상담 질문)', '가족 간 매매 취득세 (판단 순서)', '가족 간 매매 취득세 (O·X 퀴즈)', '가족 간 매매 취득세 (계산 예시)', '가족 간 매매 취득세 (증빙)', '가족 간 매매 취득세 (상담 안내)']

BODY = """<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
"부모님 아파트를 제가 사려고 하는데, 매매로 하면 취득세가 1%라던데요?" 이런 질문을 자주 받습니다. 그런데 <b>배우자나 부모·자녀 사이의 부동산 거래</b>는 취득세에서 <b>일단 증여로 봅니다</b>. 매매로 인정받으려면 <b>대가를 실제로 냈다는 증명</b>이 필요하고, <b>2026년 1월 1일 이후 취득분</b>부터는 <b>시세보다 크게 싸게 사면</b> 돈을 냈어도 증여로 봅니다. 양도세·증여세 기준(<a href="/column/18-related-party-low-price-sale.html">칼럼 18</a>)과는 또 다른 기준이라 함께 챙기셔야 합니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li>배우자·직계존비속의 부동산을 취득하면 취득세는 <b>증여로 취득한 것으로 봅니다</b>(무상취득, 주택은 원칙 3.5%). 자녀의 <b>소득·재산 처분·대출 등으로 대가를 지급한 사실이 증명</b>되면 매매(유상취득)로 봅니다.</li><li>2026년 1월 1일 이후 취득분부터는 대가를 냈어도 <b>시가인정액보다 3억 원 이상 또는 30% 이상 싸게 사면 증여</b>로 봅니다.</li><li>매매로 인정돼도 시가인정액보다 <b>3억 원 이상 또는 5% 이상</b> 싸게 사면 <b>시가인정액을 과세표준</b>으로 취득세를 냅니다(부당행위계산).</li></ol>
<div class="small" style="margin-top:8px">(지방세법 제7조⑪·⑫, 제10조의3②, 시행령 제11조의3·제18조의2, 법률 제21308호(2025. 12. 31. 공포) 부칙 제1조·제3조 / 2026-12-25 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"시세 6억 원인 부모님 아파트를 4억 원에 사려고 해요. 매매니까 취득세는 1%만 내면 되죠?"</div>

<h2>1. 취득세는 이런 순서로 판단합니다</h2>
<div class="tbl"><table>
<tr><th>단계</th><th>내용</th><th>결과</th></tr>
<tr><td>① 원칙</td><td>배우자·직계존비속의 부동산등 취득</td><td><b>증여로 취득</b>(무상취득 세율)</td></tr>
<tr><td>② 예외(유상)</td><td>경매·공매, 파산 처분, 등기 대상 부동산 맞교환, 또는 <b>대가 지급 사실 증명</b>(취득자 소득, 소유재산 처분·담보, 이미 신고한 상속·증여재산, 그 밖의 취득자 재산)</td><td>매매(유상취득 세율)</td></tr>
<tr><td>③ 예외의 예외(2026.1.1. 취득분~)</td><td>대가가 시가인정액보다 <b>3억 원 이상 또는 30% 이상</b> 낮은 경우</td><td>대가를 냈어도 <b>증여로 취득</b></td></tr>
<tr><td>④ 유상이라도</td><td>특수관계인에게서 시가인정액보다 <b>3억 원 이상 또는 5% 이상</b> 싸게 취득</td><td><b>시가인정액</b>을 과세표준으로</td></tr>
</table></div>
<p class="small">※ 시가인정액은 취득일 전 6개월~후 3개월 안의 매매사례가액·감정가액 등으로 정하고, 산정하기 어려우면 시가표준액을 씁니다(지방세법 제10조의2). 부담부증여는 배우자·직계존비속 간이면 채무 부분도 위 기준(제7조⑪)으로 판단합니다(제7조⑫).</p>

<h2>2. 계산 예시 (가상 사례)</h2>
<p>시가인정액 <b>6억 원</b>인 아파트를 무주택 자녀가 부모님께 사는 경우(조정대상지역 아님, 자녀 1주택 취득, 지방교육세 등 부가세 제외)를 가정하면,</p>
<div class="tbl"><table>
<tr><th>거래 가격·증빙</th><th>판단</th><th>취득세</th></tr>
<tr><td>6억 원, 자녀 소득·대출로 지급 증명</td><td>유상취득</td><td>6억 × 1% = <b>600만 원</b></td></tr>
<tr><td>5억 5천만 원(8.3% 저가), 지급 증명</td><td>유상취득 + 부당행위(5% 이상)</td><td>시가 6억 × 1% = <b>600만 원</b></td></tr>
<tr><td>4억 원(33.3% 저가), 지급 증명</td><td>30% 이상 저가 → <b>증여</b></td><td>6억 × 3.5% = <b>2,100만 원</b></td></tr>
<tr><td>대가 지급 증명 못 함</td><td><b>증여</b></td><td>6억 × 3.5% = <b>2,100만 원</b></td></tr>
</table></div>
<p class="small">※ python으로 계산·검산한 가상 사례입니다. 조정대상지역의 시가표준액 3억 원 이상 주택을 증여로 취득하면 12% 중과가 될 수 있고(1세대 1주택자가 배우자·직계비속에게 증여하는 경우 등은 제외), 자녀가 이미 주택이 있으면 유상취득도 중과될 수 있습니다(<a href="/column/51-house-gift-acquisition-tax.html">칼럼 51</a>·<a href="/column/255-multi-home-acquisition-tax-surcharge.html">칼럼 255</a>).</p>

<h2>3. 양도세·증여세 기준도 함께 보세요</h2>
<div class="tbl"><table>
<tr><th>세금</th><th>누가</th><th>저가 기준</th></tr>
<tr><td>취득세(증여 의제)</td><td>사는 자녀</td><td>시가인정액과 차이 3억 원 또는 30% 이상 → 증여 취득</td></tr>
<tr><td>취득세(부당행위)</td><td>사는 자녀</td><td>차이 3억 원 또는 5% 이상 → 시가인정액으로 과세</td></tr>
<tr><td>양도소득세</td><td>파는 부모</td><td>차이 시가의 5% 또는 3억 원 이상 → 시가로 다시 계산</td></tr>
<tr><td>증여세</td><td>사는 자녀</td><td>차이가 시가 30%·3억 원 중 적은 금액 이상 → 초과분 증여</td></tr>
</table></div>
<p class="small">※ 양도세·증여세 기준은 <a href="/column/18-related-party-low-price-sale.html">칼럼 18</a>, 가족 간 매매를 증여로 추정하는 상속세 및 증여세법 제44조는 <a href="/column/105-family-sale-gift-presumption.html">칼럼 105</a>를 보세요. 결국 <b>시가와 5% 안쪽 가격</b>으로, <b>자녀 자금으로</b> 사는 것이 가장 안전합니다.</p>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>매매계약서·계좌이체 내역</td><td>대가 지급 사실</td></tr>
<tr><td>자녀 소득금액증명·대출 약정서·예금 내역</td><td>자금 출처</td></tr>
<tr><td>같은 단지 실거래가·감정평가서</td><td>시가인정액</td></tr>
<tr><td>가족 주택 보유 현황</td><td>중과 여부</td></tr>
</table></div>
""" + _CTA

BASIS = '2026.12.25 현행 법령 기준'
def HD(): return '<div class="ver">2026 Ver.</div><div class="brand"><img src="mark.png">세무법인 인성</div>'
def FT(n, basis=True, law=''): return (f'<div class="basis">{law + " · " if law else ""}{BASIS}</div>' if basis else '') + f'<div class="pg">{n} / 7</div>'

CARDS = [
f"""<div class="c bg-sunset">{HD()}
<div class="bokeh" style="left:90px;top:220px;width:120px;height:120px;background:#ffe3b0;opacity:.3"></div>
<div class="bokeh" style="left:860px;top:260px;width:90px;height:90px;background:#ffd0e0;opacity:.35"></div>
<div class="cv-glow"></div>
<img class="ch" src="ch/wow-magnify.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">부모님 집을 자녀가 사면</div><div class="t">취득세는<br>일단 "증여"</div><div class="series">부가세·기타 series 31편</div></div>
{FT(1, False)}</div>""",
f"""<div class="c dk bg-cream">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#a0522d">아드님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:840px"><div class="who">한○○ 님</div><div class="say">시세 6억 아파트를<br>4억에 사면<br><span class="mk">취득세 1%죠?</span></div></div>
<div class="bub r" style="right:60px;top:690px;width:680px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">30% 넘게 싸면<br><span class="hl">증여 3.5%</span>예요</div></div>
<img class="ch" src="ch/smile-doc.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#a0522d">판단 순서 →</div>
{FT(2, False)}</div>""",
f"""<div class="c bg-navy">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">배우자·부모·자녀 간 취득</div><div class="h1" style="margin-top:8px">판단 순서</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#e0463c">①</div><div class="tx">원칙은<br><span style="color:#c0392b">증여 취득</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">대가 지급 증명 시<br><span style="color:#1b5fa8">매매(유상) 취득</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">③</div><div class="tx">3억·30% 이상 싸면<br><span style="color:#1f8a57">다시 증여(2026~)</span></div></div>
</div>
{FT(3, True, '지방세법 제7조⑪, 시행령 제11조의3')}</div>""",
f"""<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:60px;font-weight:900;line-height:1.3;letter-spacing:-2px">매매로 인정되면<br>조금 싸게 사도<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">산 가격에 과세?</span></div>
<div class="ox x" style="left:60px;top:640px"></div>
<img class="ch" src="ch/wow-none.svg" style="left:470px;top:620px;width:460px">
<div class="note" style="top:1020px">정답은 <b class="hl" style="font-weight:900">X</b>! 시가보다 <b style="font-weight:900">5%·3억 원 이상</b><br>싸면 시가로 취득세를 내요.</div>
{FT(4, True, '지방세법 제10조의3②, 시행령 제18조의2')}</div>""",
f"""<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">시가 6억 아파트, 무주택 자녀 (가상)</div><div class="h1" style="font-size:62px;margin-top:6px">취득세 비교</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>6억에 매매</small><b style="color:#2fa36b;font-size:58px">600만</b></div><div class="op">vs</div><div class="bx"><small>4억에 매매</small><b style="color:#ff5c8a;font-size:54px">2,100만</b></div></div>
<div class="total" style="top:610px"><small>33% 저가 → 증여로 봐서</small><b>6억 × 3.5%</b><span>지방교육세 등 제외</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e">양도세·증여세도<br><b style="color:#e0463c">함께 따져야</b> 해요</div>
{FT(5, True, '지방세법 제7조⑪·제11조')}</div>""",
f"""<div class="c bg-night">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:34px">매매로 인정받으려면</div><div class="h1" style="margin-top:8px">이렇게 준비</div></div>
<div class="rows" style="top:390px">
 <div class="row"><div class="ic" style="background:#2fa36b">①</div><div class="tx">시가와 5% 안쪽<br><span style="color:#1f8a57">가격으로 계약</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">자녀 소득·대출로<br><span style="color:#1b5fa8">계좌 이체</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">자금 출처 서류<br><span style="color:#c0392b">미리 준비</span></div></div>
</div>
{FT(6, True, '지방세법 제7조⑪4호')}</div>""",
CTA('가족 간 부동산 거래,', '계약 <span class="hl">전에</span> 상담하세요!', '2026.12.25'),
]
