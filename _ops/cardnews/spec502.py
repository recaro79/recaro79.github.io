import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]
CTA = runpy.run_path(os.path.join(_D, 'cta.py'))['CTA']

NUM = 502
SERIES = '40'
SLUG = 'hidden-prior-gift-found-later-gift-tax-recalculated-10-year-aggregation'
CAT = '증여세'
DATE = '2027-01-01'
TITLE = '신고 안 한 옛 증여가 나중에 드러나면 — 그 뒤 10년 안에 신고한 증여세까지 모두 합산해 다시 계산됩니다'
DESC = '같은 분(부모님은 한 분으로 봄)에게 10년 안에 받은 증여는 합산해 증여세를 계산합니다(상증법 제47조②). 그래서 신고하지 않은 옛 증여(예: 부모님이 대신 갚아 준 대출)가 세무조사로 드러나면 그 증여뿐 아니라 그 뒤 10년 안에 이미 신고·납부한 증여세도 모두 다시 계산되고, 앞서 낸 세액은 납부세액공제로 빼 줍니다(제58조). 국세청 심사-증여-2026-0024(2026.12.2.)는 선행 처분에 불복 중이어도 효력이 있는 한 합산이 적법하다고 보았습니다. 2027-01-01 현행 법령 기준.'
OGDESC = '상속세 및 증여세법 제47조②·제58조, 국세기본법 제26조의2④, 국세청 심사-증여-2026-0024'
TAGS = ['증여세', '10년합산', '재차증여', '세무조사', '대출대신상환', '부산세무사']
ALTS = ['옛 증여 적발 시 재계산 (표지)', '신고한 증여세 다시 고지 문의 (상담 질문)', '이미 낸 증여세는 끝 O·X 퀴즈', '재계산 순서 (목록)', '핵심 숫자 (숫자 타일)', '추가 세액 예시 (계산 예시)', '증여세 상담 (상담 안내)']

