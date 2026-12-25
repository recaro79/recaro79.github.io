import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]
CTA = runpy.run_path(os.path.join(_D, 'cta.py'))['CTA']

NUM = 346
SLUG = 'treasury-stock-deemed-dividend-2027'
CAT = '법인세'
DATE = '2026-12-25'
TITLE = '회사가 대표님 주식을 사들이면(자기주식 취득) 2027년부터는 양도소득이 아니라 배당소득입니다 — 비상장회사 자기주식 취득 차익은 의제배당, 법인의 자기주식 처분이익은 익금불산입·처분손실은 손금불산입'
DESC = '2026년 12월 22일 공포된 개정 소득세법(법률 제22151호) 제17조②1호의2·제94조①3호와 개정 법인세법(법률 제22148호) 제16조①1호의2·제17조①7호·제20조3호로, 2027년 1월 1일 이후 법인이 자기주식등을 취득하면 주주가 받는 대가 중 주식 취득가액을 넘는 금액은 배당(의제배당)으로 보고 양도소득에서 제외합니다(증권시장 취득 등 예외). 법인이 2027년 이후 자기주식등을 처분해 생긴 처분이익은 익금불산입, 처분손실은 손금불산입(자본거래). 2026년 이전 취득·처분분은 종전 규정(소득세법 부칙 제4조, 법인세법 부칙 제2조·제3조). 2026-12-25 공포 법령 기준.'
OGDESC = '소득세법 제17조②1호의2·제94조①3호, 법인세법 제16조①1호의2·제17조①7호·제20조3호(2027.1.1. 시행)'
TAGS = ['자기주식', '의제배당', '비상장주식', '법인세', '2027세법개정', '부산세무사']
ALTS = ['자기주식 2027 (표지)', '자기주식 2027 (상담 질문)', '자기주식 2027 (바뀌는 것)', '자기주식 2027 (O·X 퀴즈)', '자기주식 2027 (계산 예시)', '자기주식 2027 (챙길 것)', '자기주식 2027 (상담 안내)']

