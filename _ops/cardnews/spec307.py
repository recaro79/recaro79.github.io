import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]

NUM = 307
SLUG = 'contract-cancellation-capital-gains-refund'
CAT = '양도소득세'
DATE = '2026-12-11'
TITLE = '양도세를 낸 뒤 매매계약이 해제됐다면 — 해제 사실을 안 날부터 3개월 안에 후발적 경정청구로 돌려받으세요, 해제권 행사·부득이한 사유의 해제·판결 확정이 대상, 세무서는 2개월 안에 답변'
DESC = '부동산을 팔고 양도소득세를 신고·납부했는데 나중에 매매계약이 해제권 행사로 해제되거나 계약 성립 후 생긴 부득이한 사유로 해제·취소된 경우, 또는 판결로 거래가 다른 것으로 확정된 경우에는 그 사유가 발생한 것을 안 날부터 3개월 안에 경정청구를 해서 낸 세금을 돌려받을 수 있습니다(국세기본법 제45조의2②, 시행령 제25조의2). 세무서는 청구일부터 2개월 안에 결과를 통지합니다. 2026-12-11 현행 법령 기준.'
OGDESC = '국세기본법 제45조의2, 시행령 제25조의2'
TAGS = ['계약해제', '후발적경정청구', '양도세환급', '경정청구', '부동산매매', '부산세무사']
ALTS = ['계약 해제 양도세 환급 (표지)', '계약 해제 양도세 환급 (상담 질문)', '계약 해제 양도세 환급 (대상 사유)', '계약 해제 양도세 환급 (O·X 퀴즈)', '계약 해제 양도세 환급 (기한)', '계약 해제 양도세 환급 (환급액)', '계약 해제 양도세 환급 (상담 안내)']

