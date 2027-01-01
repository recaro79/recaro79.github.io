import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]
CTA = runpy.run_path(os.path.join(_D, 'cta.py'))['CTA']

NUM = 477
SERIES = '33'
SLUG = 'husband-name-land-marital-joint-property-not-prior-gift'
CAT = '상속세'
DATE = '2027-01-01'
TITLE = '남편 명의로 부부가 평생 함께 모은 땅, 보상금 일부를 아내 통장으로 받으셨다면 — 부부 공동재산으로 입증되면 사전증여가 아니어서 상속세에 더하지 않는다는 심판례가 있습니다'
DESC = '남편 명의 토지의 수용보상금 중 일부를 아내 계좌로 받은 것을 세무서가 사전증여로 보아 증여세와 상속세를 과세한 사안에서, 조세심판원은 아내가 장사·근로 등으로 남편보다 많은 소득을 올려 취득 차입금을 함께 갚았고 당시 농촌 관행상 가장 명의로 등기한 점 등을 들어 부부의 공유재산으로 보고 과세를 취소했습니다(조심 2018중2488, 2018.11.19.). 민법은 혼인 중 자기 명의로 취득한 재산을 특유재산으로 보므로(제830조①) 공동 형성 사실의 입증이 관건입니다. 2027-01-01 현행 법령 기준.'
OGDESC = '상속세 및 증여세법 제13조①·제28조·제53조, 민법 제830조, 조심 2018중2488'
TAGS = ['상속세', '사전증여', '부부공유재산', '보상금', '증여세', '부산세무사']
ALTS = ['부부 공동재산 사전증여 아님 (표지)', '보상금 아내 통장 문의 (상담 질문)', '남편 명의면 무조건 남편 것 O·X 퀴즈', '심판원이 본 사정 (목록)', '핵심 숫자 (숫자 타일)', '가산 여부 세액 차이 (계산 예시)', '상속세 사전증여 (상담 안내)']

