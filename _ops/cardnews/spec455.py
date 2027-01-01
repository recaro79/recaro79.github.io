import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]
CTA = runpy.run_path(os.path.join(_D, 'cta.py'))['CTA']

NUM = 455
SERIES = '63'
SLUG = 'two-property-sales-same-year-aggregated-progressive-rate'
CAT = '양도소득세'
DATE = '2027-01-01'
TITLE = '한 해에 땅·건물을 두 건 이상 파신다면 — 양도소득금액을 합산해 누진세율을 적용하고 기본공제 250만 원도 한 번뿐, 두 번째 예정신고 때 합산하지 않았다면 5월 확정신고 필수, 해를 나눠 파시면 세금이 달라집니다'
DESC = '같은 과세기간에 토지·건물 등을 둘 이상 양도하면 양도소득 산출세액은 과세표준 합계액에 기본세율을 적용한 세액과 자산별 세액 합계 중 큰 금액으로 합니다(소득세법 제104조⑤). 양도소득 기본공제 250만 원은 소득 그룹별로 연 1회이며 먼저 양도한 자산부터 공제합니다(제103조). 누진세율 자산의 예정신고를 2회 이상 하면서 합산 신고하지 않았거나 합산으로 세액이 달라지면 다음 해 5월 확정신고를 해야 합니다(제107조②, 제110조④, 시행령 제173조⑤). 2027-01-01 현행 법령 기준.'
OGDESC = '소득세법 제55조①·제102조·제103조·제104조①⑤·제107조②·제110조④, 시행령 제173조⑤'
TAGS = ['양도소득세', '합산과세', '누진세율', '확정신고', '양도시기', '부산세무사']
ALTS = ['같은 해 두 건 양도 합산 (표지)', '두 필지 매도 (상담 질문)', '합산 과세 규칙 (목록)', '예정신고만 하면 끝 O·X 퀴즈', '같은 해 vs 해를 나눠 (숫자 타일)', '합산 세액 차이 (계산 예시)', '여러 건 양도 (상담 안내)']

