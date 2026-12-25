import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]
CTA = runpy.run_path(os.path.join(_D, 'cta.py'))['CTA']

NUM = 360
SLUG = 'productive-finance-isa-2027'
CAT = '종합소득세'
DATE = '2026-12-25'
TITLE = '2027년 1월 새로 생기는 "생산적금융 ISA" — 국내 상장주식·주식형 펀드 등에 3년 이상 투자하면 이자·배당 비과세, 연 2천만 원·총 2억 원 납입, 청년은 납입액 10%(연 200만 원) 소득공제'
DESC = '2026년 12월 22일 공포된 개정 조세특례제한법(법률 제22152호) 제91조의29로 생산적금융 개인종합자산관리계좌가 신설되었습니다. 2027년 1월 1일부터 가입(19세 이상, 직전 연도 근로소득이 있으면 15세 이상)하면 국내 상장주식, 국내주식 60% 이상 투자 펀드, 국민성장·기업성장 집합투자기구, 예탁금 등으로 운용하고 계약기간 3년 이상, 총 2억 원·연 2천만 원(미사용분 이월) 한도에서 이자·배당소득이 비과세됩니다. 시행령으로 정하는 청년(직전 총급여 7,500만 원 이하 등)은 납입액의 10%(연 200만 원 한도) 소득공제, 3년 전 해지 시 추징(납입액의 2.4% 등). 기존 ISA·청년도약계좌·청년미래적금 만기 자금 이전 가능. 2026-12-25 공포 법령 기준.'
OGDESC = '조세특례제한법 제91조의29(2027.1.1. 시행) — 생산적금융 개인종합자산관리계좌'
TAGS = ['생산적금융ISA', 'ISA', '청년소득공제', '주식투자', '2027세법개정', '부산세무사']
ALTS = ['생산적금융 ISA (표지)', '생산적금융 ISA (상담 질문)', '생산적금융 ISA (핵심 요건)', '생산적금융 ISA (O·X 퀴즈)', '생산적금융 ISA (계산 예시)', '생산적금융 ISA (주의할 것)', '생산적금융 ISA (상담 안내)']

