import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]

NUM = 260
SLUG = 'rental-corporation-deposit-deemed-income'
CAT = '법인세'
DATE = '2026-12-11'
TITLE = '상가 임대가 주업인데 차입금이 많은 법인이라면 — 받은 임대보증금에도 이자를 받은 것으로 보고 법인세(간주익금), (보증금 − 건물 건설비) × 3.1% − 임대사업 금융수익'
DESC = '부동산임대업을 주업으로 하는 영리 내국법인이 차입금이 자기자본의 2배를 넘으면, 주택이 아닌 부동산을 빌려주고 받은 보증금·전세금에 대해 (보증금 적수 − 임대용 건물 건설비 적수) ÷ 365 × 정기예금이자율(2026년 연 3.1%) − 임대사업에서 생긴 이자·배당 등 금융수익을 익금에 더합니다. 조세특례제한법 제138조, 시행령 제132조, 시행규칙 제59조 기준. 2026-12-11 현행 법령 기준.'
OGDESC = '조세특례제한법 제138조·시행령 제132조·시행규칙 제59조'
TAGS = ['간주익금', '임대보증금', '부동산임대법인', '법인세', '가족법인', '부산세무사']
ALTS = ['임대보증금 간주익금 (표지)', '임대보증금 간주익금 (상담 질문)', '임대보증금 간주익금 (적용 요건)', '임대보증금 간주익금 (O·X 퀴즈)', '임대보증금 간주익금 (계산)', '임대보증금 간주익금 (줄이는 방법)', '임대보증금 간주익금 (상담 안내)']