BODY = """<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
땅 두 필지나 상가 두 칸처럼 부동산을 여러 건 파실 계획이라면 <b>언제 파시느냐</b>가 세금에 큰 영향을 줍니다. 양도소득세는 <b>1월 1일부터 12월 31일까지 한 해 단위</b>로 양도소득을 모아 누진세율을 적용하기 때문입니다. 같은 해에 두 건을 파시면 세율 구간이 올라가고, 예정신고만 하고 끝내셨다가 <b>확정신고를 놓쳐 가산세</b>를 내시는 경우도 있습니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li>같은 해에 토지·건물 등을 <b>두 건 이상</b> 파시면 양도소득을 <b>합산</b>해 누진세율(6~45%)을 적용합니다. 정확히는 <b>합산 세액과 자산별 세액 합계 중 큰 금액</b>입니다(소득세법 제104조⑤).</li><li>양도소득 기본공제 <b>250만 원은 한 해에 한 번</b>뿐이고, 먼저 판 자산부터 공제합니다(제103조). 해를 나눠 파시면 해마다 250만 원씩 받습니다.</li><li>두 번째 예정신고 때 <b>앞의 양도와 합산해 신고하지 않으셨다면</b> 다음 해 <b>5월 확정신고</b>를 꼭 하셔야 합니다(제110조④, 시행령 제173조⑤).</li></ol>
<div class="small" style="margin-top:8px">(소득세법 제103조·제104조·제107조·제110조, 시행령 제173조⑤ / 2027-01-01 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"아버지께 물려받은 땅 두 필지를 정리하려고 합니다. 3월에 한 필지, 10월에 한 필지 팔 생각인데, 각각 예정신고만 하면 되나요? 내년 초로 하나를 미루면 달라지나요?"</div>

<h2>1. 법은 이렇게 정하고 있습니다</h2>
<div class="tbl"><table>
<tr><th>조문</th><th>내용</th></tr>
<tr><td>소득세법 제104조⑤</td><td>한 과세기간에 토지·건물·부동산에 관한 권리·기타자산을 <b>둘 이상</b> 양도하면, ① 과세표준 <b>합계액에 기본세율(제55조①)</b>을 적용한 세액과 ② <b>자산별 세액의 합계</b> 중 <b>큰 것</b>을 산출세액으로 함</td></tr>
<tr><td>소득세법 제103조①②</td><td>기본공제는 소득 그룹별로 <b>연 250만 원</b>. 감면소득 외의 소득에서 먼저, 그중에서는 <b>먼저 양도한 자산</b>부터 공제</td></tr>
<tr><td>소득세법 제107조②</td><td>같은 해 누진세율 자산의 예정신고를 <b>2회 이상</b> 할 때 이미 신고한 소득과 <b>합산하여</b> 두 번째 예정신고를 할 수 있음</td></tr>
<tr><td>소득세법 제110조④ 단서, 시행령 제173조⑤</td><td>예정신고를 했더라도 ① 2회 이상 예정신고하면서 <b>합산 신고하지 않은 경우</b> ② 기본공제 순서 ③ 제104조⑤ 적용으로 <b>당초 세액이 달라지는 경우</b> 등에는 <b>확정신고</b>를 해야 함</td></tr>
<tr><td>소득세법 제110조①</td><td>확정신고 기한: 양도한 해의 <b>다음 해 5월 1일~5월 31일</b></td></tr>
</table></div>

<h2>2. 가상 사례로 보면</h2>
<p>보유기간 2년이 넘은 토지 두 필지(비사업용 토지 아님)를 팔아, 장기보유특별공제를 뺀 양도소득금액이 <b>각 8천만 원</b>이라고 가정합니다.</p>
<div class="tbl"><table>
<tr><th>구분</th><th>과세표준</th><th>산출세액</th><th>지방소득세 포함</th></tr>
<tr><td>① <b>같은 해</b>에 두 필지 양도</td><td>1억6천만 − 250만 = 1억5,750만 원</td><td>3,706만 + 750만 × 38% = <b>3,991만 원</b></td><td><b>4,390만 1천 원</b></td></tr>
<tr><td>② <b>해를 나눠</b> 한 필지씩 양도</td><td>해마다 8천만 − 250만 = 7,750만 원</td><td>(624만 + 2,750만 × 24%) × 2 = <b>2,568만 원</b></td><td><b>2,824만 8천 원</b></td></tr>
<tr><td colspan="3"><b>차이</b></td><td><b>약 1,565만 원</b></td></tr>
</table></div>
<p class="small">※ 가상 사례입니다. 실제 세액은 취득가액·필요경비·보유기간(장기보유특별공제)·비사업용 토지 여부 등에 따라 달라집니다. 양도시기는 원칙적으로 <b>잔금 청산일</b>(그 전에 등기하면 등기접수일)이라 계약일이 아니라 잔금일이 어느 해인지가 기준입니다.</p>

<h2>3. 이런 점을 꼭 확인하세요</h2>
<ul>
<li>해를 나누시려면 <b>잔금일</b>을 조정하셔야 합니다. 계약을 12월에 해도 잔금이 다음 해 1월이면 다음 해 양도입니다(양도시기는 <a href="/column/96-transfer-acquisition-date.html">칼럼 96</a>).</li>
<li>같은 해에 <b>손해 본 부동산</b>이 있다면 양도차손은 같은 그룹 안에서 이익과 통산됩니다. 이럴 땐 오히려 같은 해에 파는 것이 유리할 수 있습니다(<a href="/column/99-capital-loss-offset.html">칼럼 99</a>).</li>
<li><b>1세대1주택 비과세</b>로 세금이 없는 주택은 이 합산에 들어가지 않지만, 12억 원 초과 고가주택의 과세분은 합산됩니다.</li>
<li>두 번째 예정신고를 하실 때 <b>첫 번째 양도와 합산해 신고</b>하시면 5월 확정신고를 따로 하지 않아도 되는 경우가 많습니다. 어떻게 하셨는지 꼭 기억해 두세요.</li>
<li>확정신고를 빠뜨리면 <b>과소신고·납부지연 가산세</b>가 붙습니다(<a href="/column/257-tax-penalty-basics-nonfiling-underreporting.html">칼럼 257</a>).</li>
</ul>

<h2>4. 챙겨 두실 것</h2>
<ul class="check">
<li>☐ 파실 부동산 목록과 <b>예상 잔금일</b></li>
<li>☐ 각 부동산의 취득가액·필요경비 증빙</li>
<li>☐ 이미 한 <b>예정신고서</b>(합산 신고 여부 확인)</li>
<li>☐ 손해가 날 부동산이 있는지 여부</li>
</ul>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>매매계약서(예정)</td><td>잔금일과 양도 연도</td></tr>
<tr><td>취득 관련 서류</td><td>취득가액, 보유기간, 필요경비</td></tr>
<tr><td>그해 다른 양도 내역</td><td>합산 대상, 양도차손 여부</td></tr>
</table></div>
""" + _CTA

BASIS = '2027.01.01 현행 법령 기준'
def HD(): return '<div class="ver">2027 Ver.</div><div class="brand"><img src="mark.png">세무법인 인성</div>'
def FT(n, basis=True, law=''): return (f'<div class="basis">{law + " · " if law else ""}{BASIS}</div>' if basis else '') + f'<div class="pg">{n} / 7</div>'

