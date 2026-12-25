import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]
CTA = runpy.run_path(os.path.join(_D, 'cta.py'))['CTA']

NUM = 364
SLUG = 'public-reits-dedicated-account-9pct-2027'
CAT = '종합소득세'
DATE = '2026-12-25'
TITLE = '공모리츠·부동산펀드에 투자하신다면 — 2027년부터 전용계좌(1인 1계좌, 납입 5천만 원)로 투자해야 배당소득 9% 분리과세, 2029년 말 발생분까지, 3년 보유 요건은 없어지고 기존 투자분은 이체 가능'
DESC = '2026년 12월 22일 공포된 개정 조세특례제한법(법률 제22152호) 제87조의7로 공모부동산집합투자기구(공모 부동산펀드, 공모부동산투자회사(공모리츠), 이들에 전부 투자하는 공모펀드) 배당소득 분리과세 특례가 전용계좌 방식으로 바뀝니다. 2027년 1월 1일부터 1명당 1개 전용계좌, 납입한도 5천만 원, 공모부동산집합투자기구 증권에만 투자, 국외 부동산 투자 비중 30% 이하(시행령 비율)인 기구에 투자해 2029년 12월 31일까지 발생하는 배당소득은 종합과세에 합산하지 않고 9% 세율. 종전의 투자 후 3년 이내 배당 한정·3년 내 처분 추징 규정은 삭제. 2026년까지 투자분은 종전 규정, 요건을 갖추면 전용계좌로 이체해 개정 규정 적용(부칙 제17조). 2026-12-25 공포 법령 기준.'
OGDESC = '조세특례제한법 제87조의7(2027.1.1. 시행), 법률 제22152호 부칙 제17조'
TAGS = ['공모리츠', '부동산펀드', '배당소득분리과세', '금융소득', '2027세법개정', '부산세무사']
ALTS = ['공모리츠 전용계좌 (표지)', '공모리츠 전용계좌 (상담 질문)', '공모리츠 전용계좌 (바뀌는 것)', '공모리츠 전용계좌 (O·X 퀴즈)', '공모리츠 전용계좌 (계산 예시)', '공모리츠 전용계좌 (챙길 것)', '공모리츠 전용계좌 (상담 안내)']

BODY = """<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
상장 리츠나 공모 부동산펀드에 투자해 배당을 받으시는 분들이 늘었습니다. 지금은 2026년 말까지 투자한 금액 5천만 원 안에서 <b>투자 후 3년 이내 배당</b>에 9% 분리과세 특례가 있는데, <b>2026년 12월 22일 공포된 개정 조세특례제한법</b>으로 <b>2027년부터는 "전용계좌" 방식</b>으로 바뀌고 기간도 <b>2029년 말 발생 배당</b>까지로 정리되었습니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li><b>전용계좌</b>: 1명당 <b>1개</b>, 납입한도 <b>5천만 원</b>, 공모부동산집합투자기구 증권에만 투자.</li><li><b>혜택</b>: 국외 부동산 투자 비중 <b>30% 이하</b>(시행령 비율)인 공모리츠·공모 부동산펀드 등에서 <b>2029년 12월 31일까지</b> 발생한 배당소득은 종합과세에 합산하지 않고 <b>9% 분리과세</b>.</li><li>종전의 <b>"투자 후 3년 이내 배당만"</b> 제한과 3년 내 처분 시 추징 규정은 삭제. <b>2026년까지 투자분</b>은 종전 규정이며, 요건을 갖추면 전용계좌로 <b>이체</b>해 새 규정을 받을 수 있습니다.</li></ol>
<div class="small" style="margin-top:8px">(조세특례제한법 제87조의7, 법률 제22152호(2026. 12. 22. 공포) 부칙 제1조·제17조 / 2026-12-25 공포 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"리츠 배당이 꽤 쌓여서 금융소득 종합과세가 걱정인데, 분리과세 되는 방법이 있나요?"</div>

<h2>1. 무엇이 바뀌나요</h2>
<div class="tbl"><table>
<tr><th>구분</th><th>2026년까지 투자분(종전)</th><th>2027년 이후(개정)</th></tr>
<tr><td>방식</td><td>투자 내역을 증권사에 제출</td><td><b>전용계좌</b>(1명당 1개)를 통해 투자</td></tr>
<tr><td>한도</td><td>거주자별 투자금액 합계 5천만 원</td><td>전용계좌 납입한도 <b>5천만 원</b></td></tr>
<tr><td>대상 배당</td><td>투자일부터 3년 이내 발생분</td><td><b>2029년 12월 31일까지</b> 발생분</td></tr>
<tr><td>대상 기구</td><td>공모 부동산펀드, 공모리츠 등</td><td>같음 + <b>국외 부동산 투자 비중 30% 이하</b>(시행령 비율)</td></tr>
<tr><td>세율</td><td colspan="2">종합과세 합산 안 함, <b>9%</b> 분리과세(지방소득세 별도)</td></tr>
<tr><td>3년 내 처분 추징</td><td>있음</td><td><b>삭제</b></td></tr>
</table></div>
<p class="small">※ 대상: 「자본시장법」상 공모 부동산집합투자기구, 「부동산투자회사법」상 공모부동산투자회사, 이들에 전부 투자하는 공모 집합투자기구(사모 제외). 전용계좌의 구체적 요건과 투자금액 계산은 시행령으로 정하며, 이 글을 쓰는 2026년 12월 25일 현재 공포되지 않았습니다.</p>

<h2>2. 계산 예시 (가상 사례)</h2>
<div class="tbl"><table>
<tr><th>연 배당소득 300만 원(가정)</th><th>계산</th><th>소득세</th></tr>
<tr><td>일반 배당 원천징수(14%)</td><td>300만 × 14%</td><td>42만 원(금융소득 2천만 원 초과 시 종합과세 대상)</td></tr>
<tr><td>전용계좌 특례(9% 분리과세)</td><td>300만 × 9%</td><td><b>27만 원</b>(종합과세 합산 안 함)</td></tr>
</table></div>
<p class="small">※ python으로 계산·검산한 가상 사례입니다. 지방소득세는 별도입니다. 다른 이자·배당이 많아 금융소득 종합과세(연 2천만 원 초과) 대상인 분일수록 분리과세 효과가 커집니다.</p>

<h2>3. 챙겨 두실 것</h2>
<ul class="check">
<li>☐ 2027년부터는 <b>전용계좌</b>로 매수해야 특례가 적용됩니다. 일반 계좌 보유분은 대상이 아닙니다.</li>
<li>☐ 이미 2026년까지 산 공모리츠는 종전 규정(3년 이내 배당)을 받거나, 요건을 갖추면 <b>전용계좌로 이체</b>할 수 있습니다.</li>
<li>☐ 해외 부동산 비중이 큰 리츠·펀드는 대상에서 빠질 수 있으니 투자 비중을 확인하세요.</li>
<li>☐ 특례는 <b>2029년 12월 31일까지 발생한 배당</b>에 적용됩니다.</li>
</ul>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>증권 계좌 잔고·배당 내역</td><td>대상 리츠·펀드·배당액</td></tr>
<tr><td>전년도 금융소득 내역</td><td>종합과세 여부</td></tr>
<tr><td>2026년까지 매수 내역</td><td>종전 특례·이체 여부</td></tr>
</table></div>
""" + _CTA