BODY = '''<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
잔금까지 받고 양도소득세를 신고·납부했는데, 그 뒤 매수인의 채무불이행 등으로 <b>매매계약이 해제</b>되어 부동산을 돌려받는 경우가 있습니다. <b>"집은 다시 제 것이 됐는데, 이미 낸 양도세는 어떻게 되나요?"</b> 이럴 때는 <b>후발적 경정청구</b>로 돌려받을 수 있지만, <b>기한이 3개월</b>로 짧습니다. 오늘은 그 요건과 절차를 정리해 드리겠습니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li>신고 후 계약이 <b>해제권 행사로 해제</b>되거나 <b>계약 성립 후 생긴 부득이한 사유로 해제·취소</b>되면 후발적 경정청구 사유입니다.</li><li>그 사유가 발생한 것을 <b>안 날부터 3개월 이내</b>에 청구해야 합니다(5년 일반 경정청구 기간과 별개).</li><li>세무서는 청구를 받은 날부터 <b>2개월 안에</b> 결과를 알려야 하고, 답이 없으면 그 뒤 불복청구를 할 수 있습니다.</li></ol>
<div class="small" style="margin-top:8px">(국세기본법 제45조의2②③, 같은 법 시행령 제25조의2 / 2026-12-11 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"땅을 팔고 양도세 2천만 원을 냈는데, 매수인이 약속을 안 지켜 계약을 해제하고 땅을 돌려받았습니다. 세금은 돌려받을 수 있나요?"</div>

<h2>1. 후발적 경정청구 사유</h2>
<div class="tbl"><table>
<tr><th>사유</th><th>근거</th></tr>
<tr><td>신고 때 근거가 된 거래가 심사·심판청구 결정이나 <b>판결</b>(화해 등 포함)로 다른 것으로 확정된 경우</td><td>국세기본법 제45조의2②1호</td></tr>
<tr><td>거래의 효력과 관계되는 계약이 <b>해제권의 행사로 해제</b>된 경우</td><td>시행령 제25조의2 2호</td></tr>
<tr><td>계약 성립 후 발생한 <b>부득이한 사유로 해제되거나 취소</b>된 경우</td><td>시행령 제25조의2 2호</td></tr>
<tr><td>거래의 효력과 관계되는 관청의 <b>허가 등이 취소</b>된 경우</td><td>시행령 제25조의2 1호</td></tr>
</table></div>
<p class="small">※ 매수인 채무불이행에 따른 해제권 행사처럼 법이 정한 사유인지가 중요합니다. 단순히 서로 합의해서 계약을 없던 일로 한 경우에는 "부득이한 사유"에 해당하는지 사실관계에 따라 따져 보아야 하므로, 해제 전에 상담받으시길 권합니다.</p>

<h2>2. 기한과 절차</h2>
<div class="tbl"><table>
<tr><th>구분</th><th>내용</th></tr>
<tr><td>청구할 수 있는 사람</td><td>과세표준신고서를 법정신고기한까지 낸 사람 또는 세무서의 결정을 받은 사람</td></tr>
<tr><td>청구 기한</td><td>사유가 발생한 것을 <b>안 날부터 3개월 이내</b></td></tr>
<tr><td>세무서 처리</td><td>청구일부터 <b>2개월 이내</b>에 경정 또는 거부 통지. 2개월 안에 통지가 없으면 그다음 날부터 이의신청·심사·심판청구 가능</td></tr>
<tr><td>참고</td><td>신고 내용 자체가 잘못된 경우의 일반 경정청구는 법정신고기한이 지난 후 <b>5년 이내</b>(제45조의2①)</td></tr>
</table></div>

<h2>3. 사례 — 얼마를 돌려받나요</h2>
<div class="tbl"><table>
<tr><th>항목</th><th>금액(원)</th></tr>
<tr><td>납부한 양도소득세</td><td>20,000,000</td></tr>
<tr><td>납부한 지방소득세(양도소득분)</td><td>2,000,000</td></tr>
<tr><td><b>환급 대상 합계</b></td><td><b>22,000,000</b></td></tr>
</table></div>
<p class="small">※ 이해를 돕기 위해 구성한 가상 사례입니다. 지방소득세는 지방세 법령에 따라 지방자치단체에 따로 경정청구합니다. 국세 환급금에는 법령에 따른 환급가산금이 붙을 수 있습니다. 계약 해제로 매수인에게서 위약금을 받았다면 그 위약금은 기타소득으로 따로 신고해야 할 수 있습니다(<a href="/column/142-contract-penalty-other-income.html">칼럼 142</a>).</p>

<h2>4. 확인해 두실 점</h2>
<ul class="check">
<li>☐ 해제 통지서·<b>내용증명</b>·판결문 등 해제 사유와 날짜를 증명할 자료를 보관했다.</li>
<li>☐ 해제를 <b>안 날부터 3개월</b> 기한을 달력에 표시했다.</li>
<li>☐ 지방소득세도 <b>따로 경정청구</b>해야 한다는 점을 알았다(<a href="/column/301-capital-gains-local-income-tax.html">칼럼 301</a>).</li>
<li>☐ 일반 경정청구 사유(공제 누락 등)도 함께 검토했다(<a href="/column/109-income-tax-refund-claim.html">칼럼 109</a>).</li>
</ul>
<p>계약 해제는 민사 절차와 세금 절차가 함께 움직입니다. 해제를 진행하시기 전에 세금 환급까지 같이 설계해 드리겠습니다.</p>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>매매계약서·해제 통지서(내용증명)·판결문</td><td>해제 사유·해제일</td></tr>
<tr><td>양도소득세·지방소득세 신고서·납부 영수증</td><td>환급 대상 세액</td></tr>
<tr><td>등기부등본(소유권 회복 여부)</td><td>거래 효력</td></tr>
</table></div>
''' + _CTA

BASIS = '2026.12.11 현행 법령 기준'
def HD(): return '<div class="ver">2026 Ver.</div><div class="brand"><img src="mark.png">세무법인 인성</div>'
def FT(n, basis=True, law=''): return (f'<div class="basis">{law + " · " if law else ""}{BASIS}</div>' if basis else '') + f'<div class="pg">{n} / 7</div>'

_S217 = runpy.run_path(os.path.join(_D, 'spec217.py'))

