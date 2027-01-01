import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]
CTA = runpy.run_path(os.path.join(_D, 'cta.py'))['CTA']

NUM = 453
SERIES = '62'
SLUG = 'single-parent-woman-householder-additional-deduction'
CAT = '종합소득세'
DATE = '2027-01-01'
TITLE = '연말정산 부녀자공제 50만 원과 한부모공제 100만 원 — 부녀자공제는 종합소득금액 3천만 원(근로소득만 있으면 총급여 약 4,147만 원) 이하 여성만, 한부모공제는 남녀 관계없이, 둘 다 해당하면 한부모공제 하나만'
DESC = '기본공제대상자에 대한 추가공제 중 부녀자공제(연 50만 원)는 종합소득금액 3천만 원 이하인 거주자로서 배우자가 없는 여성으로 부양가족이 있는 세대주이거나 배우자가 있는 여성에게, 한부모공제(연 100만 원)는 배우자가 없는 사람으로서 기본공제대상자인 직계비속·입양자가 있는 경우에 적용하며, 둘 다 해당하면 한부모공제를 적용합니다(소득세법 제51조①3호·6호). 해당 여부는 과세기간 종료일 현재 상황으로 판정합니다(제53조④). 2027-01-01 현행 법령 기준.'
OGDESC = '소득세법 제47조①·제50조·제51조①3호·6호·④·제53조④'
TAGS = ['종합소득세', '연말정산', '부녀자공제', '한부모공제', '인적공제', '부산세무사']
ALTS = ['부녀자공제와 한부모공제 (표지)', '이혼 후 연말정산 (상담 질문)', '추가공제 금액 (숫자 타일)', '한부모공제 남성 O·X 퀴즈', '부녀자공제 요건 (목록)', '한부모공제 절세 예시 (계산 예시)', '연말정산 인적공제 (상담 안내)']

