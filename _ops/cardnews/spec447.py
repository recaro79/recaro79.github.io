import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]
CTA = runpy.run_path(os.path.join(_D, 'cta.py'))['CTA']

NUM = 447
SERIES = '61'
SLUG = 'house-partially-expropriated-remaining-house-5-years-exemption'
CAT = '양도소득세'
DATE = '2027-01-01'
TITLE = '집이나 마당 일부가 도로 등 공익사업에 수용됐다면 — 수용된 부분은 보유·거주기간과 상관없이 1세대1주택 비과세, 남은 집과 땅도 수용일부터 5년 안에 파시면 비과세'
DESC = '1세대1주택자의 주택과 부수토지(사업인정 고시일 전 취득분)의 전부 또는 일부가 토지보상법 등에 따라 협의매수·수용되면 2년 보유·거주기간 제한 없이 1세대1주택 비과세가 적용되고, 그 양도일 또는 수용일부터 5년 이내에 양도하는 잔존주택과 부수토지도 포함됩니다(소득세법 시행령 제154조①2호가목, 국세청 서면-2016-부동산-3383, 서면-2016-부동산-4712). 12억 원 초과 고가주택 부분은 과세됩니다. 2027-01-01 현행 법령 기준.'
OGDESC = '소득세법 제89조①3호·제104조①, 시행령 제154조①2호가목·⑦, 국세청 서면-2016-부동산-3383·서면-2016-부동산-4712·서면-2019-부동산-3770'
TAGS = ['양도소득세', '1세대1주택', '수용', '토지보상', '잔존주택', '부산세무사']
ALTS = ['집 일부 수용 1세대1주택 비과세 (표지)', '마당 일부 수용 (상담 질문)', '수용 비과세 요건 (숫자 타일)', '잔존주택 5년 O·X 퀴즈', '비과세가 안 되는 경우 (목록)', '수용 비과세 예시 (계산 예시)', '집 일부 수용 (상담 안내)']