BASIS = '2026.12.25 공포 법령 기준'
def HD(): return '<div class="ver">2026 Ver.</div><div class="brand"><img src="mark.png">세무법인 인성</div>'
def FT(n, basis=True, law=''): return (f'<div class="basis">{law + " · " if law else ""}{BASIS}</div>' if basis else '') + f'<div class="pg">{n} / 7</div>'

CARDS = [
f"""<div class="c bg-navy">{HD()}
<div class="bokeh" style="left:90px;top:220px;width:120px;height:120px;background:#ffd27a;opacity:.25"></div>
<div class="bokeh" style="left:860px;top:260px;width:90px;height:90px;background:#9ec5ff;opacity:.3"></div>
<div class="cv-glow"></div>
<img class="ch" src="ch/wink-piggy.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">공모리츠 배당 받으신다면</div><div class="t">2027년부터<br>전용계좌로 9%</div><div class="series">세법 개정 series 29편</div></div>
{FT(1, False)}</div>""",
f"""<div class="c dk bg-cream">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#a0522d">투자자의 질문</div>
<div class="bub" style="left:60px;top:240px;width:840px"><div class="who">유○○ 님</div><div class="say">리츠 배당,<br>분리과세 되는<br><span class="mk">방법 있나요?</span></div></div>
<div class="bub r" style="right:60px;top:690px;width:680px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">2027년부터<br><span class="hl">전용계좌</span>로요</div></div>
<img class="ch" src="ch/smile-doc.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#a0522d">바뀌는 것 →</div>
{FT(2, False)}</div>""",
f"""<div class="c bg-forest">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">공모리츠 전용계좌</div><div class="h1" style="margin-top:8px">핵심 요건</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#2fa36b">①</div><div class="tx">계좌<br><span style="color:#1f8a57">1인 1개 · 5천만 원</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">세율<br><span style="color:#1b5fa8">9% 분리과세</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">기한<br><span style="color:#c0392b">2029년 말 배당까지</span></div></div>
</div>
{FT(3, True, '조특법 제87조의7①②')}</div>""",
f"""<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:60px;font-weight:900;line-height:1.3;letter-spacing:-2px">2027년에 일반 계좌로<br>산 리츠도<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">9%가 된다?</span></div>
<div class="ox x" style="left:60px;top:640px"></div>
<img class="ch" src="ch/wow-none.svg" style="left:470px;top:620px;width:460px">
<div class="note" style="top:1020px">정답은 <b class="hl" style="font-weight:900">X</b>! <b style="font-weight:900">전용계좌</b>로<br>투자해야 해요.</div>
{FT(4, True, '조특법 제87조의7②')}</div>""",
f"""<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">연 배당 300만 원 (가상)</div><div class="h1" style="font-size:62px;margin-top:6px">소득세</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>일반 14%</small><b style="color:#ff5c8a;font-size:58px">42만</b></div><div class="op">→</div><div class="bx"><small>전용계좌 9%</small><b style="color:#2fa36b;font-size:58px">27만</b></div></div>
<div class="total" style="top:610px"><small>종합과세</small><b>합산 안 함</b><span>지방소득세 별도</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e">금융소득이 많을수록<br><b style="color:#e0463c">효과가 커요</b></div>
{FT(5, True, '조특법 제87조의7①')}</div>""",
f"""<div class="c bg-night">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:34px">이것만 챙기세요</div><div class="h1" style="margin-top:8px">투자자 체크</div></div>
<div class="rows" style="top:390px">
 <div class="row"><div class="ic" style="background:#2fa36b">①</div><div class="tx">기존 보유분<br><span style="color:#1f8a57">전용계좌 이체 검토</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">해외 부동산 비중<br><span style="color:#1b5fa8">30% 이하 확인</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">3년 보유 요건<br><span style="color:#c0392b">삭제</span></div></div>
</div>
{FT(6, True, '조특법 제87조의7, 부칙 제17조')}</div>""",
CTA('리츠 배당 절세,', '<span class="hl">전용계좌</span>부터 만드세요!', '2026.12.25'),
]