BODY = """<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
예전에는 부부가 함께 번 돈으로 산 땅이나 집도 <b>남편 명의</b>로 등기하는 경우가 흔했습니다. 그 땅이 수용되거나 팔려 대금 일부를 아내 통장으로 옮겨 두었다가 남편이 돌아가시면, 세무서는 이를 <b>남편이 아내에게 준 사전증여</b>로 보아 상속세에 더하려고 합니다. 이때 <b>원래 부부 공동재산</b>이었다는 점을 입증해 과세가 취소된 심판례가 있습니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li>돌아가시기 전 10년 안에 배우자 등 상속인에게 준 재산은 <b>사전증여</b>로 상속세 과세가액에 더합니다(상증법 제13조①1호).</li><li>그러나 남편 명의 재산이 실제로는 <b>부부가 함께 번 돈으로 산 공유재산</b>이라면, 그 대금 중 아내 몫을 받은 것은 증여가 아니라는 심판례가 있습니다(조심 2018중2488, 취소).</li><li>민법은 혼인 중 <b>자기 명의로 취득한 재산은 그 사람 것</b>(특유재산)으로 보므로, 아내의 소득·기여를 보여 주는 <b>객관적 자료</b>가 꼭 필요합니다(민법 제830조).</li></ol>
<div class="small" style="margin-top:8px">(상속세 및 증여세법 제13조·제28조·제53조, 민법 제830조 / 2027-01-01 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"남편과 50년 가까이 농사짓고 장사해서 산 땅인데 등기는 남편 이름으로 했습니다. 땅이 수용되면서 보상금 일부를 제 통장에 넣었는데, 남편이 돌아가시니 세무서에서 증여라고 합니다."</div>

<h2>1. 법은 이렇게 정하고 있습니다</h2>
<div class="tbl"><table>
<tr><th>조문</th><th>내용</th></tr>
<tr><td>상증법 제13조①1호</td><td>상속개시일 전 <b>10년 이내</b>에 피상속인이 상속인에게 증여한 재산가액은 상속세 과세가액에 가산</td></tr>
<tr><td>상증법 제53조1호</td><td>배우자에게서 받은 증여는 10년간 6억 원까지 증여재산공제</td></tr>
<tr><td>상증법 제28조①</td><td>가산한 증여재산에 대한 증여세 산출세액은 상속세에서 공제</td></tr>
<tr><td>민법 제830조</td><td>① 혼인 전부터 가진 재산과 <b>혼인 중 자기 명의로 취득한 재산은 특유재산</b> ② 누구 것인지 분명하지 않은 재산은 <b>부부 공유로 추정</b></td></tr>
</table></div>

<h2>2. 조세심판원은 이렇게 봤습니다</h2>
<div class="tbl"><table>
<tr><th>결정</th><th>내용</th></tr>
<tr><td>조심 2018중2488<br>(2018.11.19., 취소)</td><td>남편 명의 토지(1977~2006년 취득)가 수용되어 받은 보상금 중 약 38%를 아내 계좌로 입금 → 세무서는 사전증여로 보아 증여세·상속세 과세.<br>심판원은 ① 취득 당시 남편 소득이 매우 적었던 반면 아내는 통닭집 운영·근로 등으로 <b>남편보다 2배 이상 소득</b>이 있었던 점 ② 빌린 돈으로 땅을 사고 부부 소득으로 갚았다는 진술과 이웃 23명의 확인 ③ 당시 농촌에서 <b>가장 명의로 등기하던 관행</b> ④ 아내 명의 부동산이 전혀 없었던 점 등을 들어 <b>부부 공유재산</b>으로 보고 과세 취소</td></tr>
</table></div>
<p class="small">※ 처분청은 혼인 중 공유적 권리는 이혼 시 재산분할 때에만 인정된다는 판결(서울고법 2005누19933)을 근거로 반대했습니다. 심판원이 사실관계를 보고 판단한 사건이므로, 같은 주장을 하려면 <b>소득·상환 자료</b>가 뒷받침되어야 합니다.</p>

<h2>3. 가산 여부에 따라 이만큼 달라집니다 (가상 사례)</h2>
<p>남편 명의 땅 보상금 중 4억 원을 돌아가시기 3년 전 아내 계좌로 받았고, 상속세 과세표준이 10억~30억 원 구간(세율 40%)에 있는 경우입니다.</p>
<div class="tbl"><table>
<tr><th>구분</th><th>사전증여로 볼 때</th><th>공유재산으로 인정될 때</th></tr>
<tr><td>상속세 과세가액</td><td>+ 4억 원 가산</td><td>가산하지 않음</td></tr>
<tr><td>증여세</td><td>배우자공제 6억 원 안이면 0원</td><td>해당 없음</td></tr>
<tr><td><b>늘어나는 상속세(대략)</b></td><td><b>약 1억 6,000만 원</b></td><td><b>0원</b></td></tr>
</table></div>
<p class="small">※ 가상 사례이며 한계세율로 어림한 금액입니다. 실제로는 배우자상속공제 한도, 상속공제 종합한도(제24조) 등에 따라 달라집니다(세율: 상증법 제26조).</p>

<h2>4. 이런 점을 꼭 확인하세요</h2>
<ul>
<li>아내(또는 남편)의 <b>과거 사업자등록·소득 자료</b>는 국세청 자료로 발급받을 수 있습니다. 오래된 자료일수록 미리 챙겨 두세요.</li>
<li>취득 당시 <b>빌린 돈과 그 상환 흐름</b>(누구 돈으로 갚았는지)이 핵심입니다.</li>
<li>이웃·친지의 확인서는 보조 자료일 뿐이고, 금융·소득 자료가 함께 있어야 힘이 실립니다.</li>
<li>사전증여재산 가산 기본은 <a href="/column/15-prior-gift-inheritance-addition.html">칼럼 15</a>를 참고하세요.</li>
</ul>

<h2>5. 챙겨 두실 것</h2>
<ul class="check">
<li>☐ 부부 각자의 소득 자료(사업·근로소득, 연도별)</li>
<li>☐ 부동산 취득 당시 자금 출처·차입·상환 기록</li>
<li>☐ 보상금·매각대금 입출금 내역</li>
<li>☐ 사업장(가게) 운영 기록, 농업 종사 자료</li>
</ul>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>소득금액증명·폐업사실증명</td><td>배우자의 경제활동·기여</td></tr>
<tr><td>부동산 취득·양도 내역</td><td>취득 시기·자금</td></tr>
<tr><td>계좌 거래내역</td><td>대금 흐름, 사전증여 여부</td></tr>
</table></div>
""" + _CTA

BASIS = '2027.01.01 현행 법령 기준'
def HD(): return '<div class="ver">2027 Ver.</div><div class="brand"><img src="mark.png">세무법인 인성</div>'
def FT(n, basis=True, law=''): return (f'<div class="basis">{law + " · " if law else ""}{BASIS}</div>' if basis else '') + f'<div class="pg">{n} / 7</div>'

