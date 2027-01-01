import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]
CTA = runpy.run_path(os.path.join(_D, 'cta.py'))['CTA']

NUM = 467
SERIES = '33'
SLUG = 'nonresident-child-domestic-then-overseas-gift-no-aggregation'
CAT = '증여세'
DATE = '2027-01-01'
TITLE = '해외에 사는 자녀에게 국내 재산을 준 뒤 해외 재산을 또 주셨다면 — 국내분(상증법)과 해외분(국조법)은 10년 합산하지 않는다는 조세심판원 결정이 나왔습니다'
DESC = '거주자인 부모가 비거주자 자녀에게 국내 부동산을 증여(상속세 및 증여세법, 수증자 납부)한 뒤 10년 안에 국외 부동산을 증여(국제조세조정에 관한 법률, 증여자 납부)한 사안에서, 처분청은 10년 합산(상증법 제47조② 준용)해 과세했으나 조세심판원은 두 증여세가 법적 근거·납세의무자·재산 범위가 다른 별개 규율이므로 국내분을 합산할 수 없다고 결정했습니다(조심 2026소1527, 2026.8.18.). 현행 국조법 제35조. 2027-01-01 현행 법령 기준.'
OGDESC = '국제조세조정에 관한 법률 제35조, 상속세 및 증여세법 제4조의2①·제47조②·제53조·제58조, 조심 2026소1527·조심 2014중4548'
TAGS = ['증여세', '비거주자', '해외자녀증여', '국외증여', '10년합산', '부산세무사']
ALTS = ['해외 자녀 국내·국외 증여 합산 (표지)', '해외 자녀 증여 문의 (상담 질문)', '국내·국외 증여 합산 O·X 퀴즈', '누가 내나 (목록)', '합산 여부 핵심 (숫자 타일)', '합산 여부 세액 비교 (계산 예시)', '해외 자녀 증여 (상담 안내)']