BODY = """<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
“몇 년 전에 신고하고 다 낸 증여세인데, 왜 또 고지서가 왔을까요?” 이런 질문의 상당수는 <b>신고하지 않았던 옛 증여</b>가 나중에 드러난 경우입니다. 증여세는 <b>10년 합산</b>이라서, 빠진 증여 하나가 그 뒤의 증여세를 줄줄이 다시 계산하게 만듭니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li>같은 분(부모님은 한 분)에게 <b>10년 안에 받은 증여</b>는 합산해 계산합니다(상증법 제47조②).</li><li>그래서 빠뜨린 옛 증여가 드러나면 <b>그 뒤 10년 안의 증여세도 모두 다시 계산</b>되고, 먼저 낸 세액은 <b>납부세액공제</b>로 빼 줍니다(제58조).</li><li>신고하지 않은 증여는 <b>15년</b>까지 과세할 수 있습니다(국세기본법 제26조의2④). 부모님이 <b>대신 갚아 준 빚</b>도 증여입니다.</li></ol>
<div class="small" style="margin-top:8px">(상속세 및 증여세법 제47조·제58조, 국세기본법 제26조의2 / 2027-01-01 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"아버지 상속세 조사에서 10여 년 전 아버지가 제 대출을 갚아 주신 게 나왔습니다. 그런데 그 뒤에 신고했던 증여세 9건까지 전부 다시 고지가 나왔어요."</div>

<h2>1. 왜 이미 낸 증여세까지 다시 계산될까요</h2>
<div class="tbl"><table>
<tr><th>조문</th><th>내용</th></tr>
<tr><td>상증법 제47조②</td><td>해당 증여일 전 <b>10년 이내</b>에 동일인(증여자가 직계존속이면 그 배우자 포함)에게 받은 증여재산가액 합계가 1천만 원 이상이면 <b>증여세 과세가액에 더함</b></td></tr>
<tr><td>상증법 제58조</td><td>더한 증여재산에 대해 납부했거나 납부할 증여세액(증여 당시 산출세액)은 <b>산출세액에서 공제</b>(한도 있음)</td></tr>
<tr><td>국세기본법 제26조의2④</td><td>상속세·증여세 부과제척기간 10년, <b>신고서를 내지 않았거나</b> 부정행위·거짓·누락 신고면 <b>15년</b></td></tr>
</table></div>
<p>즉 옛 증여 A가 드러나면 ① A에 대한 증여세가 새로 나오고, ② A로부터 10년 안에 있었던 증여 B·C의 과세가액에 A가 더해져 세율 구간이 올라가므로, B·C의 증여세도 <b>다시 계산</b>됩니다.</p>

<h2>2. 국세청 심사 결정 (2026.12.2.)</h2>
<div class="tbl"><table>
<tr><th>결정</th><th>내용</th></tr>
<tr><td>심사-증여-2026-0024<br>(기각)</td><td>상속세 조사에서 아버지가 2009년 자녀 대출 5억 원을 대신 갚은 사실이 드러나 증여세가 부과되었고, 처분청은 자녀가 2013~2018년에 신고했던 <b>증여세 9건 모두에 5억 원을 합산</b>해 다시 고지(총 1억 5천여만 원). 자녀는 5억 원 처분을 소송 중이라며 다퉜으나, 선행 처분이 취소되거나 효력이 정지되지 않은 이상 <b>합산은 적법</b>하고, 직전 합산 산출세액을 납부세액공제해 이중과세도 없다고 판단. 소송에서 5억 원 증여가 부인되면 직권으로 바로잡을 수 있다고 봄</td></tr>
</table></div>
<p class="small">※ 이 결정은 재차증여 합산과세 처분이 당초 처분과 <b>별개의 처분</b>이라는 대법원 판결(2003두9800)도 인용했습니다.</p>

<h2>3. 얼마나 늘어날까요 (가상 사례)</h2>
<p>아버지가 2016년 자녀 대출 <b>2억 원</b>을 대신 갚았는데 신고하지 않았고, 자녀는 2019년과 2022년에 각 <b>1억 원</b>을 증여받아 신고했습니다(성년 자녀 공제 5천만 원, 다른 증여 없음).</p>
<div class="tbl"><table>
<tr><th>증여</th><th>당초 신고 세액</th><th>2016년분 적발 후 세액</th></tr>
<tr><td>2016년 대출 대신 상환 2억 원</td><td>없음(미신고)</td><td><b>2,000만 원</b> + 가산세</td></tr>
<tr><td>2019년 1억 원</td><td>500만 원</td><td><b>2,000만 원</b> (합산 3억 원, 앞선 세액 2,000만 원 공제)</td></tr>
<tr><td>2022년 1억 원</td><td>1,500만 원</td><td><b>2,000만 원</b> (합산 4억 원, 앞선 세액 4,000만 원 공제)</td></tr>
<tr><td>합계</td><td>2,000만 원</td><td><b>6,000만 원</b> (추가 4,000만 원 + 가산세)</td></tr>
</table></div>
<p class="small">※ python으로 계산·검산한 가상 사례입니다(산출세액 기준, 신고세액공제·가산세 제외). 실제로는 무신고·과소신고 가산세와 납부지연 가산세가 더해질 수 있습니다.</p>

<h2>4. 이런 점을 꼭 확인하세요</h2>
<ul>
<li>부모님이 <b>대출·카드값·전세보증금을 대신 갚아 주신 것</b>도 증여입니다. 빌린 것이라면 차용증·이자 지급·상환 기록을 남기세요(<a href="/column/398-debt-repayment-funds-gift-presumption.html">칼럼 398</a>).</li>
<li>증여세를 신고할 때 <b>10년 안의 다른 증여</b>를 빠짐없이 합산했는지 확인하세요(<a href="/column/03-gift-deduction-10year-rule.html">칼럼 03</a>).</li>
<li>빠뜨린 증여를 알게 되었다면 조사 전에 <b>기한 후 신고·수정신고</b>하는 것이 가산세를 줄이는 길입니다(<a href="/column/137-gift-tax-statute-of-limitations.html">칼럼 137</a>).</li>
<li>부모님 상속세 조사에서는 생전 금융거래가 함께 살펴지므로 옛 증여가 드러나기 쉽습니다.</li>
</ul>

<h2>5. 챙겨 두실 것</h2>
<ul class="check">
<li>☐ 지난 10년간 증여세 신고서</li>
<li>☐ 부모님이 대신 낸 대출·보증금 내역</li>
<li>☐ 차용증·이자 이체 내역(빌린 경우)</li>
<li>☐ 세무서 고지서·과세예고통지서</li>
</ul>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>증여 내역표</td><td>10년 합산 대상</td></tr>
<tr><td>과세예고통지서</td><td>재계산 세액·가산세</td></tr>
<tr><td>금융거래 내역</td><td>증여 여부 소명</td></tr>
</table></div>
""" + _CTA

BASIS = '2027.01.01 현행 법령 기준'
def HD(): return '<div class="ver">2027 Ver.</div><div class="brand"><img src="mark.png">세무법인 인성</div>'
def FT(n, basis=True, law=''): return (f'<div class="basis">{law + " · " if law else ""}{BASIS}</div>' if basis else '') + f'<div class="pg">{n} / 7</div>'

