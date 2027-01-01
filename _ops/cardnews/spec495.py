import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]
CTA = runpy.run_path(os.path.join(_D, 'cta.py'))['CTA']

NUM = 495
SERIES = '74'
SLUG = 'partial-demolition-extension-building-sale-capital-gains'
CAT = '양도소득세'
DATE = '2027-01-01'
TITLE = '상가 건물 일부를 헐고 증축한 뒤 파신다면 — 증축한 부분은 새로 취득한 것으로 따로 계산하고, 헐어 낸 부분의 취득가액은 필요경비가 되지 않습니다'
DESC = '토지와 건물을 함께 산 뒤 건물 일부를 철거하고 증축해 함께 양도하면, 증축 부분은 새로운 취득으로 보아 자산별로 양도차익을 계산할 수 있고, 증축 부분의 필요경비에는 기존 건물 철거 부분의 취득가액이 들어가지 않는다는 것이 국세청 해석입니다(부동산납세과-931). 증축 부분 취득시기는 사용승인서 교부일 등(소득세법 시행령 제162조①4호)이고, 85㎡를 넘게 증축하고 5년 안에 팔면서 환산취득가액을 쓰면 5% 가산세가 붙습니다(소득세법 제114조의2). 2027-01-01 현행 법령 기준.'
OGDESC = '소득세법 제97조·제100조·제114조의2, 시행령 제162조·제163조, 국세청 부동산납세과-931'
TAGS = ['양도소득세', '증축', '필요경비', '상가양도', '환산취득가액', '부산세무사']
ALTS = ['일부 철거 후 증축 건물 양도 (표지)', '상가 증축 후 매도 문의 (상담 질문)', '헐어 낸 부분도 필요경비 O·X 퀴즈', '계산 순서 (목록)', '핵심 숫자 (숫자 타일)', '환산가액 가산세 예시 (계산 예시)', '양도세 상담 (상담 안내)']

