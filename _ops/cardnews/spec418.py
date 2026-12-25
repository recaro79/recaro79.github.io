import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]
CTA = runpy.run_path(os.path.join(_D, 'cta.py'))['CTA']


NUM = 418
SLUG = 'exit-tax-reentry-after-5-years-acquisition-price-2027'
CAT = '양도소득세'
DATE = '2026-12-25'
TITLE = '[2027년 개정] 국외전출세를 내고 해외에서 5년 넘게 살다 돌아와 그 주식을 파신다면 — 2027년 이후 다시 입국하신 분부터는 출국일 시가를 취득가액으로 계산해 같은 이익에 두 번 과세되지 않도록 바뀝니다'
DESC = '2026년 12월 22일 개정된 소득세법 제118조의17제5항(신설)에 따라 국외전출세(출국 시 주식 양도 의제 양도소득세)를 낸 국외전출자가 출국일부터 5년이 지난 뒤 다시 입국해 거주자가 된 후 그 주식을 실제로 양도할 때, 실제 양도가액이 출국 당시 양도가액(출국일 시가) 이상이면 출국일 시가를 취득가액으로 합니다. 2027년 1월 1일 이후 다시 입국한 경우부터 적용합니다(부칙 제15조). 5년 안에 팔지 않고 돌아오면 낸 세금을 환급받는 제도(같은 조 제1항)와 함께 정리했습니다.'
OGDESC = '소득세법 제118조의17(2027.1.1. 시행), 부칙(법률 제22151호) 제15조'
TAGS = ['국외전출세', '해외이주', '대주주', '양도소득세', '세법개정', '부산세무사']
ALTS = ['국외전출세 재입국 (표지)', '국외전출세 재입국 (상담 질문)', '국외전출세 재입국 두 경우', '국외전출세 재입국 (O·X 퀴즈)', '국외전출세 재입국 (계산 예시)', '국외전출세 재입국 (적용 요건)', '국외전출세 재입국 (상담 안내)']