CARDS = [
f"""<div class="c bg-sunset">{HD()}
<div class="bokeh" style="left:90px;top:220px;width:120px;height:120px;background:#ffe3b0;opacity:.3"></div>
<div class="bokeh" style="left:860px;top:260px;width:90px;height:90px;background:#f2c4d9;opacity:.25"></div>
<div class="cv-glow"></div>
<img class="ch" src="ch/wow-doc.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">빠뜨린 옛 증여가 드러나면</div><div class="t">낸 증여세까지<br>다시 계산돼요</div><div class="series">증여세 절세 series {SERIES}편</div></div>
{FT(1, False)}</div>""",
f"""<div class="c dk bg-lilac">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#5a3a9a">고객님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:840px"><div class="who">한○○ 님</div><div class="say">예전에 다 낸 증여세,<br>왜 또 고지가 왔죠?<br><span class="mk">이미 끝난 거 아닌가요?</span></div></div>
<div class="bub r" style="right:60px;top:690px;width:680px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">옛 증여가 드러나면<br><span class="hl">10년 합산을 다시 해요</span></div></div>
<img class="ch" src="ch/smile-thumb.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#5a3a9a">퀴즈로 확인 →</div>
{FT(2, False)}</div>""",
f"""<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:56px;font-weight:900;line-height:1.3;letter-spacing:-2px">신고하고 다 낸<br>증여세는 다시<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">바뀌지 않는다</span>?</div>
<div class="ox x" style="left:60px;top:640px"></div>
<img class="ch" src="ch/wink-none.svg" style="left:470px;top:620px;width:460px">
<div class="note" style="top:1020px">정답은 <b class="hl" style="font-weight:900">X</b>! 빠진 증여가 나오면<br><b style="font-weight:900">합산해서 다시 계산</b>해요</div>
{FT(3, True, '상증법 제47조②')}</div>""",
f"""<div class="c bg-navy">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">이렇게 다시 계산돼요</div><div class="h1" style="margin-top:8px">재차증여 합산</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#e0463c">①</div><div class="tx">옛 증여 적발<br>그 증여세 새로 부과</div></div>
 <div class="row"><div class="ic" style="background:#e08a1e">②</div><div class="tx">10년 안 뒤 증여에<br>옛 증여를 더해 재계산</div></div>
 <div class="row"><div class="ic" style="background:#3a6fd8">③</div><div class="tx">앞서 낸 세액은<br><span style="color:#2456b3">납부세액공제</span></div></div>
</div>
{FT(4, True, '상증법 제47조②·제58조')}</div>""",
f"""<div class="c bg-forest">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="font-size:34px;color:#fff3b0">증여세 합산·제척기간</div><div class="h1" style="margin-top:8px">숫자로 기억</div></div>
<div class="tiles" style="top:390px">
 <div class="tile t-blue"><div class="who">합산 기간</div><div class="amt">10년</div></div>
 <div class="tile t-green"><div class="who">합산 기준</div><div class="amt">1천만</div></div>
 <div class="tile t-orange"><div class="who">미신고 제척</div><div class="amt">15년</div></div>
 <div class="tile t-violet"><div class="who">일반 제척</div><div class="amt">10년</div></div>
</div>
<div class="abs" style="left:60px;right:60px;top:1060px;font-size:32px;font-weight:800;color:#fff">부모님은 두 분을 한 사람으로 봐요</div>
{FT(5, True, '상증법 제47조②, 국기법 제26조의2④')}</div>""",
f"""<div class="c dk bg-sky">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#1b5fa8">대출 2억 대신 상환 + 1억 두 번</div><div class="h1" style="font-size:62px;margin-top:6px">다시 계산하면?</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>당초 신고 세액</small><b style="font-size:50px">2,000만</b></div><div class="op">→</div><div class="bx"><small>재계산 세액</small><b style="font-size:50px">6,000만</b></div></div>
<div class="total" style="top:610px"><small>산출세액 기준 가상 사례</small><b>4,000만 원 추가</b><span>+ 무신고·납부지연 가산세</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e">조사 전에 먼저<br><b style="color:#e0463c">신고하는 게 유리해요!</b></div>
{FT(6, True, '심사-증여-2026-0024')}</div>""",
CTA('예전 증여가 마음에 걸리신다면,', '<span class="hl">10년 증여 내역</span>부터 정리해요!', '2027.01.01').replace('2026 Ver.', '2027 Ver.'),
]