BODY = """<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
오래된 상가를 사서 <b>위층 일부를 헐고 넓게 증축</b>해 쓰시다가 파는 경우가 있습니다. 이때 “처음 살 때 낸 돈에 헐어 낸 부분 값도 들어 있으니 필요경비로 빼 주겠지?”라고 생각하시기 쉽습니다. 그런데 국세청 해석은 조금 다릅니다. 정리해 드립니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li>건물 일부를 헐고 증축했다면 <b>증축 부분은 새로 취득한 것</b>으로 보고, 토지·기존 건물·증축 부분별로 <b>양도차익을 따로</b> 계산할 수 있습니다.</li><li>증축 부분의 필요경비에는 <b>헐어 낸 부분의 당초 취득가액이 들어가지 않습니다</b>(부동산납세과-931).</li><li>85㎡를 넘게 증축하고 <b>5년 안에</b> 팔면서 증빙이 없어 <b>환산취득가액</b>을 쓰면, 증축 부분 환산가액의 <b>5% 가산세</b>가 붙습니다.</li></ol>
<div class="small" style="margin-top:8px">(소득세법 제97조·제100조·제114조의2, 시행령 제162조 / 2027-01-01 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"10년 전에 3층 상가를 사서 3층 일부를 헐고 체력단련장으로 넓게 증축했습니다. 이번에 팔려는데, 헐어 낸 부분 값도 필요경비로 빼 주나요?"</div>

<h2>1. 국세청은 이렇게 봅니다</h2>
<div class="tbl"><table>
<tr><th>해석</th><th>내용</th></tr>
<tr><td>부동산납세과-931<br>(2014.12.11.)</td><td>토지와 건물을 함께 취득한 뒤 건물 <b>일부를 철거하고 증축</b>해 함께 양도하는 경우, 증축 부분은 <b>새로운 취득</b>으로 봄. 취득시기가 다른 토지·건물을 함께 양도하면 <b>자산별로 양도차익</b>을 계산할 수 있고, 증축 부분의 필요경비에는 <b>기존 건물 철거 부분의 취득가액을 포함하지 않음</b></td></tr>
<tr><td>재산46014-541<br>(2000.5.6.)</td><td>건물 일부를 멸실한 뒤 남은 건물과 토지를 <b>상당 기간 사용하다가</b> 양도하면, 멸실된 건물의 취득가액과 철거비용은 양도가액과 직접 대응하는 비용이 아니어서 필요경비에 넣지 않음</td></tr>
</table></div>
<p class="small">※ 처음부터 <b>땅만 쓰려고</b> 건물째 사서 곧바로 헐었다면 철거한 건물값과 철거비를 토지 필요경비로 볼 수 있는데, 이 경우는 <a href="/column/295-demolished-building-land-sale-expenses.html">칼럼 295</a>를 참고하세요.</p>

<h2>2. 이렇게 나눠서 계산합니다</h2>
<div class="tbl"><table>
<tr><th>구분</th><th>취득가액</th><th>취득시기</th></tr>
<tr><td>토지</td><td>당초 매입가 중 토지 몫</td><td>당초 잔금일 등</td></tr>
<tr><td>기존 건물(남은 부분)</td><td>당초 매입가 중 건물 몫 (<b>헐어 낸 부분 몫은 빠짐</b>)</td><td>당초 잔금일 등</td></tr>
<tr><td>증축 부분</td><td>실제 든 공사비(원재료비·노무비·설계비 등) — 증빙이 없으면 환산취득가액</td><td><b>사용승인서 교부일</b>(먼저 사용하거나 임시사용승인을 받으면 그날 중 빠른 날)</td></tr>
</table></div>
<ul>
<li>파는 값(양도가액)을 토지·건물로 나눠 적지 않았거나 나눈 값이 기준시가 등으로 안분한 값과 <b>30% 이상</b> 차이 나면, 기준시가 등으로 안분합니다(소득세법 제100조②③).</li>
<li>증축 부분은 취득시기가 따로이므로 <b>보유기간도 따로</b> 봅니다. 직접 지은 건물의 취득시기는 <a href="/column/139-self-built-building-acquisition-date.html">칼럼 139</a>를 참고하세요.</li>
</ul>

<h2>3. 증빙이 없으면 가산세 (예시)</h2>
<p>바닥면적 <b>270㎡</b>를 증축하고 <b>3년 뒤</b> 양도했는데, 공사비 영수증이 없어 증축 부분 취득가액을 <b>환산취득가액 1억 5천만 원</b>으로 신고한다고 가정합니다.</p>
<div class="tbl"><table>
<tr><th>구분</th><th>계산</th><th>금액</th></tr>
<tr><td>증축 바닥면적</td><td>85㎡ 초과 여부</td><td>270㎡ → <b>해당</b></td></tr>
<tr><td>증축일부터 양도일까지</td><td>5년 이내 여부</td><td>3년 → <b>해당</b></td></tr>
<tr><td>환산가액 적용 가산세</td><td>1억 5천만 원 × 5%</td><td><b>750만 원</b></td></tr>
</table></div>
<p class="small">※ python으로 계산·검산한 가상 사례입니다. 이 가산세는 양도소득 산출세액이 없어도 붙습니다(소득세법 제114조의2②). 환산취득가액은 <a href="/column/66-converted-acquisition-price.html">칼럼 66</a>을 참고하세요.</p>

<h2>4. 이런 점을 꼭 확인하세요</h2>
<ul>
<li>증축 <b>공사계약서·세금계산서·이체 내역</b>을 꼭 보관하세요. 실제 공사비로 신고하면 가산세 걱정이 없습니다.</li>
<li>헐어 낸 부분의 당초 값은 필요경비가 되지 않으니, 남은 건물 몫의 취득가액을 <b>면적·기준시가 등으로 합리적으로</b> 나눠 두셔야 합니다.</li>
<li>사실관계(헐어 낸 시기·이유, 사용 기간)에 따라 결론이 달라질 수 있으니 신고 전에 검토받으세요.</li>
</ul>

<h2>5. 챙겨 두실 것</h2>
<ul class="check">
<li>☐ 당초 매매계약서(토지·건물 가액)</li>
<li>☐ 건축물대장·사용승인서(증축 일자·면적)</li>
<li>☐ 증축 공사계약서·세금계산서·이체 내역</li>
<li>☐ 양도 계약서(토지·건물 구분 가액)</li>
</ul>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>건축물대장</td><td>철거·증축 면적과 일자</td></tr>
<tr><td>공사비 증빙</td><td>증축 부분 취득가액</td></tr>
<tr><td>기준시가 자료</td><td>토지·건물 안분</td></tr>
</table></div>
""" + _CTA

BASIS = '2027.01.01 현행 법령 기준'
def HD(): return '<div class="ver">2027 Ver.</div><div class="brand"><img src="mark.png">세무법인 인성</div>'
def FT(n, basis=True, law=''): return (f'<div class="basis">{law + " · " if law else ""}{BASIS}</div>' if basis else '') + f'<div class="pg">{n} / 7</div>'