BODY = """<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
비상장 중소기업에서 <b>회사가 주주(대표님·가족)의 주식을 사들이는 것</b>, 즉 <b>자기주식 취득</b>은 가업승계나 지분 정리 때 자주 쓰이는 방법입니다. 지금까지는 주주가 회사에 주식을 넘기면 대부분 <b>주식 양도</b>로 보아 양도소득세를 냈습니다. 그런데 <b>2026년 12월 22일 공포된 개정 소득세법·법인세법</b>으로 <b>2027년 1월 1일 이후 회사가 자기주식을 취득하는 경우</b>부터는, 주주가 받는 대가 중 취득가액을 넘는 부분을 <b>배당(의제배당)</b>으로 봅니다. 회사 쪽에서도 자기주식을 다시 팔 때 생기는 이익·손실을 <b>세금 계산에서 빼는 자본거래</b>로 바꿨습니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li><b>주주(개인·법인)</b>: 2027년 이후 회사가 자기주식을 취득하면, 받는 대가 − 주식 취득에 쓴 금액 = <b>의제배당</b>(배당소득). 그만큼은 <b>양도소득에서 빠집니다</b>.</li><li><b>예외</b>: 증권시장(또는 다자간매매체결회사)을 통해 회사가 취득하는 경우(불특정 다수 간 거래로 볼 수 없는 거래는 제외) 등은 종전처럼 배당으로 보지 않습니다.</li><li><b>회사(법인)</b>: 2027년 이후 자기주식을 처분해 생긴 <b>처분이익은 익금불산입, 처분손실은 손금불산입</b> — 법인세에 영향을 주지 않습니다.</li></ol>
<div class="small" style="margin-top:8px">(소득세법 제17조②1호의2·제94조①3호, 법률 제22151호 부칙 제4조 / 법인세법 제16조①1호의2·제17조①7호·제20조3호, 법률 제22148호 부칙 제2조·제3조 — 모두 2026. 12. 22. 공포, 2027. 1. 1. 시행 / 2026-12-25 공포 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"내년에 회사가 제 지분 일부를 사 주기로 했는데, 양도세 내면 되는 거 아닌가요?"</div>

<h2>1. 주주 쪽 — 이렇게 바뀝니다</h2>
<div class="tbl"><table>
<tr><th>구분</th><th>2026년 12월 31일까지 회사가 취득</th><th>2027년 1월 1일 이후 회사가 취득</th></tr>
<tr><td>개인 주주가 받은 차익</td><td>대부분 주식 양도소득(양도소득세)</td><td><b>배당소득(의제배당)</b> — 받는 대가 중 주식 취득에 쓴 금액을 넘는 부분</td></tr>
<tr><td>양도소득 범위</td><td>—</td><td>자기주식 취득으로 인한 양도는 <b>의제배당으로 보지 않는 경우(증권시장 취득 등)만</b> 양도소득</td></tr>
<tr><td>법인 주주</td><td>—</td><td>같은 방식으로 의제배당(법인세법 제16조①1호의2)</td></tr>
</table></div>
<p class="small">※ 배당으로 보지 않는 예외: ① 증권시장 또는 다자간매매체결회사를 통해 자기주식을 취득하는 경우(다만 불특정 다수인 간 거래로 볼 수 없는 거래로서 시행령으로 정하는 거래는 제외), ② (개인 주주) 소득세법 제94조①3호가목2)의 주식으로서 주식의 포괄적 교환·이전에 대한 주식매수청구권 행사로 회사가 취득하는 경우. 자기주식 <b>소각</b>으로 주주가 받는 금액은 따로 규정(제17조②1호 단서)이 있으니, 소각 일정이 있으면 상담 때 함께 보셔야 합니다.</p>

<h2>2. 회사 쪽 — 자기주식 처분손익</h2>
<div class="tbl"><table>
<tr><th>구분</th><th>2026년 처분분까지</th><th>2027년 처분분부터</th></tr>
<tr><td>처분이익(처분가 &gt; 취득가)</td><td>익금(법인세 과세)</td><td><b>익금불산입</b></td></tr>
<tr><td>처분손실(처분가 &lt; 취득가)</td><td>손금</td><td><b>손금불산입</b></td></tr>
</table></div>
<p class="small">※ 2026년 12월 31일까지 처분한 자기주식이라도, 2027년 이후 처음 하는 신고에서 개정 「상법」 제342조에 따라 시가로 처분한 경우(주식매수선택권 행사 등 시행령으로 정하는 경우는 시가 처분으로 봄)에는 그 사업연도의 해당 자기주식 <b>전부</b>에 새 규정을 선택해 적용할 수 있습니다(법인세법 부칙 제3조②③).</p>

<h2>3. 계산 예시 (가상 사례)</h2>
<p>대표 김○○ 님(가칭)이 설립 때 1억 원을 내고 받은 비상장 회사 주식을, 회사가 자기주식으로 <b>5억 원</b>에 사들인다고 가정하겠습니다.</p>
<div class="tbl"><table>
<tr><th>구분</th><th>2026년에 회사가 취득</th><th>2027년에 회사가 취득</th></tr>
<tr><td>받는 대가</td><td>5억 원</td><td>5억 원</td></tr>
<tr><td>주식 취득에 쓴 금액</td><td>1억 원</td><td>1억 원</td></tr>
<tr><td>차익 4억 원의 성격</td><td>원칙적으로 주식 양도차익(양도소득세) — 소각 목적 취득 등은 거래 실질에 따라 달리 볼 수 있음</td><td><b>배당소득 4억 원</b>(의제배당)</td></tr>
<tr><td>세금 계산</td><td>양도소득세 신고</td><td>이자·배당소득 합계가 연 2천만 원을 넘으므로 <b>다른 종합소득과 합산해 종합과세</b></td></tr>
</table></div>
<p class="small">※ python으로 계산·검산한 가상 사례입니다(5억 − 1억 = 4억). 실제 세액은 다른 소득, 배당가산(Gross-up)·배당세액공제 적용 여부, 주식 평가액 등에 따라 크게 달라지므로 거래 전에 반드시 두 방식을 비교 계산해 보셔야 합니다. 회사가 주식을 시가보다 높거나 낮게 사들이면 증여세·부당행위계산 문제도 함께 생길 수 있습니다.</p>

<h2>4. 챙겨 두실 것</h2>
<ul class="check">
<li>☐ 회사의 자기주식 취득을 <b>계획 중</b>이라면, 취득일이 2026년인지 2027년인지에 따라 세목이 달라집니다(개인 주주: 2027년 이후 취득분부터 적용).</li>
<li>☐ 2027년 이후에는 배당소득이 되므로 <b>금융소득 종합과세</b>(연 2천만 원 초과)와 건강보험료 영향까지 함께 보셔야 합니다.</li>
<li>☐ 회사가 갖고 있는 자기주식을 직원·제3자에게 다시 팔 계획이라면, 2027년부터 처분손익이 법인세에 반영되지 않습니다.</li>
<li>☐ 자기주식을 특정 주주에게만 시가와 다른 값에 팔거나 사들이면 <b>증여세</b> 문제도 생깁니다(<a href="/column/347-treasury-stock-uneven-gift-tax-2027.html">칼럼 347</a>).</li>
<li>☐ 자기주식 취득·처분은 <b>상법 절차</b>(배당가능이익 한도, 주주총회 결의 등)를 지켜야 세법상으로도 인정받기 쉽습니다. 법무 검토를 함께 받으세요.</li>
</ul>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>주주명부·주식 취득 내역</td><td>주식 취득에 쓴 금액</td></tr>
<tr><td>최근 3년 재무제표</td><td>배당가능이익·주식 평가</td></tr>
<tr><td>자기주식 취득·처분 계획(일정·가격)</td><td>적용 시기·세목 비교</td></tr>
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
<img class="ch" src="ch/wow-magnify.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">회사가 내 주식을 사면</div><div class="t">2027년부터<br>양도세 → 배당소득</div><div class="series">세법 개정 series 18편</div></div>
{FT(1, False)}</div>""",
f"""<div class="c dk bg-cream">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#a0522d">대표님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:840px"><div class="who">김○○ 대표님</div><div class="say">회사가 제 지분을<br>사 주면<br><span class="mk">양도세 맞죠?</span></div></div>
<div class="bub r" style="right:60px;top:690px;width:680px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">2027년 취득분부터는<br><span class="hl">배당소득</span>이에요</div></div>
<img class="ch" src="ch/smile-doc.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#a0522d">바뀌는 것 →</div>
{FT(2, False)}</div>""",
f"""<div class="c bg-forest">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">2027.1.1. 이후</div><div class="h1" style="margin-top:8px">바뀌는 3가지</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#e0463c">①</div><div class="tx">주주가 받은 차익<br><span style="color:#c0392b">의제배당</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">회사 처분이익<br><span style="color:#1b5fa8">익금불산입</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">③</div><div class="tx">회사 처분손실<br><span style="color:#1f8a57">손금불산입</span></div></div>
</div>
{FT(3, True, '소득세법 제17조②, 법인세법 제17조·제20조')}</div>""",
f"""<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:60px;font-weight:900;line-height:1.3;letter-spacing:-2px">증권시장에서<br>회사가 사들여도<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">배당이 된다?</span></div>
<div class="ox x" style="left:60px;top:640px"></div>
<img class="ch" src="ch/wow-none.svg" style="left:470px;top:620px;width:460px">
<div class="note" style="top:1020px">정답은 <b class="hl" style="font-weight:900">X</b>! 증권시장 취득은<br><b style="font-weight:900">배당으로 안 봐요</b>(일부 거래 제외).</div>
{FT(4, True, '소득세법 제17조②1호의2가목')}</div>""",
f"""<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">1억 원 주식, 회사가 5억에 매입 (가상)</div><div class="h1" style="font-size:62px;margin-top:6px">차익 4억 원은?</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>2026년 취득</small><b style="color:#2fa36b;font-size:52px">양도소득</b></div><div class="op">→</div><div class="bx"><small>2027년 취득</small><b style="color:#ff5c8a;font-size:52px">배당소득</b></div></div>
<div class="total" style="top:610px"><small>의제배당</small><b>4억 원</b><span>5억 − 1억 · 종합과세 대상</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e">거래 전에<br><b style="color:#e0463c">두 방식 비교 계산</b></div>
{FT(5, True, '소득세법 제17조②1호의2')}</div>""",
f"""<div class="c bg-night">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:34px">계획 중이시라면</div><div class="h1" style="margin-top:8px">대표님 체크</div></div>
<div class="rows" style="top:390px">
 <div class="row"><div class="ic" style="background:#2fa36b">①</div><div class="tx">취득 시점<br><span style="color:#1f8a57">2026년? 2027년?</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">금융소득<br><span style="color:#1b5fa8">2천만 원 초과 여부</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">상법 절차<br><span style="color:#c0392b">배당가능이익 한도</span></div></div>
</div>
{FT(6, True, '소득세법 부칙 제4조, 법인세법 부칙 제3조')}</div>""",
CTA('자기주식 거래,', '<span class="hl">시점</span>부터 확인하세요!', '2026.12.25'),
]