BODY = """<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
주식을 많이 가진 대주주가 해외로 이주하면, 주식을 팔지 않았어도 출국일에 판 것으로 보고 양도소득세를 내는 <b>국외전출세</b>가 있습니다(<a href="/column/169-emigration-exit-tax-shares.html">칼럼 169</a>). 그런데 해외에서 <b>5년 넘게</b> 살다가 다시 돌아와 그 주식을 실제로 팔면, 출국 때 이미 세금을 낸 이익에 또 세금이 붙는 것 아닌가 하는 걱정이 있었습니다. <b>2026년 12월 22일 개정된 소득세법</b>은 이런 경우 <b>출국일 시가를 취득가액</b>으로 보도록 조문을 새로 넣었습니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li><b>출국일부터 5년 안에</b> 주식을 팔지 않고 다시 들어와 거주자가 되면, 그날부터 <b>1년 안에 신청</b>해 낸 국외전출세를 돌려받습니다(가산세분 제외, 소득세법 제118조의17①).</li><li>국외전출세를 <b>낸</b> 분이 출국일부터 <b>5년이 지난 뒤</b> 다시 들어와 그 주식을 팔 때, 실제 양도가액이 <b>출국일 시가 이상</b>이면 <b>출국일 시가를 취득가액</b>으로 합니다(같은 조 ⑤ 신설).</li><li>⑤는 <b>2027년 1월 1일 이후 다시 입국</b>한 경우부터 적용됩니다(부칙 제15조).</li></ol>
<div class="small" style="margin-top:8px">(소득세법 제118조의17(2027.1.1. 시행), 부칙(법률 제22151호, 2026.12.22.) 제15조 / 2026-12-25 공포 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"10년 전 이민 가면서 회사 주식에 국외전출세를 냈습니다. 이제 한국으로 돌아와 그 주식을 팔려는데, 처음 산 값으로 다시 계산하면 세금을 두 번 내는 것 아닌가요?"</div>

<h2>1. 돌아오는 시점에 따라 달라집니다</h2>
<div class="tbl"><table>
<tr><th>구분</th><th>출국일부터 5년 안에 귀국</th><th>5년이 지나 귀국 (2027년~)</th></tr>
<tr><td>조건</td><td>주식을 팔지 않고 다시 입국해 거주자가 됨</td><td>국외전출세를 납부했고, 다시 입국한 거주자가 그 주식을 실제로 양도</td></tr>
<tr><td>효과</td><td>낸 세금 <b>환급</b>(또는 납부유예 세액 취소)</td><td>실제 양도가액 ≥ 출국일 시가이면 <b>출국일 시가 = 취득가액</b></td></tr>
<tr><td>절차·기한</td><td>사유 발생일부터 <b>1년 안</b>에 환급·취소 신청</td><td>실제 양도 때 양도소득세 신고</td></tr>
<tr><td>근거</td><td>소득세법 제118조의17①②</td><td>같은 조 ⑤(신설)</td></tr>
</table></div>
<p class="small">※ 5년 안에 거주자에게 <b>증여</b>하거나 상속인이 <b>상속</b>받은 경우에도 환급(유예 취소)을 신청할 수 있습니다(같은 조 ①2호·3호). 출국 전 보유현황 미신고로 더해진 가산세분은 환급되지 않습니다(같은 조 ③).</p>

<h2>2. 계산 예시 (가상 사례)</h2>
<p>대주주인 분이 <b>5억 원</b>에 취득한 주식을 갖고 출국했고, 출국일 시가는 <b>20억 원</b>이었습니다(국외전출세 산출세액 3억 5,937만 5천 원 납부). 7년 뒤인 2027년 이후 다시 입국해 거주자가 되었고, 대주주로서 그 주식을 <b>25억 원</b>에 팔았다고 가정합니다.</p>
<div class="tbl"><table>
<tr><th>구분</th><th>처음 취득가액(5억 원) 기준</th><th>출국일 시가(20억 원)를 취득가액으로</th></tr>
<tr><td>양도차익</td><td>20억 원</td><td><b>5억 원</b></td></tr>
<tr><td>과세표준(기본공제 250만 원)</td><td>19억 9,750만 원</td><td>4억 9,750만 원</td></tr>
<tr><td>산출세액(20%·25%)</td><td>4억 8,437만 5천 원</td><td><b>1억 937만 5천 원</b></td></tr>
</table></div>
<p class="small">※ python으로 계산·검산한 가상 사례입니다(필요경비는 취득가액만, 지방소득세 별도). 개정 조문에 따라 출국일 시가를 취득가액으로 하면 산출세액이 <b>3억 7,500만 원</b> 줄어듭니다. 실제로 팔 때 가격이 출국일 시가보다 <b>낮다면</b> 이 신설 규정은 적용되지 않으니(조문상 "같거나 높은 경우"), 매도 전에 꼭 상담받으세요.</p>

<h2>3. 이렇게 점검하세요</h2>
<ul class="check">
<li>☐ 출국 때 낸 <b>국외전출세 신고서·납부 영수증</b>과 출국일 시가 자료를 보관하세요.</li>
<li>☐ 귀국 예정일이 출국일부터 <b>5년 안</b>인지, 지났는지 확인하세요. 5년 안이면 환급 신청 기한(1년)을 놓치지 마세요.</li>
<li>☐ 5년이 지나 돌아오셨다면 <b>2027년 1월 1일 이후 입국</b>인지 확인하세요(신설 규정 적용 시기).</li>
<li>☐ 팔려는 가격이 <b>출국일 시가 이상</b>인지 비교해 보세요.</li>
<li>☐ 2027년 이후 출국분부터 해외주식도 국외전출세 대상이 되는 내용은 <a href="/column/169-emigration-exit-tax-shares.html">칼럼 169</a>를 참고하세요.</li>
</ul>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>국외전출세 신고서·납부 내역</td><td>출국일 시가·납부 여부</td></tr>
<tr><td>출입국사실증명</td><td>출국일·재입국일</td></tr>
<tr><td>주식 취득 계약서·잔고증명</td><td>취득가액·보유 주식</td></tr>
<tr><td>매도 예정 가격 자료</td><td>신설 규정 적용 여부</td></tr>
</table></div>
""" + _CTA
BASIS = '2026.12.25 현행 법령 기준'
def HD(): return '<div class="ver">2026 Ver.</div><div class="brand"><img src="mark.png">세무법인 인성</div>'
def FT(n, basis=True, law=''): return (f'<div class="basis">{law + " · " if law else ""}{BASIS}</div>' if basis else '') + f'<div class="pg">{n} / 7</div>'

