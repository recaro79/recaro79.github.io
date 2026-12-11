import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]

NUM = 274
SLUG = 'pension-account-early-withdrawal-tax'
CAT = '종합소득세'
DATE = '2026-12-11'
TITLE = '연금저축·IRP를 중간에 깨면 세금이 얼마나 될까요 — 세액공제받은 원금과 수익은 기타소득 15% 분리과세, 공제 안 받은 돈부터 먼저 인출, 요양·파산 등 부득이한 사유면 연금소득 3~5%'
DESC = '연금저축·IRP 등 연금계좌에서 55세·5년·연금수령한도 요건을 갖추지 못하고 인출(연금외수령)하면, 세액공제를 받은 납입액과 운용수익은 기타소득으로 15%(지방소득세 포함 16.5%) 원천징수되고 분리과세됩니다. 인출 순서는 세액공제를 받지 않은 납입액이 먼저입니다. 천재지변, 가입자 사망·해외이주, 본인·부양가족의 3개월 이상 요양, 파산·개인회생 등 부득이한 사유로 6개월 안에 서류를 내고 인출하면 연금소득으로 보아 3~5%로 과세합니다. 소득세법 제20조의3·제21조·제129조, 시행령 제20조의2·제40조의2·제40조의3 기준. 2026-12-11 현행 법령 기준.'
OGDESC = '소득세법 제129조①5의2·6호, 시행령 제20조의2·제40조의3'
TAGS = ['연금저축해지', 'IRP중도인출', '연금외수령', '기타소득15%', '부득이한인출', '부산세무사']
ALTS = ['연금계좌 중도해지 세금 (표지)', '연금계좌 중도해지 세금 (상담 질문)', '연금계좌 중도해지 세금 (인출 순서)', '연금계좌 중도해지 세금 (O·X 퀴즈)', '연금계좌 중도해지 세금 (계산)', '연금계좌 중도해지 세금 (부득이한 사유)', '연금계좌 중도해지 세금 (상담 안내)']