BODY = """<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
해외에 사는 자녀(비거주자)에게 재산을 주실 때는 <b>어떤 재산이냐</b>에 따라 적용되는 법과 세금을 내는 사람이 달라집니다. 국내 재산은 자녀가 상속세 및 증여세법에 따라, 해외 재산은 부모가 국제조세조정에 관한 법률에 따라 냅니다. 그렇다면 둘을 10년 안에 나눠 주면 합산될까요? 2026년 8월 조세심판원이 <b>"합산하지 않는다"</b>고 결정했습니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li>비거주자 자녀가 받은 <b>국내 재산</b>은 자녀가 증여세를 내고(상증법 제4조의2①2호), 거주자 부모가 비거주자에게 준 <b>국외 재산</b>은 <b>부모(증여자)</b>가 증여세를 냅니다(국조법 제35조②).</li><li>국내 부동산을 먼저 주고 10년 안에 해외 부동산을 준 사안에서, 세무서가 두 증여를 합산해 과세했으나 조세심판원은 <b>합산할 수 없다</b>며 취소했습니다(조심 2026소1527, 2026.8.18.).</li><li>해외 재산을 먼저 주고 국내 재산을 나중에 준 경우에도 해외분은 합산 대상에서 빠진다고 본 결정이 있습니다(조심 2014중4548).</li></ol>
<div class="small" style="margin-top:8px">(국제조세조정에 관한 법률 제35조, 상속세 및 증여세법 제4조의2·제47조·제53조 / 2027-01-01 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"미국 사는 딸에게 몇 년 전 국내 아파트를 증여했고, 이번에 제 명의 미국 집도 딸에게 넘기려 합니다. 10년 안이라 예전 증여와 합쳐서 세금이 더 나오나요?"</div>

<h2>1. 법은 이렇게 정하고 있습니다</h2>
<div class="tbl"><table>
<tr><th>조문</th><th>내용</th></tr>
<tr><td>상속세 및 증여세법 제4조의2①2호</td><td>수증자가 <b>비거주자</b>이면 <b>국내에 있는</b> 증여재산에 대해 수증자가 증여세 납부</td></tr>
<tr><td>국제조세조정에 관한 법률 제35조②③</td><td><b>거주자가 비거주자에게 국외 재산</b>을 증여하면 <b>증여자</b>가 증여세 납부. 수증자가 특수관계인이 아니고 외국에서 증여세가 부과되면 면제(자녀는 특수관계인이라 면제 안 됨)</td></tr>
<tr><td>국조법 제35조⑥</td><td>이 경우 상증법 제47조(과세가액·10년 합산), 제53조(증여재산공제), 제56조(세율) 등을 <b>준용</b></td></tr>
<tr><td>상속세 및 증여세법 제47조②</td><td>증여일 전 10년 안에 동일인(직계존속이면 그 배우자 포함)에게서 받은 증여재산가액 합계가 1천만 원 이상이면 과세가액에 가산</td></tr>
<tr><td>상속세 및 증여세법 제53조</td><td>증여재산공제는 <b>거주자</b>가 증여받은 경우에만 적용 — 비거주자 자녀는 공제 없음</td></tr>
</table></div>

<h2>2. 조세심판원은 이렇게 봤습니다</h2>
<div class="tbl"><table>
<tr><th>결정</th><th>내용</th></tr>
<tr><td>조심 2026소1527<br>(2026.8.18., 취소)</td><td>부모가 2011년 비거주자 자녀에게 <b>국내 부동산</b>을 증여(자녀가 상증법으로 신고·납부), 2020년 <b>미국 소재 주택</b>을 증여(부모가 국조법으로 신고·납부). 세무서는 국내분을 10년 합산해 추가 과세(처분청은 국세청 해석 서면-2020-상속증여-1044를 제시).<br>심판원: 상증법상 증여세와 국조법상 증여세는 <b>법적 근거·납세의무자·재산 범위가 다른 별개의 규율</b>이므로, 국조법이 상증법 제47조를 준용하더라도 합산되는 종전 증여재산은 국조법 과세대상이어야 함. 국외분을 먼저 증여한 경우 합산에서 빠지는 것과 비교해 <b>증여 순서만으로 세금이 달라지면 조세평등·실질과세 원칙에 어긋남</b> → 합산 과세 취소</td></tr>
<tr><td>조심 2014중4548<br>(2015.4.16.)</td><td>국외 부동산을 먼저 증여한 뒤 국내 부동산을 증여한 경우, 먼저 증여한 국외 부동산은 상증법 제47조②의 합산 대상에서 제외(위 결정에서 인용)</td></tr>
</table></div>
<p class="small">※ 조세심판원 결정은 해당 사건에 대한 판단이며, 세무서가 처음부터 이 결정대로 처리한다는 보장은 없습니다. 처분청이 국세청 해석을 근거로 합산한 사안이었으므로, 신고 전에 사실관계와 최신 해석·결정을 함께 검토하시는 것이 좋습니다.</p>

<h2>3. 가상 사례로 보면</h2>
<p>2020년 비거주자 자녀에게 국내 아파트 3억 원 증여(증여재산공제 없음), 2026년 같은 자녀에게 해외 주택 4억 원 증여. 신고세액공제(3%) 적용 전 산출세액 기준입니다.</p>
<div class="tbl"><table>
<tr><th>구분</th><th>합산하는 경우<br>(세무서 당초 처분 방식)</th><th>합산하지 않는 경우<br>(심판원 결정 방식)</th></tr>
<tr><td>2026년 증여 과세가액</td><td>4억 + 종전 3억 = 7억 원</td><td>4억 원</td></tr>
<tr><td>산출세액</td><td>1억 5,000만 원</td><td>7,000만 원</td></tr>
<tr><td>종전 증여 납부세액공제</td><td>− 5,000만 원</td><td>—</td></tr>
<tr><td><b>2026년 증여분 세액</b></td><td><b>1억 원</b></td><td><b>7,000만 원</b></td></tr>
</table></div>
<p>차이는 <b>3,000만 원</b>입니다. 해외분 증여세는 부모님이 납부하십니다.</p>
<p class="small">※ 가상 사례입니다. 해외 재산은 소재 국가의 증여 당시 시가로 평가하며(국조법 제35조④), 외국에서 낸 증여세는 공제될 수 있습니다(제35조⑤). 세율: 상증법 제26조·제56조.</p>

<h2>4. 이런 점을 꼭 확인하세요</h2>
<ul>
<li>자녀가 <b>비거주자</b>인지(국내 주소·183일 거소 여부)부터 판단합니다. 거주자 자녀라면 국내·해외 재산 모두 상증법으로 자녀가 내고 10년 합산됩니다.</li>
<li><b>국내 재산끼리</b>는 비거주자 자녀라도 10년 합산됩니다.</li>
<li>해외 재산 증여는 <b>부모님 주소지 세무서</b>에 부모님 명의로 신고합니다(증여일이 속한 달 말일부터 3개월).</li>
<li>해외 자녀 증여 기본 내용은 <a href="/column/85-gift-to-nonresident-child.html">칼럼 85</a>를 참고하세요.</li>
</ul>

<h2>5. 챙겨 두실 것</h2>
<ul class="check">
<li>☐ 자녀의 비거주자 증빙(해외 거주 증명, 출입국 기록, 국적·영주권)</li>
<li>☐ 지난 10년 증여 내역과 그때 신고서(국내분·국외분 구분)</li>
<li>☐ 해외 재산의 증여 당시 시가 자료(감정·매매사례), 외국 증여세 납부 자료</li>
</ul>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>종전 증여세 신고서</td><td>증여일, 재산 소재지, 납부자</td></tr>
<tr><td>해외 재산 등기·평가 자료</td><td>시가, 소재 국가</td></tr>
<tr><td>자녀 거주 자료</td><td>거주자·비거주자 판정</td></tr>
</table></div>
""" + _CTA