BODY = '''<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
상가 건물을 법인 명의로 사서 임대하시는 대표님들이 결산 때 자주 물으십니다. <b>"보증금은 돌려줄 돈인데, 왜 법인세 계산에 들어가나요?"</b> 대출을 많이 끼고 임대업을 주로 하는 법인은, 받은 보증금을 은행에 넣어 두었다면 받았을 이자만큼을 수익으로 보는 <b>간주익금</b> 규정이 있기 때문입니다. 오늘은 그 요건과 계산법을 정리해 드리겠습니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li>① <b>부동산임대업이 주업</b>(임대 자산이 자산총액의 50% 이상)이고 ② <b>차입금이 자기자본의 2배를 넘는</b> 영리 내국법인이 대상입니다.</li><li>주택이 아닌 부동산의 보증금·전세금에 대해 <b>(보증금 적수 − 건물 건설비 적수) ÷ 365 × 3.1% − 임대사업 금융수익</b>을 익금에 더합니다.</li><li>계산 결과가 0보다 작으면 없는 것으로 봅니다. 보증금을 건물 건설비 이상으로 받는지, 차입금 비율이 얼마인지부터 확인하세요.</li></ol>
<div class="small" style="margin-top:8px">(조세특례제한법 제138조, 시행령 제132조, 시행규칙 제59조 / 2026-12-11 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"법인 상가 보증금이 20억 원인데, 결산하면서 보증금 때문에 익금이 생긴다고 들었습니다."</div>

<h2>사례로 먼저 보겠습니다</h2>
<p>한○○ 대표님(가칭)의 법인은 상가 건물 한 동을 임대하는 것이 주된 사업이고, 건물 매입 때 받은 대출이 많아 <b>차입금이 자기자본의 2배를 넘습니다</b>. 1년 내내 받은 보증금은 <b>20억 원</b>, 건물 취득가액(토지 제외, 전부 임대)은 <b>12억 원</b>, 임대사업 부분에서 생긴 예금이자는 <b>500만 원</b>입니다.</p>
<p class="small">※ 이해를 돕기 위해 구성한 가상 사례입니다.</p>

<h2>1. 적용 요건</h2>
<div class="tbl"><table>
<tr><th>요건</th><th>내용</th><th>근거</th></tr>
<tr><td>대상 법인</td><td>영리 내국법인(비영리법인 제외)으로 <b>부동산임대업이 주업</b> — 사업연도 종료일 현재 자산총액 중 임대사업 자산가액이 50% 이상</td><td>조특령 제132조③</td></tr>
<tr><td>차입금 기준</td><td>차입금 적수가 <b>자기자본 적수의 2배</b>를 넘을 것(자기자본은 순자산과 납입자본금 중 큰 금액)</td><td>조특령 제132조①</td></tr>
<tr><td>대상 보증금</td><td><b>주택(부속토지 포함)을 뺀</b> 부동산·부동산 권리의 보증금·전세금 등</td><td>조특법 제138조①, 조특령 제132조④</td></tr>
</table></div>
<p>차입금에서는 주택도시기금에서 빌린 돈, 이미 지급이자가 손금불산입된 차입금 등을 뺍니다(조특령 제132조②). 건설비상당액은 건물의 취득가액(자본적 지출 포함, 재평가차액 제외, <b>토지가액 제외</b>)에 임대면적 비율을 곱해 계산합니다(시행규칙 제59조②). 남의 건물을 빌려 다시 세를 놓으면 전대보증금에서 임차보증금을 빼고 계산합니다(시행규칙 제59조③).</p>

<h2>2. 한○○ 대표님 사례 계산</h2>
<div class="tbl"><table>
<tr><th>구분</th><th>금액(원)</th></tr>
<tr><td>보증금 적수 ÷ 365</td><td>2,000,000,000</td></tr>
<tr><td>건물 건설비상당액 적수 ÷ 365</td><td>△1,200,000,000</td></tr>
<tr><td>차이 × 정기예금이자율 3.1%</td><td>24,800,000</td></tr>
<tr><td>임대사업 부분 수입이자</td><td>△5,000,000</td></tr>
<tr><td><b>익금에 더할 금액(간주익금)</b></td><td><b>19,800,000</b></td></tr>
<tr><td>참고: 법인세 증가(일반 법인 10% 구간)</td><td>1,980,000</td></tr>
<tr><td>참고: 소규모 임대 법인(20% 세율)이라면</td><td>3,960,000</td></tr>
</table></div>
<p>실제로 받은 이자가 없어도 <b>1,980만 원</b>을 수익으로 보고 법인세를 계산합니다. 정기예금이자율은 법인세법 시행규칙 제6조에서 정하는 이율(2026년 현재 연 3.1%)로, 해마다 바뀔 수 있습니다(조특법 시행규칙 제59조④). 법인세율은 2026년 1월 1일 이후 시작하는 사업연도 기준입니다(<a href="/column/144-corporate-tax-rate-2026.html">칼럼 144</a>, 소규모 임대 법인은 <a href="/column/97-small-rental-corporation.html">칼럼 97</a>).</p>
<p class="small">※ python으로 계산·검산했습니다. 지방소득세는 별도입니다.</p>

<h2>3. 이렇게 점검하세요</h2>
<ul class="check">
<li>☐ 사업연도 종료일 현재 <b>임대사업 자산 비율</b>이 50% 이상인지 확인했다.</li>
<li>☐ 차입금과 자기자본의 <b>적수</b>를 계산해 2배 기준을 넘는지 확인했다(증자·감자가 있으면 기간을 나눠 계산).</li>
<li>☐ 보증금이 <b>건물 건설비(토지 제외)</b>보다 큰지, 주택 임대분이 섞여 있지 않은지 구분했다.</li>
<li>☐ 보증금을 예금 등으로 운용해 생긴 <b>임대사업 부분 금융수익</b>을 빼 주었다.</li>
<li>☐ 부가가치세 보증금 간주임대료(<a href="/column/207-commercial-deposit-deemed-rent-vat.html">칼럼 207</a>)와는 별개 제도라는 점을 알고 있다.</li>
</ul>
<p>차입금 비율과 보증금 구조를 조정하면 간주익금이 크게 달라질 수 있습니다. 결산 전에 편하게 상담해 주세요.</p>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>임대차계약서·보증금 변동 내역(월별)</td><td>보증금 적수</td></tr>
<tr><td>건물 취득 계약서·자본적 지출 내역</td><td>건설비상당액</td></tr>
<tr><td>차입금 명세·재무상태표</td><td>차입금 2배 기준</td></tr>
<tr><td>예금 이자·배당 내역</td><td>금융수익 차감</td></tr>
</table></div>
''' + _CTA

BASIS = '2026.12.11 현행 법령 기준'
def HD(): return '<div class="ver">2026 Ver.</div><div class="brand"><img src="mark.png">세무법인 인성</div>'
def FT(n, basis=True, law=''): return (f'<div class="basis">{law + " · " if law else ""}{BASIS}</div>' if basis else '') + f'<div class="pg">{n} / 7</div>'