BODY = """<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
도로 확장이나 공원 조성 같은 공익사업 때문에 <b>마당 일부나 집 한쪽이 수용</b>되는 일이 생각보다 많습니다. 산 지 얼마 안 된 집인데 보상금을 받게 되면 "2년도 안 됐는데 양도소득세를 내야 하나", "남은 집을 팔 때는 어떻게 되나" 걱정이 되시지요. 이런 경우를 위해 세법이 따로 마련해 둔 <b>1세대1주택 비과세 특례</b>를 정리해 드립니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li>1세대1주택자의 집과 그 부수토지(<b>사업인정 고시일 전에 취득</b>한 것)의 <b>전부 또는 일부가 공익사업으로 수용</b>되면, <b>2년 보유·거주기간을 따지지 않고</b> 1세대1주택 비과세가 적용됩니다(소득세법 시행령 제154조①2호가목).</li><li>수용되고 <b>남은 집과 땅</b>도 <b>수용일부터 5년 안에</b> 파시면 같은 비과세를 받습니다. 집은 전부 수용되고 땅만 남은 경우도 같습니다(국세청 서면-2016-부동산-3383, 서면-2016-부동산-4712).</li><li>다만 양도가액(실지거래가액 합계)이 <b>12억 원을 넘는 고가주택</b>은 넘는 부분만큼 과세되고, <b>사업인정 고시일 이후에 산</b> 집·땅은 이 특례를 받을 수 없습니다.</li></ol>
<div class="small" style="margin-top:8px">(소득세법 제89조①3호, 시행령 제154조①·⑦ / 2027-01-01 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"재작년 가을에 단독주택을 샀는데, 작년에 도로 확장 공사로 마당 일부가 수용돼 보상금을 받았습니다. 집이 도로에 바짝 붙어 버려서 남은 집도 팔려고 해요. 아직 2년이 안 됐는데 세금이 나오나요?"</div>

<h2>1. 법은 이렇게 정하고 있습니다</h2>
<div class="tbl"><table>
<tr><th>조문</th><th>내용</th></tr>
<tr><td>소득세법 제89조①3호</td><td>1세대1주택과 주택부수토지의 양도소득은 비과세. 단, 양도 당시 실지거래가액 합계가 <b>12억 원을 넘는 고가주택은 제외</b></td></tr>
<tr><td>소득세법 시행령 제154조① 본문</td><td>원칙: 양도일 현재 국내 1주택, <b>2년 이상 보유</b>(취득 당시 조정대상지역이면 보유기간 중 <b>2년 이상 거주</b>)</td></tr>
<tr><td>소득세법 시행령 제154조① 단서·2호가목</td><td>양도일 현재 국내 1주택인 1세대의 주택과 부수토지(<b>사업인정 고시일 전 취득분</b>)의 전부 또는 일부가 토지보상법에 따른 <b>협의매수·수용</b>, 그 밖의 법률에 따라 수용되면 <b>보유기간·거주기간 제한 없음</b></td></tr>
<tr><td>같은 호 후단</td><td>그 양도일 또는 수용일부터 <b>5년 이내에 양도하는 잔존주택과 그 부수토지</b>도 포함</td></tr>
<tr><td>소득세법 시행령 제154조⑦ 후단</td><td>비과세 부수토지 면적(도시지역 3배·5배, 그 밖 10배)을 따질 때, 부수토지가 수용되면 <b>사업인정 고시일 전날 현재의 용도지역</b>을 적용</td></tr>
</table></div>

<h2>2. 국세청은 이렇게 봅니다</h2>
<div class="tbl"><table>
<tr><th>해석</th><th>내용</th></tr>
<tr><td>서면-2016-부동산-3383<br>(2016.7.12.)</td><td>1세대1주택인 주택과 부수토지의 전부 또는 일부가 수용되는 경우, <b>수용일부터 5년 이내에 양도하는 잔존토지와 잔존주택</b>에 대해서도 1세대1주택 비과세 특례 적용(서면-2019-부동산-3770에서 같은 취지 재확인)</td></tr>
<tr><td>서면-2016-부동산-4712<br>(2016.12.30.)</td><td>주택과 부수토지의 일부가 2013.2.14. 이전에 수용되고 잔존주택·부수토지를 2013.2.15. 이후 양도하면 개정된 <b>5년</b> 기간 적용</td></tr>
<tr><td>서면-2017-부동산-1838<br>(2017.9.13.)</td><td>1세대1주택인 <b>주택이 수용</b>되는 경우 그 수용일부터 5년 이내에 양도하는 <b>그 부수토지</b>도 1세대1주택 비과세 적용(서면-2016-부동산-4712 인용)</td></tr>
</table></div>

<h2>3. 가상 사례로 보면</h2>
<p>부산(조정대상지역 아님)의 단독주택을 2025년 8월에 사서, 2026년 3월 도로 확장 <b>사업인정 고시</b>가 난 뒤 2026년 11월 마당 일부가 수용되었고, 남은 집은 2027년 3월에 파신다고 가정합니다. 두 번 모두 <b>보유기간이 2년 미만</b>이라 특례가 없다면 주택 단기세율 <b>60%</b>(소득세법 제104조①2호)가 적용됩니다.</p>
<div class="tbl"><table>
<tr><th>구분</th><th>양도차익(가정)</th><th>특례가 없다면(지방소득세 포함)</th><th>특례 적용</th></tr>
<tr><td>2026년 마당 일부 수용</td><td>3,000만 원</td><td>(3,000만 − 기본공제 250만) × 60% × 1.1 = <b>1,815만 원</b></td><td><b>비과세</b></td></tr>
<tr><td>2027년 남은 집 양도<br>(수용일부터 5년 이내)</td><td>1억 원</td><td>(1억 − 250만) × 60% × 1.1 = <b>6,435만 원</b></td><td><b>비과세</b></td></tr>
<tr><td colspan="2"><b>합계</b></td><td><b>8,250만 원</b></td><td><b>0원</b></td></tr>
</table></div>
<p class="small">※ 가상 사례입니다. 필요경비·장기보유특별공제는 빼고 단순화했고, 양도 당시 실지거래가액 합계가 12억 원 이하이며 양도일 현재 1세대1주택이라고 가정했습니다. 양도 시점마다 1세대1주택 요건을 따로 확인해야 합니다.</p>

<h2>4. 이런 점을 꼭 확인하세요</h2>
<ul>
<li><b>사업인정 고시일 전에 취득</b>한 집·땅이어야 합니다. 사업이 고시된 뒤에 산 집은 이 특례(보유·거주기간 면제)를 받을 수 없습니다.</li>
<li>남은 집·땅은 <b>수용일부터 5년 안에</b> 파셔야 합니다. 5년이 지나면 일반 1세대1주택 요건(2년 보유 등)으로 다시 따집니다.</li>
<li>양도가액 합계가 <b>12억 원을 넘으면</b> 넘는 부분 비율만큼은 과세됩니다.</li>
<li>다른 주택이 있어 <b>양도일 현재 1주택이 아니면</b> 이 특례가 아니라 일시적 2주택 등 다른 규정을 봐야 합니다(<a href="/column/04-temporary-two-house.html">칼럼 04</a>).</li>
<li>집이 아닌 <b>땅(농지·나대지 등)</b>이 수용된 경우의 감면은 <a href="/column/83-expropriation-land-tax-reduction.html">칼럼 83</a>, 보상금을 소송으로 더 받은 경우는 <a href="/column/443-expropriation-compensation-increase-lawsuit-amended-return.html">칼럼 443</a>을 참고하세요.</li>
<li>비과세라도 주택 양도가액이 12억 원을 넘는 경우 등은 신고가 필요하니, 보상금을 받으시면 한 번 점검받으시는 것이 안전합니다.</li>
</ul>

<h2>5. 챙겨 두실 것</h2>
<ul class="check">
<li>☐ 집·땅의 <b>매매계약서와 등기사항증명서</b>(취득일 확인)</li>
<li>☐ 공익사업의 <b>사업인정 고시일</b>이 나온 고시문·보상 안내문</li>
<li>☐ 협의 보상 계약서 또는 수용재결서(<b>수용일</b>·보상금액)</li>
<li>☐ 세대원 모두의 주택 보유 현황(주민등록등본 포함)</li>
</ul>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>보상 계약서·재결서</td><td>수용일, 수용 면적, 보상금</td></tr>
<tr><td>사업인정 고시문</td><td>고시일과 취득일 선후</td></tr>
<tr><td>남은 집 매매 계획</td><td>수용일부터 5년 이내인지, 양도가액 12억 원 기준</td></tr>
</table></div>
""" + _CTA