CARDS = [
f"""<div class="c bg-sunset">{HD()}
<div class="bokeh" style="left:90px;top:220px;width:120px;height:120px;background:#ffe3b0;opacity:.3"></div>
<div class="bokeh" style="left:860px;top:260px;width:90px;height:90px;background:#ffd1dc;opacity:.3"></div>
<div class="cv-glow"></div>
<img class="ch" src="ch/smile-magnify.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">부동산 두 건, 언제 팔까?</div><div class="t">같은 해에 팔면<br>합산해서 세금 매겨요</div><div class="series">양도세 절세 series {SERIES}편</div></div>
{FT(1, False)}</div>""",
f"""<div class="c dk bg-sky">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#1b5fa8">고객님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:840px"><div class="who">정○○ 고객님</div><div class="say">땅 두 필지를 3월·10월에<br>팔려고 해요.<br><span class="mk">예정신고만 하면 되죠?</span></div></div>
<div class="bub r" style="right:60px;top:690px;width:680px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">같은 해면 <span class="hl">합산</span>!<br>5월 확정신고도 챙기세요</div></div>
<img class="ch" src="ch/wow-none.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#1b5fa8">규칙 보기 →</div>
{FT(2, False)}</div>""",
f"""<div class="c bg-navy">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">한 해에 여러 건 양도</div><div class="h1" style="margin-top:8px">이렇게 계산해요</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#e0463c">①</div><div class="tx">양도소득금액을 합산해<br><span style="color:#c0392b">누진세율 적용</span></div></div>
 <div class="row"><div class="ic" style="background:#f08c2e">②</div><div class="tx">기본공제 250만 원은<br><span style="color:#c0392b">한 해에 한 번만</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">③</div><div class="tx">손해 본 부동산이 있으면<br><span style="color:#1f8a57">이익과 통산</span></div></div>
</div>
{FT(3, True, '소득세법 제102조·제103조·제104조⑤')}</div>""",
f"""<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:58px;font-weight:900;line-height:1.3;letter-spacing:-2px">같은 해 두 건을 팔고<br>따로따로 예정신고,<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">그걸로 끝이다?</span></div>
<div class="ox x" style="left:60px;top:640px"></div>
<img class="ch" src="ch/smile-doc.svg" style="left:470px;top:620px;width:460px">
<div class="note" style="top:1020px">정답은 <b class="hl" style="font-weight:900">X</b>! 합산하지 않았다면<br><b style="font-weight:900">다음 해 5월 확정신고</b> 필수예요</div>
{FT(4, True, '소득세법 제110조④, 시행령 제173조⑤')}</div>""",
f"""<div class="c bg-forest">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:34px">양도소득금액 각 8천만 원 (가상)</div><div class="h1" style="margin-top:8px">언제 파느냐에 따라</div></div>
<div class="tiles" style="top:390px">
 <div class="tile t-red"><div class="who">같은 해 두 건</div><div class="amt" style="font-size:50px">4,390만</div></div>
 <div class="tile t-green"><div class="who">해를 나눠서</div><div class="amt" style="font-size:50px">2,825만</div></div>
 <div class="tile t-orange"><div class="who">적용 세율 구간</div><div class="amt" style="font-size:50px">38%</div></div>
 <div class="tile t-blue"><div class="who">나눠 팔 때</div><div class="amt" style="font-size:50px">24%</div></div>
</div>
<div class="abs" style="left:60px;right:60px;top:1060px;font-size:32px;font-weight:800;color:#fff">지방소득세 포함, 양도 연도는 잔금일 기준</div>
{FT(5, True, '소득세법 제55조①·제104조')}</div>""",
f"""<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">두 필지 양도 (가상)</div><div class="h1" style="font-size:62px;margin-top:6px">해를 나누면?</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>같은 해</small><b style="font-size:50px">4,390만</b></div><div class="op">−</div><div class="bx"><small>해를 나눠</small><b style="font-size:50px">2,825만</b></div></div>
<div class="total" style="top:610px"><small>줄어드는 세금</small><b>약 1,565만 원</b><span>기본공제 250만 원도 해마다 받아요</span></div>
<img class="ch" src="ch/wink-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e">계약 전에<br><b style="color:#e0463c">잔금일부터 정하세요</b></div>
{FT(6, True, '소득세법 제103조·제104조⑤')}</div>""",
CTA('부동산 여러 건을 파신다면,', '<span class="hl">잔금일</span>부터 함께 정해요!', '2027.01.01').replace('2026 Ver.', '2027 Ver.'),
]