BODY = '''<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
연말이면 세액공제를 받으려고 연금저축·IRP에 많이 넣으시는데, 급하게 돈이 필요해 <b>중간에 해지하면 세금이 얼마나 나오는지</b>도 꼭 알아 두셔야 합니다. 경우에 따라 그동안 받은 세액공제보다 더 많이 낼 수도 있고, 사유에 따라서는 낮은 세율로 꺼낼 수도 있습니다. 오늘은 연금계좌 중도 인출 세금을 정리해 드리겠습니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li><b>55세 이후·가입 5년 경과·연금수령한도 이내</b>가 아닌 인출은 연금외수령입니다. 세액공제받은 납입액과 운용수익은 <b>기타소득 15%</b>(지방세 포함 16.5%)로 분리과세됩니다.</li><li>일부만 인출하면 <b>세액공제를 받지 않은 납입액</b>부터 빠져나가는 것으로 봐서, 그 부분은 세금이 없습니다.</li><li>천재지변, 사망·해외이주, <b>3개월 이상 요양</b>, <b>파산·개인회생</b> 등 부득이한 사유로 6개월 안에 서류를 내면 <b>연금소득 3~5%</b>로 과세합니다.</li></ol>
<div class="small" style="margin-top:8px">(소득세법 제20조의3·제21조·제129조, 시행령 제20조의2·제40조의2·제40조의3 / 2026-12-11 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"5년 동안 연금저축에 넣은 3,000만 원에 수익이 300만 원 붙었는데, 지금 해지하면 얼마를 떼나요?"</div>

<h2>사례로 먼저 보겠습니다</h2>
<p>오○○ 님(가칭, 45세)은 5년 동안 연금저축에 해마다 600만 원씩 <b>3,000만 원</b>을 넣고 전액 세액공제를 받았습니다. 운용수익은 <b>300만 원</b>입니다. 지금 전액 해지하는 경우와, 가족의 3개월 이상 요양 등 <b>부득이한 사유</b>로 인출하는 경우를 비교해 보겠습니다.</p>
<p class="small">※ 이해를 돕기 위해 구성한 가상 사례입니다.</p>

<h2>1. 연금수령과 연금외수령</h2>
<div class="tbl"><table>
<tr><th>구분</th><th>요건·과세</th><th>근거</th></tr>
<tr><td>연금수령</td><td>① 55세 이후 연금수령 개시 신청 ② 가입일부터 5년 경과(이연퇴직소득은 예외) ③ 해마다 <b>연금수령한도</b>(평가액 ÷ (11 − 연차) × 120%) 이내 → 연금소득 3~5%</td><td>시행령 제40조의2③</td></tr>
<tr><td>연금외수령</td><td>위 요건을 못 갖춘 인출, 한도 초과 인출 → 세액공제받은 납입액·운용수익은 <b>기타소득 15%</b> 분리과세</td><td>소득세법 제21조①21호, 제129조①6호나목</td></tr>
<tr><td>부득이한 인출</td><td>사유 발생 후 6개월 안 서류 제출 → <b>연금소득</b>으로 과세(70세 미만 5%, 70~80세 4%, 80세 이상 3%)</td><td>시행령 제20조의2, 제129조①5의2호</td></tr>
</table></div>
<p>일부만 인출하면 ① 세액공제를 받지 않은 납입액 등 <b>과세제외금액</b> → ② 연금계좌로 옮긴 퇴직금(이연퇴직소득) → ③ 세액공제받은 납입액과 운용수익 순서로 빠져나가는 것으로 봅니다(시행령 제40조의3). 그래서 공제 한도(연 900만 원)를 넘겨 넣은 돈은 세금 없이 먼저 찾을 수 있습니다.</p>

<h2>2. 오○○ 님 사례 계산</h2>
<div class="tbl"><table>
<tr><th>구분</th><th>그냥 해지(연금외수령)</th><th>부득이한 사유 인출</th></tr>
<tr><td>과세 대상(공제받은 원금+수익)</td><td>33,000,000</td><td>33,000,000</td></tr>
<tr><td>세율</td><td>15%(기타소득)</td><td>5%(연금소득, 70세 미만)</td></tr>
<tr><td>소득세</td><td><b>4,950,000</b></td><td><b>1,650,000</b></td></tr>
<tr><td>지방소득세 포함</td><td>5,445,000</td><td>1,815,000</td></tr>
</table></div>
<p>요양 사유 인출은 의료비·간병비 등을 고려한 한도 안에서만 인정됩니다(시행령 제20조의2제2항). 부득이한 사유 인출은 연금소득이지만 금액과 관계없이 분리과세됩니다(소득세법 제14조제3항제9호).</p>
<p class="small">※ python으로 계산·검산했습니다. 과세 대상 전액이 부득이한 사유 한도 안이라고 가정했습니다.</p>

<h2>3. 이렇게 점검하세요</h2>
<ul class="check">
<li>☐ 꼭 해지해야 하는지, <b>공제받지 않은 납입액</b>만 먼저 인출하는 방법이 있는지 확인했다.</li>
<li>☐ 요양·파산·회생 등 <b>부득이한 사유</b>가 있다면 사유 확인일부터 <b>6개월 안</b>에 금융회사에 서류를 냈다.</li>
<li>☐ 55세가 가깝다면 연금수령 개시 후 <b>연금수령한도 안에서</b> 나눠 받는 것과 비교했다.</li>
<li>☐ 퇴직금을 IRP로 옮긴 돈(이연퇴직소득)은 과세 방식이 다르다는 점을 확인했다(<a href="/column/232-retirement-income-tax-irp-pension.html">칼럼 232</a>).</li>
</ul>
<p>연금계좌는 넣을 때보다 꺼낼 때가 더 중요합니다. 해지 전에 편하게 상담해 주세요(연금 수령 시 세금은 <a href="/column/56-private-pension-tax.html">칼럼 56</a>, 세액공제 한도는 <a href="/column/152-pension-account-tax-credit.html">칼럼 152</a>).</p>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>연금계좌 잔액·납입 내역</td><td>공제받은 금액·과세제외금액</td></tr>
<tr><td>연말정산·종합소득세 신고 자료</td><td>연금계좌세액공제 내역</td></tr>
<tr><td>진단서·파산·회생 결정문 등</td><td>부득이한 사유 증빙</td></tr>
<tr><td>IRP 퇴직금 이체 내역</td><td>이연퇴직소득</td></tr>
</table></div>
''' + _CTA

BASIS = '2026.12.11 현행 법령 기준'
def HD(): return '<div class="ver">2026 Ver.</div><div class="brand"><img src="mark.png">세무법인 인성</div>'
def FT(n, basis=True, law=''): return (f'<div class="basis">{law + " · " if law else ""}{BASIS}</div>' if basis else '') + f'<div class="pg">{n} / 7</div>'