CARDS = [
f"""<div class="c bg-night">{HD()}
<div class="bokeh" style="left:90px;top:220px;width:120px;height:120px;background:#ffe3b0;opacity:.25"></div>
<div class="bokeh" style="left:860px;top:260px;width:90px;height:90px;background:#d9f2c4;opacity:.3"></div>
<div class="cv-glow"></div>
<img class="ch" src="ch/wow-magnify.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">남편 명의, 부부가 함께 모은 땅</div><div class="t">아내 몫 보상금은<br>증여가 아닐 수도</div><div class="series">상속세 절세 series {SERIES}편</div></div>
{FT(1, False)}</div>""",
f"""<div class="c dk bg-cream">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#8a5a12">고객님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:840px"><div class="who">김○○ 어르신</div><div class="say">평생 같이 벌어 산 땅,<br>보상금 일부를 내 통장에…<br><span class="mk">이게 증여래요</span></div></div>
<div class="bub r" style="right:60px;top:690px;width:680px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">공동재산이면<br><span class="hl">증여 아니에요</span></div></div>
<img class="ch" src="ch/smile-thumb.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#8a5a12">퀴즈로 확인 →</div>
{FT(2, False)}</div>""",
f"""<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:58px;font-weight:900;line-height:1.3;letter-spacing:-2px">남편 명의 재산은<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">무조건</span> 남편 것이라<br>아내 몫도 증여다?</div>
<div class="ox x" style="left:60px;top:640px"></div>
<img class="ch" src="ch/wink-none.svg" style="left:470px;top:620px;width:460px">
<div class="note" style="top:1020px">정답은 <b class="hl" style="font-weight:900">X</b>! 공동 형성이 입증되면<br><b style="font-weight:900">공유재산</b>으로 봐요</div>
{FT(3, True, '조심 2018중2488')}</div>""",
f"""<div class="c bg-navy">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">심판원이 본 사정</div><div class="h1" style="margin-top:8px">이런 자료가 힘</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#3d8bff">①</div><div class="tx">아내 소득이 더 많음<br><span style="color:#1b5fa8">가게·근로 소득 자료</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">②</div><div class="tx">빚 내서 사고 함께 상환<br><span style="color:#1f8a57">상환 흐름</span></div></div>
 <div class="row"><div class="ic" style="background:#e08a1e">③</div><div class="tx">가장 명의 등기 관행<br><span style="color:#b36b12">아내 명의 재산 없음</span></div></div>
</div>
{FT(4, True, '조심 2018중2488')}</div>""",
f"""<div class="c bg-forest">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="font-size:34px;color:#fff3b0">사전증여 가산</div><div class="h1" style="margin-top:8px">숫자로 기억</div></div>
<div class="tiles" style="top:390px">
 <div class="tile t-blue"><div class="who">상속인 증여</div><div class="amt" style="font-size:50px">10년 가산</div></div>
 <div class="tile t-green"><div class="who">배우자 공제</div><div class="amt" style="font-size:50px">6억 원</div></div>
 <div class="tile t-orange"><div class="who">민법 원칙</div><div class="amt" style="font-size:50px">명의자 것</div></div>
 <div class="tile t-violet"><div class="who">입증 책임</div><div class="amt" style="font-size:50px">납세자</div></div>
</div>
<div class="abs" style="left:60px;right:60px;top:1060px;font-size:32px;font-weight:800;color:#fff">객관적 소득·금융 자료가 핵심</div>
{FT(5, True, '상증법 제13조①·제53조, 민법 제830조')}</div>""",
f"""<div class="c dk bg-sky">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#1b5fa8">보상금 4억 · 세율 40% 구간 (가상)</div><div class="h1" style="font-size:62px;margin-top:6px">상속세 차이</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>사전증여</small><b style="font-size:50px">+1.6억</b></div><div class="op">vs</div><div class="bx"><small>공유재산</small><b style="font-size:54px">0원</b></div></div>
<div class="total" style="top:610px"><small>달라지는 상속세(어림)</small><b>약 1억 6천만 원</b><span>한계세율 40% 기준 어림값</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e">옛 소득 자료는<br><b style="color:#e0463c">미리 발급해 두세요!</b></div>
{FT(6, True, '상증법 제26조')}</div>""",
CTA('부부가 함께 모은 재산이라면,', '<span class="hl">기여 자료</span>부터 챙겨요!', '2027.01.01').replace('2026 Ver.', '2027 Ver.'),
]
