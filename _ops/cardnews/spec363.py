import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]
CTA = runpy.run_path(os.path.join(_D, 'cta.py'))['CTA']

NUM = 363
SLUG = 'children-self-reliance-fund-account-2027'
CAT = '증여세·종합소득세'
DATE = '2026-12-25'
TITLE = '아이 이름으로 투자 계좌를 만들어 주신다면 — 2027년 새로 생기는 "우리아이자립 펀드" 전용계좌, 18세 미만 가입, 정부기여금 + 부모 납입 연 200만 원 한도, 이자·배당 비과세, 19세 이후 35세 전 해지'
DESC = '2026년 12월 22일 공포된 개정 조세특례제한법(법률 제22152호) 제91조의31이 신설되어 18세 미만 거주자가 전용계좌(정부기여금계좌·임의납입금계좌 각 1개)로 우리아이자립집합투자기구(공모 집합투자기구로 국내 상장주식 등에 50% 이상 시행령 비율 투자)에 투자하면 이자·배당소득에 소득세를 부과하지 않습니다. 임의납입금은 18세가 되는 해까지 연 200만 원에서 그 해 정부기여금을 뺀 금액이 한도. 19세가 되는 해 개시일 전 해지·인출이나 35세 이후 해지 시 비과세 세액 추징(학업 등 부득이한 인출 예외). 2027년 1월 1일 이후 지급받는 이자·배당부터(부칙 제18조). 부모 납입금은 자녀 증여(미성년 10년 2천만 원 공제). 2026-12-25 공포 법령 기준.'
OGDESC = '조세특례제한법 제91조의31(2027.1.1. 시행), 법률 제22152호 부칙 제18조, 상증법 제53조'
TAGS = ['우리아이자립펀드', '자녀계좌', '자녀증여', '비과세', '2027세법개정', '부산세무사']
ALTS = ['우리아이자립 펀드 (표지)', '우리아이자립 펀드 (상담 질문)', '우리아이자립 펀드 (핵심 요건)', '우리아이자립 펀드 (O·X 퀴즈)', '우리아이자립 펀드 (계산 예시)', '우리아이자립 펀드 (주의할 것)', '우리아이자립 펀드 (상담 안내)']