BODY = """<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
<b>2026년 12월 22일 공포된 개정 조세특례제한법</b>으로 <b>"생산적금융 개인종합자산관리계좌"(생산적금융 ISA)</b>라는 새 절세 계좌가 생깁니다. <b>2027년 1월 1일부터 가입</b>할 수 있고, 국내 상장주식이나 국내 주식형 펀드 등에 투자해 생긴 <b>이자·배당소득에 소득세를 부과하지 않습니다</b>. 특히 <b>청년</b>은 납입액의 10%를 소득공제까지 받습니다. 기존 ISA(<a href="/column/251-isa-account-tax-free-limit.html">칼럼 251</a>)와 무엇이 다른지 정리해 드리겠습니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li><b>누가</b>: 가입일(연장일) 기준 <b>19세 이상</b>, 또는 15세 이상으로 직전 연도 근로소득이 있는 거주자 — <b>2027년 1월 1일부터</b> 가입·연장.</li><li><b>혜택</b>: 계좌에서 생긴 <b>이자·배당소득 비과세</b>. 운용은 국내 상장주식, 국내주식 60% 이상 투자 펀드, 국민성장·기업성장 집합투자기구, 예탁금 등. 계약기간 <b>3년 이상</b>, 납입 <b>총 2억 원</b>(연 2천만 원, 미사용분 이월).</li><li><b>청년</b>(시행령으로 정함, 직전 연도 총급여 7,500만 원·종합소득금액 6,300만 원 이하): 납입액의 <b>10%, 연 200만 원</b>까지 소득공제.</li></ol>
<div class="small" style="margin-top:8px">(조세특례제한법 제91조의29, 법률 제22152호(2026. 12. 22. 공포) 부칙 제1조 / 2026-12-25 공포 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"내년에 새로 나온다는 ISA, 기존 ISA랑 뭐가 다르고 저도 가입할 수 있나요?"</div>

<h2>1. 핵심 요건</h2>
<div class="tbl"><table>
<tr><th>항목</th><th>내용</th></tr>
<tr><td>가입 대상</td><td>19세 이상 거주자, 또는 15세 이상으로 직전 과세기간 근로소득이 있는 자(비과세소득만 있는 경우 제외)</td></tr>
<tr><td>가입 기간</td><td>2027년 1월 1일부터 가입하거나 계약기간을 연장</td></tr>
<tr><td>계좌 형태</td><td>투자중개업자(중개형)·투자일임업자(일임형)·신탁업자(신탁형) — 계좌 명칭이 "생산적금융 개인종합자산관리계좌"</td></tr>
<tr><td>운용 재산</td><td>국내 주권상장법인 주식, 국내 상장주식에 60% 이상(시행령 비율) 투자하는 집합투자증권(국외상장주식 투자 펀드·외국 집합투자증권 제외), 국민성장집합투자기구, 기업성장집합투자기구, 예탁금 등</td></tr>
<tr><td>계약기간</td><td>3년 이상</td></tr>
<tr><td>납입 한도</td><td>총 2억 원, 연간: 2천만 원 × (1 + 가입 후 경과 연수, 최대 9) − 누적 납입액</td></tr>
<tr><td>세제 혜택</td><td>이자소득·배당소득 비과세</td></tr>
</table></div>

<h2>2. 청년 소득공제와 추징</h2>
<div class="tbl"><table>
<tr><th>항목</th><th>내용</th></tr>
<tr><td>대상</td><td>시행령으로 정하는 청년 + 직전 과세기간 총급여 7,500만 원 이하(또는 종합소득금액 6,300만 원 이하)</td></tr>
<tr><td>공제</td><td>해당 연도 납입액의 <b>10%, 연 200만 원</b> 한도 종합소득공제</td></tr>
<tr><td>공제 안 되는 해</td><td>그 해 총급여 8,500만 원 초과, 종합소득금액 7천만 원 초과, 근로·종합소득이 없는 해, 청년 요건을 못 갖춘 해</td></tr>
<tr><td>추징</td><td>3년 전 중도해지·만기 전 인출 시 해당 금액의 <b>1천분의 24</b>(실제 감면세액이 더 적으면 그 금액), 비과세 받은 이자·배당 소득세도 추징(사망 등 부득이한 사유 제외)</td></tr>
<tr><td>증빙</td><td>연말정산·종합소득세 신고 때 금융회사의 납입증명서 제출</td></tr>
</table></div>
<p class="small">※ 기존 ISA·청년도약계좌·청년미래적금이 만기되면 연간 한도와 관계없이 해지일이 속하는 달의 다음 달 말일까지 잔액을 생산적금융 ISA로 옮길 수 있습니다. 3년 이후 잔액을 연금계좌로 옮기면 연금계좌세액공제 추가 공제를 받을 수 있습니다(<a href="/column/359-pension-account-credit-youth-irp-2027.html">칼럼 359</a>). 청년 범위·운용 비율 등 세부 사항은 시행령으로 정하며, 이 글을 쓰는 2026년 12월 25일 현재 공포되지 않았습니다.</p>

<h2>3. 계산 예시 (가상 사례)</h2>
<p>시행령상 청년이고 직전 연도 총급여 5천만 원인 직장인이 2027년에 <b>2천만 원</b>을 납입한다고 가정하면,</p>
<div class="tbl"><table>
<tr><th>구분</th><th>계산</th><th>금액</th></tr>
<tr><td>소득공제</td><td>2천만 × 10% (한도 200만 원)</td><td>200만 원</td></tr>
<tr><td>줄어드는 세금(약)</td><td>200만 × 15% × 1.1(지방소득세 포함)</td><td><b>약 33만 원</b></td></tr>
<tr><td>3년 전 중도해지 시 추징(예)</td><td>2천만 × 2.4%</td><td>48만 원(실제 감면세액 33만 원을 증명하면 그 금액)</td></tr>
</table></div>
<p class="small">※ python으로 계산·검산한 가상 사례입니다. 세율 15% 구간을 단순 가정했습니다. 투자 원금 손실 위험은 세제 혜택과 별개이니 상품 설명을 꼭 확인하세요.</p>

<h2>4. 가입 전에 챙기실 것</h2>
<ul class="check">
<li>☐ <b>3년 이상</b> 묶어 둘 수 있는 돈인지 먼저 생각하세요.</li>
<li>☐ 국내 상장주식·국내 주식형 펀드 위주라 <b>해외주식 펀드는 운용 대상이 아닙니다</b>.</li>
<li>☐ 청년 소득공제는 <b>매년 소득 요건</b>을 다시 봅니다.</li>
<li>☐ 기존 ISA 만기가 있다면 생산적금융 ISA 이전 또는 연금계좌 전환을 비교하세요.</li>
</ul>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>직전 연도 원천징수영수증</td><td>총급여·청년 소득 요건</td></tr>
<tr><td>기존 ISA·청년도약계좌 만기 내역</td><td>이전 가능 금액</td></tr>
<tr><td>연금계좌 납입 내역</td><td>세액공제 계획</td></tr>
</table></div>
""" + _CTA