BODY = """<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
1월이 되면 연말정산 준비가 시작됩니다. 인적공제 가운데 <b>부녀자공제</b>와 <b>한부모공제</b>는 요건을 잘 모르셔서 빠뜨리거나, 반대로 요건이 안 되는데 넣었다가 나중에 추징되는 경우가 있습니다. 누가 받을 수 있는지, 둘 다 해당하면 어떻게 되는지 정리해 드립니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li><b>부녀자공제(연 50만 원)</b>는 종합소득금액이 <b>3천만 원 이하</b>인 여성으로서 ① 배우자가 있거나 ② 배우자 없이 부양가족이 있는 세대주인 경우에 받습니다. 근로소득만 있다면 <b>총급여 약 4,147만 원</b>까지입니다(소득세법 제51조①3호).</li><li><b>한부모공제(연 100만 원)</b>는 <b>배우자가 없는 분</b>이 기본공제대상인 <b>자녀(입양자 포함)</b>를 두고 있으면 <b>남녀·소득 관계없이</b> 받습니다(같은 항 6호).</li><li>둘 다 해당하면 <b>한부모공제 100만 원 하나만</b> 적용합니다(같은 항 단서). 해당 여부는 <b>12월 31일 현재</b> 상황으로 판단합니다(제53조④).</li></ol>
<div class="small" style="margin-top:8px">(소득세법 제47조①·제50조·제51조·제53조④ / 2027-01-01 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"작년 가을에 이혼하고 초등학생 아이를 혼자 키우고 있습니다. 연봉은 4천만 원이에요. 회사에서 부녀자공제랑 한부모공제를 둘 다 넣으라던데, 둘 다 받을 수 있나요?"</div>

<h2>1. 법은 이렇게 정하고 있습니다</h2>
<div class="tbl"><table>
<tr><th>조문</th><th>내용</th></tr>
<tr><td>소득세법 제51조①3호<br>(부녀자공제)</td><td>해당 과세기간 <b>종합소득금액 3천만 원 이하</b>인 거주자가 ① 배우자가 없는 여성으로서 <b>부양가족이 있는 세대주</b>이거나 ② <b>배우자가 있는 여성</b>인 경우 <b>연 50만 원</b></td></tr>
<tr><td>같은 항 6호<br>(한부모공제)</td><td><b>배우자가 없는 사람</b>으로서 <b>기본공제대상자인 직계비속 또는 입양자</b>가 있는 경우 <b>연 100만 원</b></td></tr>
<tr><td>같은 항 단서</td><td>3호와 6호에 <b>모두 해당하면 6호(한부모공제)</b>를 적용</td></tr>
<tr><td>소득세법 제53조④</td><td>공제대상 해당 여부는 <b>과세기간 종료일(12월 31일) 현재</b> 상황으로 판정</td></tr>
<tr><td>소득세법 제51조④</td><td>인적공제 합계가 종합소득금액보다 크면 넘는 공제는 없는 것으로 봄</td></tr>
</table></div>

<h2>2. 총급여로 바꿔 보면</h2>
<p>부녀자공제의 기준은 연봉이 아니라 <b>종합소득금액</b>입니다. 근로소득만 있는 분은 총급여에서 근로소득공제(제47조①)를 뺀 <b>근로소득금액</b>이 기준이 됩니다.</p>
<div class="tbl"><table>
<tr><th>총급여(연봉)</th><th>근로소득공제</th><th>근로소득금액</th><th>부녀자공제</th></tr>
<tr><td>4,000만 원</td><td>1,125만 원</td><td>2,875만 원</td><td><b>가능</b></td></tr>
<tr><td>약 4,147만 원</td><td>약 1,147만 원</td><td>약 3,000만 원</td><td>경계선</td></tr>
<tr><td>4,500만 원</td><td>1,200만 원</td><td>3,300만 원</td><td><b>불가</b></td></tr>
</table></div>
<p class="small">※ 근로소득 외에 사업·연금·기타소득 등이 있으면 그 소득금액을 모두 더해 3천만 원 이하인지 봅니다. 한부모공제에는 이런 소득 기준이 없습니다.</p>

<h2>3. 가상 사례로 보면</h2>
<div class="tbl"><table>
<tr><th>상황(12월 31일 현재)</th><th>부녀자 50만</th><th>한부모 100만</th><th>적용</th></tr>
<tr><td>이혼한 여성, 총급여 4,000만 원, 자녀를 본인 기본공제로 올림</td><td>해당</td><td>해당</td><td><b>한부모 100만 원</b></td></tr>
<tr><td>같은 상황, 총급여 4,500만 원</td><td>해당 안 됨</td><td>해당</td><td><b>한부모 100만 원</b></td></tr>
<tr><td>사별한 남성, 자녀를 본인 기본공제로 올림</td><td>—</td><td>해당</td><td><b>한부모 100만 원</b></td></tr>
<tr><td>맞벌이 기혼 여성, 총급여 3,500만 원</td><td>해당</td><td>해당 안 됨</td><td><b>부녀자 50만 원</b></td></tr>
</table></div>
<p>한부모공제 100만 원은 과세표준이 15% 구간이라면 지방소득세를 포함해 <b>약 16만 5천 원</b>, 부녀자공제 50만 원은 <b>약 8만 2천 원</b>의 세금을 줄여 줍니다(100만 원 × 15% × 1.1).</p>
<p class="small">※ 가상 사례입니다. 실제 절세액은 과세표준 구간에 따라 달라집니다.</p>

<h2>4. 이런 점을 꼭 확인하세요</h2>
<ul>
<li>한부모공제는 자녀가 <b>본인의 기본공제대상자</b>여야 합니다. 전 배우자가 자녀를 기본공제로 올리면 받을 수 없으니, 누가 공제받을지 미리 정해 두세요.</li>
<li>기본공제대상 자녀의 <b>나이·소득 요건</b>은 그대로 적용됩니다. 2027년부터 달라지는 부양가족 소득 요건은 <a href="/column/329-dependent-income-limit-3m-2027.html">칼럼 329</a>를 참고하세요.</li>
<li><b>12월 31일 현재</b>로 판단하므로, 연중에 재혼하셨다면 그해에는 "배우자가 없는 사람"이 아닙니다.</li>
<li>부녀자공제는 <b>연봉이 조금만 올라도</b> 빠질 수 있습니다. 회사에서 전년 기준으로 넣었다가 과다공제가 되지 않도록 그해 총급여를 확인하세요.</li>
<li>맞벌이 부부의 부양가족 공제 배분은 <a href="/column/153-dual-income-dependent-deduction.html">칼럼 153</a>을 참고하세요.</li>
</ul>

<h2>5. 챙겨 두실 것</h2>
<ul class="check">
<li>☐ 가족관계증명서·혼인관계증명서(12월 31일 현재 배우자 유무)</li>
<li>☐ 주민등록등본(세대주 여부, 부양가족 확인)</li>
<li>☐ 그해 총급여와 다른 소득 내역(부녀자공제 3천만 원 기준)</li>
<li>☐ 자녀 기본공제를 누가 받는지 전 배우자와의 정리</li>
</ul>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>근로소득 원천징수영수증</td><td>총급여, 기존 공제 내역</td></tr>
<tr><td>가족관계 서류</td><td>배우자 유무, 자녀 기본공제 요건</td></tr>
<tr><td>다른 소득 자료</td><td>사업·연금·기타소득 합산 여부</td></tr>
</table></div>
""" + _CTA