BODY = """<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
"아이 이름으로 주식이나 펀드를 조금씩 사 주고 싶은데, 세금은 어떻게 되나요?"라는 질문을 자주 받습니다. <b>2026년 12월 22일 공포된 개정 조세특례제한법</b>으로 <b>18세 미만 자녀를 위한 "우리아이자립집합투자기구" 전용계좌</b>(제91조의31)가 새로 생겼습니다. <b>2027년 1월 1일 이후</b> 이 계좌에서 생기는 <b>이자·배당소득은 비과세</b>입니다. 부모님이 넣어 주시는 돈의 <b>증여세</b>까지 함께 정리해 드립니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li><b>누가</b>: <b>18세 미만</b> 거주자. 정부기여금계좌·임의납입금계좌를 1명당 <b>각 1개</b>.</li><li><b>한도·혜택</b>: 임의납입금은 18세가 되는 해까지 <b>연 200만 원 − 그 해 정부기여금</b>. 국내 상장주식 등에 50% 이상(시행령 비율) 투자하는 공모펀드에만 투자, 계좌의 <b>이자·배당소득 비과세</b>.</li><li><b>해지</b>: <b>19세가 되는 해</b> 개시일 전에 해지·인출하거나 <b>35세 이후</b> 해지하면 비과세 받은 세액을 추징(학업 등 부득이한 인출 예외).</li></ol>
<div class="small" style="margin-top:8px">(조세특례제한법 제91조의31, 법률 제22152호(2026. 12. 22. 공포) 부칙 제1조·제18조 / 2026-12-25 공포 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"아이 앞으로 매년 조금씩 펀드를 사 주려는데, 증여세나 배당 세금은 어떻게 되나요?"</div>

<h2>1. 핵심 요건</h2>
<div class="tbl"><table>
<tr><th>항목</th><th>내용</th></tr>
<tr><td>가입자</td><td>18세 미만 거주자</td></tr>
<tr><td>계좌</td><td>정부기여금계좌(정부가 자산형성 지원 기여금 납입) 1개 + 임의납입금계좌 1개</td></tr>
<tr><td>임의납입 한도</td><td>가입한 해부터 18세가 되는 해까지 <b>연 200만 원 − 그 해 정부기여금</b>, 그 밖의 해는 0원(보호대상아동 등 시행령 예외)</td></tr>
<tr><td>투자 대상</td><td>우리아이자립집합투자기구(공모 집합투자기구, 국내 주권상장법인 주식 등에 50% 이상 시행령 비율 투자)에만 투자</td></tr>
<tr><td>계약기간</td><td>만료일이 가입자가 19세가 되는 해 개시일 이후</td></tr>
<tr><td>세제 혜택</td><td>계좌에서 발생한 이자소득·배당소득 비과세(2027년 1월 1일 이후 지급분부터)</td></tr>
<tr><td>추징</td><td>19세가 되는 해 개시일 전 해지(사망 등 예외), 35세가 되는 날 이후 해지, 인출(학업 등 부득이한 사유로 임의납입금 합계 이하 인출은 예외)</td></tr>
</table></div>
<p class="small">※ 정부기여금의 금액·지급 방식, 펀드 요건, 납입한도 계산 등은 시행령과 관계 법령으로 정하며, 이 글을 쓰는 2026년 12월 25일 현재 시행령은 공포되지 않았습니다.</p>

<h2>2. 부모님이 넣어 주시는 돈과 증여세</h2>
<p>임의납입금계좌에 부모님이 넣어 주시는 돈은 <b>자녀에게 증여</b>한 것입니다. 직계존속이 미성년 자녀에게 증여하면 <b>10년간 2천만 원</b>까지 증여재산공제가 됩니다(<a href="/column/03-gift-deduction-10year-rule.html">칼럼 03</a>). 연 200만 원씩 10년을 넣으면 2,000만 원으로, 다른 증여가 없다면 공제 범위 안입니다. 증여세가 없더라도 <b>증여세 신고</b>를 해 두면 나중에 자금출처를 설명하기 쉽습니다.</p>

<h2>3. 계산 예시 (가상 사례)</h2>
<div class="tbl"><table>
<tr><th>구분</th><th>계산</th><th>금액</th></tr>
<tr><td>정부기여금이 없는 해의 임의납입 한도</td><td>200만 − 0</td><td>200만 원</td></tr>
<tr><td>10년간 매년 한도까지 납입</td><td>200만 × 10년</td><td>2,000만 원(미성년 10년 공제 2천만 원 범위)</td></tr>
<tr><td>0세에 가입해 18세가 되는 해까지 매년 납입(가정)</td><td>200만 × 18년</td><td>3,600만 원 — 10년 단위로 공제를 나누어 확인 필요</td></tr>
</table></div>
<p class="small">※ python으로 계산·검산한 가상 사례입니다. 그 해 정부기여금이 있으면 임의납입 한도는 그만큼 줄어듭니다. 증여재산공제는 증여일 전 10년 안에 받은 증여를 합산해 판단합니다.</p>

<h2>4. 가입 전에 챙기실 것</h2>
<ul class="check">
<li>☐ <b>19세가 되는 해까지는</b> 해지·인출하지 않을 돈으로 넣으세요.</li>
<li>☐ <b>35세 전에</b> 해지해야 비과세가 유지됩니다.</li>
<li>☐ 부모 납입금은 <b>증여</b>이니 10년 합산 공제(2천만 원)와 다른 증여를 함께 관리하세요.</li>
<li>☐ 투자 원금 손실 위험은 세제 혜택과 별개입니다.</li>
</ul>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>자녀 명의 계좌·납입 내역</td><td>납입 한도·증여 금액</td></tr>
<tr><td>최근 10년 자녀 증여 내역</td><td>증여재산공제 잔여</td></tr>
<tr><td>가족관계증명서</td><td>증여자·수증자 관계</td></tr>
</table></div>
""" + _CTA