CARDS = [
f"""<div class="c bg-night">{HD()}
<div class="bokeh" style="left:90px;top:220px;width:120px;height:120px;background:#bfe3ff;opacity:.25"></div>
<div class="bokeh" style="left:860px;top:260px;width:90px;height:90px;background:#ffe3b0;opacity:.3"></div>
<div class="cv-glow"></div>
<img class="ch" src="ch/smile-calc.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">이민 갔다 돌아와 주식을 판다면</div><div class="t">국외전출세,<br>두 번 내지 않아요</div><div class="series">양도세 절세 series 52편</div></div>
{FT(1, False)}</div>""",
f"""<div class="c dk bg-cream">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#a0522d">고객님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:840px"><div class="who">강○○ 님</div><div class="say">이민 갈 때 국외전출세를 냈는데<br>돌아와서 그 주식을 팔면<br><span class="mk">세금을 또 내나요?</span></div></div>
<div class="bub r" style="right:60px;top:690px;width:680px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px"><span class="hl">출국일 시가</span>를<br>취득가액으로 봐요</div></div>
<img class="ch" src="ch/smile-thumb.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#a0522d">2027년 개정 →</div>
{FT(2, False)}</div>""",
f"""<div class="c bg-navy">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">돌아오는 시점에 따라</div><div class="h1" style="margin-top:8px">두 가지 경우</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#3d8bff">①</div><div class="tx">5년 안에 귀국(안 팔고)<br><span style="color:#1b5fa8">1년 안 신청 → 환급</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">②</div><div class="tx">5년 지나 귀국 후 양도<br><span style="color:#c0392b">출국일 시가 = 취득가액</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">③</div><div class="tx">②는 2027.1.1. 이후<br><span style="color:#1f8a57">다시 입국한 분부터</span></div></div>
</div>
{FT(3, True, '소득세법 제118조의17①⑤')}</div>""",
f"""<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:60px;font-weight:900;line-height:1.3;letter-spacing:-2px">출국일 시가보다<br>싸게 팔아도<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">새 규정 적용?</span></div>
<div class="ox x" style="left:60px;top:640px"></div>
<img class="ch" src="ch/wow-none.svg" style="left:470px;top:620px;width:460px">
<div class="note" style="top:1020px">정답은 <b class="hl" style="font-weight:900">X</b>! 실제 양도가액이<br><b style="font-weight:900">출국일 시가 이상</b>일 때만이에요.</div>
{FT(4, True, '소득세법 제118조의17⑤')}</div>""",
f"""<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">취득 5억 · 출국일 20억 · 귀국 후 25억 (가상)</div><div class="h1" style="font-size:62px;margin-top:6px">양도세 산출세액</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>취득가액 5억</small><b style="font-size:50px">4.84억</b></div><div class="op">→</div><div class="bx"><small>취득가액 20억</small><b style="color:#e0463c;font-size:50px">1.09억</b></div></div>
<div class="total" style="top:610px"><small>차익 20억 → 5억</small><b>3억 7,500만 원↓</b><span>지방소득세 별도</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e">같은 이익에<br><b style="color:#2fa36b">두 번 과세 방지</b></div>
{FT(5, True, '소득세법 제104조①11호 · 제118조의17⑤')}</div>""",
f"""<div class="c bg-sunset">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:34px">새 규정 적용 요건</div><div class="h1" style="margin-top:8px">세 가지 확인</div></div>
<div class="rows" style="top:390px">
 <div class="row"><div class="ic" style="background:#3d8bff">①</div><div class="tx">출국 때<br><span style="color:#1b5fa8">국외전출세 납부</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">②</div><div class="tx">출국일부터 5년 후<br><span style="color:#1f8a57">2027년 이후 재입국</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">실제 양도가액이<br><span style="color:#c0392b">출국일 시가 이상</span></div></div>
</div>
<div class="abs" style="left:60px;right:60px;top:1060px;font-size:34px;font-weight:800;color:#fff">출국 당시 신고서를 꼭 보관하세요!</div>
{FT(6, True, '소득세법 제118조의17⑤ · 부칙 제15조')}</div>""",
CTA('이민 후 귀국해 주식을 파신다면,', '<span class="hl">취득가액</span>부터 확인!', '2026.12.25'),
]