BASIS = '2027.01.01 현행 법령 기준'
def HD(): return '<div class="ver">2027 Ver.</div><div class="brand"><img src="mark.png">세무법인 인성</div>'
def FT(n, basis=True, law=''): return (f'<div class="basis">{law + " · " if law else ""}{BASIS}</div>' if basis else '') + f'<div class="pg">{n} / 7</div>'

CARDS = [
f"""<div class="c bg-orange">{HD()}
<div class="bokeh" style="left:90px;top:220px;width:120px;height:120px;background:#fff3d6;opacity:.35"></div>
<div class="bokeh" style="left:860px;top:260px;width:90px;height:90px;background:#ffe3b0;opacity:.35"></div>
<div class="cv-glow"></div>
<img class="ch" src="ch/smile-wave.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">연말정산 인적공제</div><div class="t">부녀자공제·한부모공제<br>둘 다 되나요?</div><div class="series">종합소득세 절세 series {SERIES}편</div></div>
{FT(1, False)}</div>""",
f"""<div class="c dk bg-cream">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#a0522d">고객님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:840px"><div class="who">최○○ 고객님</div><div class="say">이혼 후 아이를 혼자 키워요.<br>연봉 4천만 원인데<br><span class="mk">두 공제 다 받나요?</span></div></div>
<div class="bub r" style="right:60px;top:690px;width:680px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">둘 다 해당해도<br><span class="hl">한부모 100만 원만</span></div></div>
<img class="ch" src="ch/smile-thumb.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#a0522d">금액 보기 →</div>
{FT(2, False)}</div>""",
f"""<div class="c bg-night">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">추가공제</div><div class="h1" style="margin-top:8px">숫자로 보면</div></div>
<div class="tiles" style="top:390px">
 <div class="tile t-violet"><div class="who">부녀자공제</div><div class="amt" style="font-size:54px">50만</div></div>
 <div class="tile t-green"><div class="who">한부모공제</div><div class="amt" style="font-size:54px">100만</div></div>
 <div class="tile t-orange"><div class="who">부녀자 소득기준</div><div class="amt" style="font-size:54px">3천만</div></div>
 <div class="tile t-blue"><div class="who">판정 기준일</div><div class="amt" style="font-size:54px">12.31.</div></div>
</div>
<div class="abs" style="left:60px;right:60px;top:1060px;font-size:32px;font-weight:800;color:#fff">소득기준은 종합소득금액(총급여 약 4,147만 원)</div>
{FT(3, True, '소득세법 제51조①, 제53조④')}</div>""",
f"""<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:58px;font-weight:900;line-height:1.3;letter-spacing:-2px">아내와 사별하고<br>아이를 키우는 아빠도<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">한부모공제 받는다?</span></div>
<div class="ox o" style="left:60px;top:640px"></div>
<img class="ch" src="ch/wink-none.svg" style="left:470px;top:620px;width:460px">
<div class="note" style="top:1020px">정답은 <b class="hl" style="font-weight:900">O</b>! 한부모공제는<br><b style="font-weight:900">남녀·소득 관계없이</b> 받아요</div>
{FT(4, True, '소득세법 제51조①6호')}</div>""",
f"""<div class="c bg-forest">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">부녀자공제 50만 원</div><div class="h1" style="margin-top:8px">이런 분이 받아요</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#2fa36b">①</div><div class="tx">종합소득금액<br><span style="color:#1f8a57">3천만 원 이하 여성</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">배우자가 있거나<br><span style="color:#1b5fa8">부양가족 있는 세대주</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">한부모에도 해당하면<br><span style="color:#c0392b">한부모공제만 적용</span></div></div>
</div>
{FT(5, True, '소득세법 제51조①3호·단서')}</div>""",
f"""<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">과세표준 15% 구간이라면 (가상)</div><div class="h1" style="font-size:62px;margin-top:6px">줄어드는 세금은?</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>한부모공제</small><b style="font-size:54px">100만</b></div><div class="op">×</div><div class="bx"><small>세율(지방세 포함)</small><b style="font-size:54px">16.5%</b></div></div>
<div class="total" style="top:610px"><small>한부모공제로 줄어드는 세금</small><b>약 16만 5천 원</b><span>부녀자공제 50만 원이면 약 8만 2천 원</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e">자녀를 본인<br><b style="color:#e0463c">기본공제로 올려야 해요</b></div>
{FT(6, True, '소득세법 제51조①6호')}</div>""",
CTA('연말정산 인적공제,', '<span class="hl">빠짐없이</span> 챙기세요!', '2027.01.01').replace('2026 Ver.', '2027 Ver.'),
]