BASIS = '2027.01.01 현행 법령 기준'
def HD(): return '<div class="ver">2027 Ver.</div><div class="brand"><img src="mark.png">세무법인 인성</div>'
def FT(n, basis=True, law=''): return (f'<div class="basis">{law + " · " if law else ""}{BASIS}</div>' if basis else '') + f'<div class="pg">{n} / 7</div>'

CARDS = [
f"""<div class="c bg-forest">{HD()}
<div class="bokeh" style="left:100px;top:230px;width:110px;height:110px;background:#ffe3b0;opacity:.25"></div>
<div class="bokeh" style="left:850px;top:270px;width:90px;height:90px;background:#cfe8ff;opacity:.3"></div>
<div class="cv-glow"></div>
<img class="ch" src="ch/wow-doc.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">집 일부가 도로로 수용됐다면</div><div class="t">2년 안 돼도<br>비과세 돼요</div><div class="series">양도세 절세 series {SERIES}편</div></div>
{FT(1, False)}</div>""",
f"""<div class="c dk bg-sky">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#1b5fa8">고객님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:840px"><div class="who">김○○ 고객님</div><div class="say">산 지 1년 만에<br>마당이 도로로 수용됐어요.<br><span class="mk">양도세 나오나요?</span></div></div>
<div class="bub r" style="right:60px;top:690px;width:680px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">1세대1주택이면<br><span class="hl">보유기간 안 따져요</span></div></div>
<img class="ch" src="ch/smile-thumb.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#1b5fa8">요건 보기 →</div>
{FT(2, False)}</div>""",
f"""<div class="c bg-navy">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">공익사업 수용 특례</div><div class="h1" style="margin-top:8px">숫자로 보면</div></div>
<div class="tiles" style="top:390px">
 <div class="tile t-green"><div class="who">보유기간</div><div class="amt" style="font-size:54px">제한 없음</div></div>
 <div class="tile t-blue"><div class="who">거주기간</div><div class="amt" style="font-size:54px">제한 없음</div></div>
 <div class="tile t-orange"><div class="who">남은 집·땅</div><div class="amt" style="font-size:54px">5년 안</div></div>
 <div class="tile t-red"><div class="who">고가주택 과세</div><div class="amt" style="font-size:54px">12억 초과</div></div>
</div>
<div class="abs" style="left:60px;right:60px;top:1060px;font-size:32px;font-weight:800;color:#fff">사업인정 고시일 전에 산 집·땅만 해당</div>
{FT(3, True, '소득세법 시행령 제154조①2호가목')}</div>""",
f"""<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:58px;font-weight:900;line-height:1.3;letter-spacing:-2px">마당만 수용되고<br>남은 집을 3년 뒤 팔면,<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">남은 집도 비과세?</span></div>
<div class="ox o" style="left:60px;top:640px"></div>
<img class="ch" src="ch/wink-none.svg" style="left:470px;top:620px;width:460px">
<div class="note" style="top:1020px">정답은 <b class="hl" style="font-weight:900">O</b>! 수용일부터<br><b style="font-weight:900">5년 안</b>에 팔면 포함돼요</div>
{FT(4, True, '국세청 서면-2016-부동산-3383')}</div>""",
f"""<div class="c bg-sunset">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">이럴 땐 주의</div><div class="h1" style="margin-top:8px">특례가 안 돼요</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#e0463c">①</div><div class="tx">사업인정 고시 뒤에<br><span style="color:#c0392b">산 집·땅</span></div></div>
 <div class="row"><div class="ic" style="background:#f08c2e">②</div><div class="tx">수용일부터 5년이<br><span style="color:#c0392b">지난 뒤 판 남은 집</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">③</div><div class="tx">양도가액 12억 원 초과분<br><span style="color:#1b5fa8">넘는 부분은 과세</span></div></div>
</div>
{FT(5, True, '소득세법 제89조①3호, 시행령 제154조①')}</div>""",
f"""<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">보유 2년 미만, 수용 + 남은 집 양도 (가상)</div><div class="h1" style="font-size:62px;margin-top:6px">아끼는 세금은?</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>마당 수용분</small><b style="font-size:50px">1,815만</b></div><div class="op">+</div><div class="bx"><small>남은 집</small><b style="font-size:50px">6,435만</b></div></div>
<div class="total" style="top:610px"><small>단기세율 60%였다면 낼 세금</small><b>8,250만 원 → 0원</b><span>지방소득세 포함, 양도차익 3천만·1억 가정</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e">팔 때마다<br><b style="color:#e0463c">1세대1주택인지 확인</b></div>
{FT(6, True, '소득세법 제104조①2호')}</div>""",
CTA('집 일부가 수용되셨다면,', '<span class="hl">남은 집 매도 시기</span>도 함께!', '2027.01.01').replace('2026 Ver.', '2027 Ver.'),
]