_S217 = runpy.run_path(os.path.join(_D, 'spec217.py'))

CARDS = [
# 1 표지
f'''<div class="c bg-night">{HD()}
<div class="bokeh" style="left:90px;top:220px;width:120px;height:120px;background:#9fe0ff;opacity:.3"></div>
<div class="bokeh" style="left:860px;top:260px;width:90px;height:90px;background:#ffe3b0;opacity:.35"></div>
<div class="cv-glow"></div>
<img class="ch" src="ch/wow-magnify.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">차입금 많은 임대 법인</div><div class="t">보증금에도<br>법인세가?</div><div class="series">법인세 절세 series 12편</div></div>
{FT(1, False)}</div>''',
# 2 대화
f'''<div class="c dk bg-lilac">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#5b3fa8">대표님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:820px"><div class="who">한○○ 대표님</div><div class="say">돌려줄 <span class="mk">보증금</span>인데<br>왜 수익으로<br>잡히나요?</div></div>
<div class="bub r" style="right:60px;top:690px;width:660px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">받았을 이자를<br><span class="hl">익금으로 봐요</span></div></div>
<img class="ch" src="ch/smile-doc.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#5b3fa8">요건 보기 →</div>
{FT(2, False)}</div>''',
# 3 목록
f'''<div class="c bg-forest">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">셋 다 해당하면</div><div class="h1" style="margin-top:8px">간주익금 대상</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#e0463c">①</div><div class="tx">임대업이 주업<br><span style="color:#c0392b">임대 자산 50% 이상</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">차입금이 많음<br><span style="color:#1b5fa8">자기자본의 2배 초과</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">③</div><div class="tx">주택 아닌 부동산<br><span style="color:#1f8a57">보증금·전세금</span></div></div>
</div>
{FT(3, True, '조특법 제138조, 조특령 제132조①③④')}</div>''',
# 4 OX
f'''<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:62px;font-weight:900;line-height:1.3;letter-spacing:-2px">보증금 계산에서<br>빼 주는 건설비에<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">땅값도 들어간다?</span></div>
<div class="ox x" style="left:60px;top:600px"></div>
<img class="ch" src="ch/wow-none.svg" style="left:470px;top:580px;width:480px">
<div class="note" style="top:1000px">정답은 <b class="hl" style="font-weight:900">X</b>! 건설비상당액은<br><b style="font-weight:900">건물 취득가액(토지 제외)</b>이에요.</div>
{FT(4, True, '조특령 제132조⑥, 조특칙 제59조②')}</div>''',
# 5 계산
f'''<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">보증금 20억 · 건물 12억 · 이자 500만 (가상 사례)</div><div class="h1" style="font-size:62px;margin-top:6px">간주익금 계산</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>20억 − 12억</small><b style="color:#2fa36b">8억</b></div><div class="op">×</div><div class="bx"><small>정기예금이자율</small><b style="color:#ff5c8a">3.1%</b></div></div>
<div class="total" style="top:610px"><small>2,480만 − 수입이자 500만</small><b>1,980만 원</b><span>익금에 더하는 금액</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e"><b style="color:#e0463c">법인세 증가</b><br>· 10% 구간 198만 원<br>· 소규모 임대 법인 396만 원</div>
{FT(5, True, '조특령 제132조⑤, 법인세법 시행규칙 제6조')}</div>''',
# 6 점검
f'''<div class="c bg-pink">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#fff3c4;font-size:34px">결산 전에 확인</div><div class="h1" style="margin-top:8px">이렇게 점검</div></div>
<div class="rows" style="top:390px">
 <div class="row"><div class="ic" style="background:#2fa36b">①</div><div class="tx">차입금 비율<br><span style="color:#1f8a57">적수로 2배 비교</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">주택 임대분<br><span style="color:#1b5fa8">계산에서 제외</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">임대사업 금융수익<br><span style="color:#c0392b">이자·배당 차감</span></div></div>
</div>
{FT(6, True, '조특령 제132조①②④⑤')}</div>''',
# 7 상담 안내
_S217['CARDS'][6].replace('공익 출연 전에', '임대 법인 결산 전에').replace('<span class="hl">기한</span> 확인!', '<span class="hl">간주익금</span> 점검!').replace('2026.11.27 현행', '2026.12.11 현행'),
]