CARDS = [
# 1 표지
f'''<div class="c bg-sunset">{HD()}
<div class="bokeh" style="left:90px;top:220px;width:120px;height:120px;background:#ffe3b0;opacity:.3"></div>
<div class="bokeh" style="left:860px;top:260px;width:90px;height:90px;background:#ffd0e0;opacity:.35"></div>
<div class="cv-glow"></div>
<img class="ch" src="ch/wow-doc.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">매매계약 해제와 양도세</div><div class="t">이미 낸 양도세,<br>돌려받을 수 있나요?</div><div class="series">양도세 절세 series 35편</div></div>
{FT(1, False)}</div>''',
# 2 대화
f'''<div class="c dk bg-cream">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#a0522d">고객님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:820px"><div class="who">강○○ 님</div><div class="say">계약이 <span class="mk">해제</span>돼서<br>땅을 돌려받았어요.<br>양도세는요?</div></div>
<div class="bub r" style="right:60px;top:690px;width:660px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">안 날부터 <span class="hl">3개월 안</span><br>경정청구하세요</div></div>
<img class="ch" src="ch/smile-doc.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#a0522d">사유 보기 →</div>
{FT(2, False)}</div>''',
# 3 대상 사유
f'''<div class="c bg-forest">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">후발적 경정청구</div><div class="h1" style="margin-top:8px">대상 사유</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#2fa36b">①</div><div class="tx">해제권 행사로<br><span style="color:#1f8a57">계약 해제</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">계약 후 부득이한 사유<br><span style="color:#1b5fa8">해제·취소</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">판결 등으로<br><span style="color:#c0392b">거래가 달리 확정</span></div></div>
</div>
{FT(3, True, '국세기본법 제45조의2②, 시행령 제25조의2')}</div>''',
# 4 OX
f'''<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:62px;font-weight:900;line-height:1.3;letter-spacing:-2px">계약 해제 후<br>5년 안에만 청구하면<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">된다?</span></div>
<div class="ox x" style="left:60px;top:600px"></div>
<img class="ch" src="ch/wow-none.svg" style="left:470px;top:580px;width:480px">
<div class="note" style="top:1000px">정답은 <b class="hl" style="font-weight:900">X</b>! 후발적 사유는<br><b style="font-weight:900">안 날부터 3개월</b>이에요.</div>
{FT(4, True, '국세기본법 제45조의2②')}</div>''',
# 5 기한
f'''<div class="c bg-night">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:34px">짧으니 서두르세요</div><div class="h1" style="margin-top:8px">기한과 절차</div></div>
<div class="rows" style="top:390px">
 <div class="row"><div class="ic" style="background:#e0463c">①</div><div class="tx">해제를 안 날부터<br><span style="color:#c0392b">3개월 안 청구</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">세무서 답변<br><span style="color:#1b5fa8">2개월 안</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">③</div><div class="tx">답이 없으면<br><span style="color:#1f8a57">불복청구 가능</span></div></div>
</div>
{FT(5, True, '국세기본법 제45조의2②③')}</div>''',
# 6 환급액
f'''<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">양도세 2천만 원 낸 경우 (가상)</div><div class="h1" style="font-size:62px;margin-top:6px">돌려받을 세금</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>양도소득세</small><b style="color:#2fa36b;font-size:60px">2,000만</b></div><div class="op">+</div><div class="bx"><small>지방소득세</small><b style="color:#ff5c8a;font-size:60px">200만</b></div></div>
<div class="total" style="top:610px"><small>환급 대상 합계</small><b>2,200만 원</b><span>지방소득세는 지자체에 따로 청구</span></div>
<img class="ch" src="ch/smile-piggy.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e"><b style="color:#e0463c">받은 위약금</b>은<br>기타소득으로<br>따로 신고할 수 있어요</div>
{FT(6, True, '국세기본법 제45조의2, 소득세법 제21조')}</div>''',
# 7 상담 안내
_S217['CARDS'][6].replace('공익 출연 전에', '계약 해제 전에').replace('<span class="hl">기한</span> 확인!', '<span class="hl">환급</span>까지 설계!').replace('2026.11.27 현행', '2026.12.11 현행'),
]