CARDS = [
f"""<div class="c bg-night">{HD()}
<div class="bokeh" style="left:90px;top:220px;width:120px;height:120px;background:#c4f2e3;opacity:.3"></div>
<div class="bokeh" style="left:860px;top:260px;width:90px;height:90px;background:#ffe3b0;opacity:.25"></div>
<div class="cv-glow"></div>
<img class="ch" src="ch/wow-calc.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">상가 일부를 헐고 증축했다면</div><div class="t">증축 부분은<br>따로 계산해요</div><div class="series">양도세 절세 series {SERIES}편</div></div>
{FT(1, False)}</div>""",
f"""<div class="c dk bg-lilac">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#5a3a9a">고객님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:840px"><div class="who">박○○ 님</div><div class="say">3층 일부를 헐고<br>넓게 증축했어요.<br><span class="mk">헐어 낸 값도 빼 주나요?</span></div></div>
<div class="bub r" style="right:60px;top:690px;width:680px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">헐어 낸 부분 값은<br><span class="hl">필요경비가 안 돼요</span></div></div>
<img class="ch" src="ch/smile-thumb.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#5a3a9a">퀴즈로 확인 →</div>
{FT(2, False)}</div>""",
f"""<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:56px;font-weight:900;line-height:1.3;letter-spacing:-2px">헐어 낸 부분의<br>당초 취득가액도<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">필요경비</span>가 된다?</div>
<div class="ox x" style="left:60px;top:640px"></div>
<img class="ch" src="ch/wink-none.svg" style="left:470px;top:620px;width:460px">
<div class="note" style="top:1020px">정답은 <b class="hl" style="font-weight:900">X</b>! 증축 부분은<br><b style="font-weight:900">새로 취득한 것</b>으로 봐요</div>
{FT(3, True, '부동산납세과-931')}</div>""",
f"""<div class="c bg-navy">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">이렇게 나눠요</div><div class="h1" style="margin-top:8px">증축 건물 양도차익</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#2fa36b">①</div><div class="tx">토지<br>당초 매입가 중 토지 몫</div></div>
 <div class="row"><div class="ic" style="background:#e08a1e">②</div><div class="tx">남은 기존 건물<br>헐어 낸 몫은 빠져요</div></div>
 <div class="row"><div class="ic" style="background:#3a6fd8">③</div><div class="tx">증축 부분<br><span style="color:#2456b3">공사비·사용승인일</span></div></div>
</div>
{FT(4, True, '소득세법 제100조, 시행령 제162조')}</div>""",
f"""<div class="c bg-forest">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="font-size:34px;color:#fff3b0">증축 후 환산가액 가산세</div><div class="h1" style="margin-top:8px">숫자로 기억</div></div>
<div class="tiles" style="top:390px">
 <div class="tile t-blue"><div class="who">증축 면적</div><div class="amt" style="font-size:56px">85㎡ 초과</div></div>
 <div class="tile t-green"><div class="who">양도 시점</div><div class="amt" style="font-size:56px">5년 이내</div></div>
 <div class="tile t-orange"><div class="who">가산세</div><div class="amt">5%</div></div>
 <div class="tile t-violet"><div class="who">토지·건물 가액</div><div class="amt" style="font-size:56px">30% 차이</div></div>
</div>
<div class="abs" style="left:60px;right:60px;top:1060px;font-size:32px;font-weight:800;color:#fff">가산세는 산출세액이 없어도 붙어요</div>
{FT(5, True, '소득세법 제100조③·제114조의2')}</div>""",
f"""<div class="c dk bg-sky">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#1b5fa8">270㎡ 증축, 3년 뒤 양도 예시</div><div class="h1" style="font-size:62px;margin-top:6px">영수증이 없다면?</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>증축분 환산가액</small><b style="font-size:50px">1.5억</b></div><div class="op">×</div><div class="bx"><small>가산세율</small><b style="font-size:50px">5%</b></div></div>
<div class="total" style="top:610px"><small>환산취득가액 적용 가산세</small><b>750만 원</b><span>실제 공사비로 신고하면 없음</span></div>
<img class="ch" src="ch/smile-doc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e">공사 계약서·세금계산서<br><b style="color:#e0463c">꼭 보관하세요!</b></div>
{FT(6, True, '소득세법 제114조의2')}</div>""",
CTA('건물을 고치고 늘려서 파신다면,', '<span class="hl">공사비 증빙</span>부터 챙겨요!', '2027.01.01').replace('2026 Ver.', '2027 Ver.'),
]