BASIS = '2026.12.25 공포 법령 기준'
def HD(): return '<div class="ver">2026 Ver.</div><div class="brand"><img src="mark.png">세무법인 인성</div>'
def FT(n, basis=True, law=''): return (f'<div class="basis">{law + " · " if law else ""}{BASIS}</div>' if basis else '') + f'<div class="pg">{n} / 7</div>'

CARDS = [
f"""<div class="c bg-pink">{HD()}
<div class="bokeh" style="left:90px;top:220px;width:120px;height:120px;background:#fff;opacity:.35"></div>
<div class="bokeh" style="left:860px;top:260px;width:90px;height:90px;background:#ffe3b0;opacity:.35"></div>
<div class="cv-glow"></div>
<img class="ch" src="ch/smile-piggy.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">아이 이름으로 투자 계좌</div><div class="t">우리아이자립 펀드<br>2027년 신설</div><div class="series">증여세 절세 series 19편</div></div>
{FT(1, False)}</div>""",
f"""<div class="c dk bg-cream">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#a0522d">부모님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:840px"><div class="who">장○○ 님</div><div class="say">아이 펀드,<br>세금은<br><span class="mk">어떻게 되나요?</span></div></div>
<div class="bub r" style="right:60px;top:690px;width:680px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">전용계좌면<br><span class="hl">이자·배당 비과세</span></div></div>
<img class="ch" src="ch/smile-doc.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#a0522d">핵심 요건 →</div>
{FT(2, False)}</div>""",
f"""<div class="c bg-forest">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">우리아이자립 펀드</div><div class="h1" style="margin-top:8px">핵심 요건</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#2fa36b">①</div><div class="tx">가입<br><span style="color:#1f8a57">18세 미만</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">부모 납입 한도<br><span style="color:#1b5fa8">연 200만 − 정부기여금</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">해지<br><span style="color:#c0392b">19세 해 이후 · 35세 전</span></div></div>
</div>
{FT(3, True, '조특법 제91조의31①~③')}</div>""",
f"""<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:60px;font-weight:900;line-height:1.3;letter-spacing:-2px">부모가 넣어 준 돈은<br>비과세 계좌라서<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">증여가 아니다?</span></div>
<div class="ox x" style="left:60px;top:640px"></div>
<img class="ch" src="ch/wow-none.svg" style="left:470px;top:620px;width:460px">
<div class="note" style="top:1020px">정답은 <b class="hl" style="font-weight:900">X</b>! 증여예요. 미성년은<br><b style="font-weight:900">10년 2천만 원</b> 공제.</div>
{FT(4, True, '상증법 제53조')}</div>""",
f"""<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">매년 200만 원씩 (가상)</div><div class="h1" style="font-size:62px;margin-top:6px">10년 납입</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>연 납입</small><b style="color:#2fa36b;font-size:58px">200만</b></div><div class="op">×</div><div class="bx"><small>기간</small><b style="color:#ff5c8a;font-size:58px">10년</b></div></div>
<div class="total" style="top:610px"><small>10년 합계</small><b>2,000만 원</b><span>미성년 증여공제 범위</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e">정부기여금이 있으면<br><b style="color:#e0463c">한도가 줄어요</b></div>
{FT(5, True, '조특법 제91조의31②')}</div>""",
f"""<div class="c bg-night">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:34px">가입 전에</div><div class="h1" style="margin-top:8px">주의할 것</div></div>
<div class="rows" style="top:390px">
 <div class="row"><div class="ic" style="background:#e0463c">①</div><div class="tx">19세 해 전 해지<br><span style="color:#c0392b">비과세 추징</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">35세 이후 해지<br><span style="color:#1b5fa8">비과세 추징</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">③</div><div class="tx">증여 신고<br><span style="color:#1f8a57">자금출처 대비</span></div></div>
</div>
{FT(6, True, '조특법 제91조의31③④')}</div>""",
CTA('우리 아이 투자 계좌,', '<span class="hl">증여 계획</span>과 함께!', '2026.12.25'),
]