BASIS = '2027.01.01 현행 법령 기준'
def HD(): return '<div class="ver">2027 Ver.</div><div class="brand"><img src="mark.png">세무법인 인성</div>'
def FT(n, basis=True, law=''): return (f'<div class="basis">{law + " · " if law else ""}{BASIS}</div>' if basis else '') + f'<div class="pg">{n} / 7</div>'

CARDS = [
f"""<div class="c bg-night">{HD()}
<div class="bokeh" style="left:90px;top:220px;width:120px;height:120px;background:#c4e0f2;opacity:.3"></div>
<div class="bokeh" style="left:860px;top:260px;width:90px;height:90px;background:#ffe3b0;opacity:.25"></div>
<div class="cv-glow"></div>
<img class="ch" src="ch/wow-wave.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">해외 사는 자녀에게 두 번 증여</div><div class="t">국내분·해외분,<br>합산 안 해요</div><div class="series">증여세 절세 series {SERIES}편</div></div>
{FT(1, False)}</div>""",
f"""<div class="c dk bg-cream">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#8a5a12">고객님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:840px"><div class="who">정○○ 고객님</div><div class="say">미국 사는 딸에게<br>국내 아파트 준 뒤<br><span class="mk">미국 집도 주면 합산돼요?</span></div></div>
<div class="bub r" style="right:60px;top:690px;width:680px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">심판원은<br><span class="hl">합산 안 한다</span>고 봤어요</div></div>
<img class="ch" src="ch/smile-thumb.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#8a5a12">퀴즈로 확인 →</div>
{FT(2, False)}</div>""",
f"""<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:58px;font-weight:900;line-height:1.3;letter-spacing:-2px">해외 자녀에게 준<br>국내 재산·해외 재산은<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">10년 합산된다?</span></div>
<div class="ox x" style="left:60px;top:640px"></div>
<img class="ch" src="ch/wink-none.svg" style="left:470px;top:620px;width:460px">
<div class="note" style="top:1020px">정답은 <b class="hl" style="font-weight:900">X</b>! 근거 법이 달라<br><b style="font-weight:900">합산하지 않아요</b>(심판원)</div>
{FT(3, True, '조심 2026소1527')}</div>""",
f"""<div class="c bg-navy">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">비거주자 자녀에게 증여</div><div class="h1" style="margin-top:8px">누가 세금을 내나요?</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#3d8bff">①</div><div class="tx">국내 재산<br><span style="color:#1b5fa8">자녀가 납부(상증법)</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">②</div><div class="tx">해외 재산<br><span style="color:#1f8a57">부모가 납부(국조법)</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">증여재산공제<br><span style="color:#c0392b">비거주자는 0원</span></div></div>
</div>
{FT(4, True, '상증법 제4조의2·제53조, 국조법 제35조')}</div>""",
f"""<div class="c bg-forest">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="font-size:34px;color:#fff3b0">10년 합산, 이렇게 정리</div><div class="h1" style="margin-top:8px">한눈에 보기</div></div>
<div class="tiles" style="top:390px">
 <div class="tile t-blue"><div class="who">국내 + 국내</div><div class="amt" style="font-size:50px">합산 O</div></div>
 <div class="tile t-green"><div class="who">국내 → 해외</div><div class="amt" style="font-size:50px">합산 X</div></div>
 <div class="tile t-orange"><div class="who">해외 → 국내</div><div class="amt" style="font-size:50px">합산 X</div></div>
 <div class="tile t-violet"><div class="who">해외분 신고</div><div class="amt" style="font-size:50px">부모 명의</div></div>
</div>
<div class="abs" style="left:60px;right:60px;top:1060px;font-size:32px;font-weight:800;color:#fff">증여 순서로 세금이 달라지면 안 돼요</div>
{FT(5, True, '조심 2026소1527·2014중4548')}</div>""",
f"""<div class="c dk bg-sky">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#1b5fa8">국내 3억 후 해외 4억 (가상)</div><div class="h1" style="font-size:62px;margin-top:6px">세금 차이는?</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>합산하면</small><b style="font-size:54px">1억</b></div><div class="op">vs</div><div class="bx"><small>합산 안 하면</small><b style="font-size:50px">7,000만</b></div></div>
<div class="total" style="top:610px"><small>차이</small><b>3,000만 원</b><span>신고세액공제 전 · 해외분은 부모 납부</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e">종전 증여 신고서<br><b style="color:#e0463c">꼭 보관하세요!</b></div>
{FT(6, True, '상증법 제26조·제56조·제58조')}</div>""",
CTA('해외 자녀에게 증여하신다면,', '<span class="hl">재산 소재지</span>부터 확인해요!', '2027.01.01').replace('2026 Ver.', '2027 Ver.'),
]