BASIS = '2026.12.25 공포 법령 기준'
def HD(): return '<div class="ver">2026 Ver.</div><div class="brand"><img src="mark.png">세무법인 인성</div>'
def FT(n, basis=True, law=''): return (f'<div class="basis">{law + " · " if law else ""}{BASIS}</div>' if basis else '') + f'<div class="pg">{n} / 7</div>'

CARDS = [
f"""<div class="c bg-sunset">{HD()}
<div class="bokeh" style="left:90px;top:220px;width:120px;height:120px;background:#ffe3b0;opacity:.3"></div>
<div class="bokeh" style="left:860px;top:260px;width:90px;height:90px;background:#ffd0e0;opacity:.35"></div>
<div class="cv-glow"></div>
<img class="ch" src="ch/wow-piggy.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">2027년 1월 새로 나와요</div><div class="t">생산적금융 ISA<br>이자·배당 비과세</div><div class="series">세법 개정 series 28편</div></div>
{FT(1, False)}</div>""",
f"""<div class="c dk bg-cream">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#a0522d">직장인의 질문</div>
<div class="bub" style="left:60px;top:240px;width:840px"><div class="who">손○○ 님</div><div class="say">새로 나오는 ISA,<br>기존 ISA랑<br><span class="mk">뭐가 달라요?</span></div></div>
<div class="bub r" style="right:60px;top:690px;width:680px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">국내 주식 위주,<br><span class="hl">이자·배당 비과세</span></div></div>
<img class="ch" src="ch/smile-doc.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#a0522d">핵심 요건 →</div>
{FT(2, False)}</div>""",
f"""<div class="c bg-forest">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">생산적금융 ISA</div><div class="h1" style="margin-top:8px">핵심 요건</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#2fa36b">①</div><div class="tx">가입<br><span style="color:#1f8a57">19세 이상 (근로자 15세)</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">한도<br><span style="color:#1b5fa8">연 2천만 · 총 2억</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">기간<br><span style="color:#c0392b">3년 이상</span></div></div>
</div>
{FT(3, True, '조특법 제91조의29①②')}</div>""",
f"""<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:60px;font-weight:900;line-height:1.3;letter-spacing:-2px">해외주식 펀드도<br>생산적금융 ISA로<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">투자된다?</span></div>
<div class="ox x" style="left:60px;top:640px"></div>
<img class="ch" src="ch/wow-none.svg" style="left:470px;top:620px;width:460px">
<div class="note" style="top:1020px">정답은 <b class="hl" style="font-weight:900">X</b>! 국외상장주식 펀드는<br><b style="font-weight:900">운용 대상 제외</b>예요.</div>
{FT(4, True, '조특법 제91조의29②2호')}</div>""",
f"""<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">청년, 2천만 원 납입 (가상)</div><div class="h1" style="font-size:62px;margin-top:6px">소득공제</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>납입액 10%</small><b style="color:#2fa36b;font-size:58px">200만</b></div><div class="op">→</div><div class="bx"><small>세금 감소</small><b style="color:#ff5c8a;font-size:58px">약 33만</b></div></div>
<div class="total" style="top:610px"><small>연 한도</small><b>200만 원</b><span>15% 구간 · 지방소득세 포함</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e">청년 범위는<br><b style="color:#e0463c">시행령으로 정해요</b></div>
{FT(5, True, '조특법 제91조의29③')}</div>""",
f"""<div class="c bg-night">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:34px">가입 전에</div><div class="h1" style="margin-top:8px">주의할 것</div></div>
<div class="rows" style="top:390px">
 <div class="row"><div class="ic" style="background:#e0463c">①</div><div class="tx">3년 전 해지<br><span style="color:#c0392b">감면세액 추징</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">청년 공제<br><span style="color:#1b5fa8">매년 소득 요건</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">③</div><div class="tx">원금 손실<br><span style="color:#1f8a57">투자 위험 별개</span></div></div>
</div>
{FT(6, True, '조특법 제91조의29④⑦⑧')}</div>""",
CTA('생산적금융 ISA,', '<span class="hl">3년</span> 계획부터 세우세요!', '2026.12.25'),
]