_S217 = runpy.run_path(os.path.join(_D, 'spec217.py'))

CARDS = [
# 1 표지
f'''<div class="c bg-pink">{HD()}
<div class="bokeh" style="left:90px;top:220px;width:120px;height:120px;background:#ffe3b0;opacity:.3"></div>
<div class="bokeh" style="left:860px;top:260px;width:90px;height:90px;background:#fff;opacity:.35"></div>
<div class="cv-glow"></div>
<img class="ch" src="ch/wow-piggy.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">연금저축·IRP 중도 해지</div><div class="t">깨면 세금<br>16.5%</div><div class="series">종합소득세 절세 series 27편</div></div>
{FT(1, False)}</div>''',
# 2 대화
f'''<div class="c dk bg-cream">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#a0522d">고객님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:820px"><div class="who">오○○ 님</div><div class="say">연금저축 <span class="mk">3,300만 원</span>,<br>지금 해지하면<br>얼마 떼나요?</div></div>
<div class="bub r" style="right:60px;top:690px;width:660px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">약 <span class="hl">545만 원</span>이요,<br>사유를 먼저 볼게요</div></div>
<img class="ch" src="ch/smile-doc.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#a0522d">순서 보기 →</div>
{FT(2, False)}</div>''',
# 3 인출 순서
f'''<div class="c bg-forest">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">일부만 찾으면 이 순서로</div><div class="h1" style="margin-top:8px">인출 순서</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#2fa36b">①</div><div class="tx">공제 안 받은 납입액<br><span style="color:#1f8a57">세금 없음</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">IRP로 옮긴 퇴직금<br><span style="color:#1b5fa8">퇴직소득세 기준</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">공제받은 원금·수익<br><span style="color:#c0392b">기타소득 15%</span></div></div>
</div>
{FT(3, True, '시행령 제40조의3①')}</div>''',
# 4 OX
f'''<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:62px;font-weight:900;line-height:1.3;letter-spacing:-2px">수술로 3개월 넘게<br>요양해도 중도 인출은<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">무조건 15%?</span></div>
<div class="ox x" style="left:60px;top:600px"></div>
<img class="ch" src="ch/wow-none.svg" style="left:470px;top:580px;width:480px">
<div class="note" style="top:1000px">정답은 <b class="hl" style="font-weight:900">X</b>! 6개월 안에 서류를 내면<br><b style="font-weight:900">연금소득 3~5%</b>로 과세돼요.</div>
{FT(4, True, '시행령 제20조의2①1호다목')}</div>''',
# 5 계산
f'''<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">공제받은 원금 3,000만 + 수익 300만 (가상 사례)</div><div class="h1" style="font-size:62px;margin-top:6px">해지 세금 비교</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>그냥 해지 16.5%</small><b style="color:#ff5c8a">545만</b></div><div class="op">vs</div><div class="bx"><small>부득이 5.5%</small><b style="color:#2fa36b">182만</b></div></div>
<div class="total" style="top:610px"><small>지방소득세 포함</small><b>약 363만 원 차이</b><span>부득이한 사유 한도 내 가정</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e"><b style="color:#e0463c">세율</b><br>· 70세 미만 5%<br>· 70~80세 4%, 80세 이상 3%</div>
{FT(5, True, '소득세법 제129조①5의2호·6호나목')}</div>''',
# 6 부득이한 사유
f'''<div class="c bg-night">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:34px">6개월 안 서류 제출</div><div class="h1" style="margin-top:8px">부득이한 사유</div></div>
<div class="rows" style="top:390px">
 <div class="row"><div class="ic" style="background:#e0463c">①</div><div class="tx">본인·부양가족<br><span style="color:#c0392b">3개월 이상 요양</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">파산 선고<br><span style="color:#1b5fa8">개인회생 개시</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">③</div><div class="tx">천재지변·사망<br><span style="color:#1f8a57">해외이주 등</span></div></div>
</div>
{FT(6, True, '시행령 제20조의2①')}</div>''',
# 7 상담 안내
_S217['CARDS'][6].replace('공익 출연 전에', '연금계좌 해지 전에').replace('<span class="hl">기한</span> 확인!', '<span class="hl">인출 순서</span> 확인!').replace('2026.11.27 현행', '2026.12.11 현행'),
]
