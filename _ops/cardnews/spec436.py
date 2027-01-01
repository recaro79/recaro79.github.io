import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]
CTA = runpy.run_path(os.path.join(_D, 'cta.py'))['CTA']

NUM = 436
SLUG = 'inheritance-division-cash-compensation-own-funds-capital-gains'
CAT = '양도소득세'
DATE = '2027-01-01'
TITLE = '상속받은 집은 형이 갖고 동생에게 "형 돈"으로 대가를 주신다면 — 동생이 자기 상속지분을 판 것으로 보아 양도소득세 대상입니다(증여세 아님)'
DESC = '공동상속인 중 한 사람이 상속 부동산을 단독으로 상속받고 그 대가로 자기 소유 현금(고유재산)을 다른 상속인에게 지급하면, 다른 상속인의 지분이 유상으로 이전된 것으로 보아 양도소득세 과세대상입니다(국세청 법규재산2012-237, 재산세과-37, 재산세과-236). 양도시기는 포기한 상속지분에 대한 대금을 청산한 날이며, 대금 청산 전에 등기하면 등기접수일입니다(서면-2017-부동산-0582). 상속재산 안에서 나누는 협의분할은 양도·증여가 아닙니다. 2027-01-01 현행 법령 기준.'
OGDESC = '소득세법 제88조①·제98조·제105조, 시행령 제162조, 국세청 법규재산2012-237·재산세과-37·서면-2017-부동산-0582'
TAGS = ['양도소득세', '상속재산분할', '협의분할', '대상분할', '상속지분', '부산세무사']
ALTS = ['상속 지분 대가 지급 양도세 (표지)', '상속 지분 대가 지급 양도세 (상담 질문)', '나누는 방법별 세금 (목록)', '상속 지분 대가 O·X 퀴즈', '동생 양도세 계산 예시', '신고 일정 (숫자 타일)', '상속 지분 대가 지급 양도세 (상담 안내)']

BODY = """<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
부모님이 남기신 집이 한 채뿐일 때 "집은 형이 갖고, 형이 동생에게 돈으로 정산해 주자"고 정하시는 경우가 많습니다. 이때 형이 <b>상속재산이 아닌 자기 돈</b>으로 동생에게 대가를 주면, 세법은 <b>동생이 자기 몫(상속지분)을 형에게 판 것</b>으로 봅니다. 증여세가 아니라 <b>양도소득세</b> 문제입니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li>상속 부동산을 한 사람이 단독으로 받고, 그 대가로 <b>자기 고유재산(현금 등)</b>을 다른 상속인에게 주면 다른 상속인의 지분이 <b>유상으로 이전</b>된 것입니다(법규재산2012-237, 재산세과-37).</li><li>그래서 돈을 받은 상속인에게 <b>양도소득세</b>가 과세되고, 양도시기는 <b>대금을 다 받은 날</b>(그 전에 등기하면 <b>등기접수일</b>)입니다(서면-2017-부동산-0582).</li><li>반대로 <b>상속재산 안에서</b> 나누는 것(형은 집, 동생은 상속 예금)은 협의분할로서 양도도 증여도 아닙니다.</li></ol>
<div class="small" style="margin-top:8px">(소득세법 제88조①·제98조·제105조, 시행령 제162조①, 상속세 및 증여세법 제4조③ / 2027-01-01 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"아버지가 남기신 아파트를 형이 단독으로 상속받고, 형이 자기 돈 3억 5천만 원을 제게 주기로 했습니다. 이 돈은 증여인가요? 세금은 누가 내나요?"</div>

<h2>1. 국세청은 이렇게 봅니다</h2>
<div class="tbl"><table>
<tr><th>해석</th><th>내용</th></tr>
<tr><td>법규재산2012-237<br>(2012.7.28.)</td><td>공동상속인 중 한 사람이 상속지분을 포기하는 대가로 다른 상속인에게서 현금을 받으면, 포기한 상속지분 상당의 부동산은 유상으로 사실상 이전된 것으로 <b>양도소득세 과세대상</b>. 양도시기는 그 대금을 청산한 날, 대금 청산 전에 등기하면 등기접수일</td></tr>
<tr><td>재산세과-37<br>(2010.1.20.)</td><td>최초 협의분할로 특정 상속인이 법정상속분을 넘게 받아도 증여세는 없지만, 상속부동산을 한 명만 상속받는 <b>대가로 나머지 상속인에게 현금을 지급</b>하기로 하면 나머지 상속인 지분이 <b>유상 이전</b>된 것</td></tr>
<tr><td>서면-2017-부동산-0582<br>(2017.8.30.)</td><td>위와 같은 지분 포기 대가는 양도소득세 과세대상이며, 양도시기는 대금 청산일(등기 먼저면 등기접수일)</td></tr>
<tr><td>사전-2019-법령해석재산-0641<br>(2020.2.4.)</td><td>법원의 조정을 갈음하는 결정으로 한 상속인이 부동산을 단독 소유하고 나머지 상속인에게 현금을 지급하는 경우에도 지분 포기 대가는 양도소득세 과세대상</td></tr>
</table></div>

<h2>2. 나누는 방법에 따라 세금이 다릅니다</h2>
<div class="tbl"><table>
<tr><th>나누는 방법</th><th>세금</th></tr>
<tr><td>형은 아파트, 동생은 <b>상속받은 예금·다른 상속재산</b></td><td>협의분할 — <b>양도·증여 없음</b>(신고기한 안 최초 분할 기준, <a href="/column/28-inheritance-division-gift-tax.html">칼럼 28</a>)</td></tr>
<tr><td>형이 아파트를 갖고 <b>형 자기 돈</b>으로 동생에게 지급</td><td>동생 지분 <b>양도</b> — 동생에게 <b>양도소득세</b>, 형은 그 지분을 유상 취득</td></tr>
<tr><td>형제가 공동 상속 후 아파트를 팔아 나눔</td><td>각자 지분만큼 <b>각자 양도소득세</b></td></tr>
</table></div>

<h2>3. 동생의 양도소득세 (가상 사례)</h2>
<div class="tbl"><table>
<tr><th>구분</th><th>금액</th></tr>
<tr><td>상속 당시 아파트 평가액(상속세 신고가액)</td><td>6억 원</td></tr>
<tr><td>동생 지분(1/2)의 취득가액</td><td>3억 원</td></tr>
<tr><td>형에게 받은 대가(양도가액)</td><td>3억 5,000만 원</td></tr>
<tr><td>양도차익</td><td><b>5,000만 원</b></td></tr>
</table></div>
<p>상속받은 재산의 취득가액은 <b>상속 당시 평가액</b>입니다. 그래서 대가를 상속세 평가액에 맞춰 정하면 양도차익이 거의 생기지 않습니다. 반대로 시세가 오른 뒤 정산하면 오른 만큼 양도차익이 생깁니다. 이때 세율을 정하는 보유기간은 <b>피상속인이 취득한 날부터</b> 셉니다(소득세법 제104조②1호). <b>양도차익이 없어도</b> 양도일이 속하는 달의 말일부터 2개월 안에 예정신고를 해야 합니다(소득세법 제105조③).</p>
<p class="small">※ python으로 계산한 가상 사례입니다. 동생이 1세대1주택 비과세 요건을 갖추면 비과세될 수 있으므로 세대 주택 현황을 함께 확인하세요(상속개시 당시 피상속인과 동일세대였다면 보유기간 통산, 서면-2017-부동산-0582). 형은 동생 지분을 산 것이므로 그 부분 취득세(유상 취득)와, 나중에 팔 때 지분별 취득시기가 달라지는 점을 확인해야 합니다.</p>

<h2>4. 이런 점을 꼭 확인하세요</h2>
<ul>
<li>형이 주는 돈이 <b>상속재산(피상속인 예금 등)</b>인지 <b>형 자기 돈</b>인지가 결론을 가릅니다. 자금 출처를 분명히 남기세요.</li>
<li>대가 없이 지분을 넘기거나 시세보다 턱없이 적게 받으면 증여·부당행위 문제가 생길 수 있습니다.</li>
<li>상속세 신고기한이 지난 뒤 다시 나누면(재분할) 증여세가 나올 수 있습니다(상증법 제4조③).</li>
<li>상속세는 분할 방법과 관계없이 상속재산 전체로 계산되고, 각자 받은 비율로 나눠 냅니다.</li>
</ul>

<h2>5. 챙겨 두실 것</h2>
<ul class="check">
<li>☐ <b>상속재산 분할협의서</b>(대가 지급 문구·금액·지급일)</li>
<li>☐ 대가 <b>이체 내역</b>(형 본인 계좌에서 지급)</li>
<li>☐ <b>상속세 신고서</b>의 부동산 평가액(동생 취득가액)</li>
<li>☐ 동생 세대의 주택 보유 현황(비과세 판단)</li>
</ul>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>분할협의서·이체 내역</td><td>양도 해당 여부, 양도시기</td></tr>
<tr><td>상속세 신고서</td><td>취득가액</td></tr>
<tr><td>등기부등본</td><td>등기접수일, 지분</td></tr>
</table></div>
""" + _CTA

BASIS = '2027.01.01 현행 법령 기준'
def HD(): return '<div class="ver">2027 Ver.</div><div class="brand"><img src="mark.png">세무법인 인성</div>'
def FT(n, basis=True, law=''): return (f'<div class="basis">{law + " · " if law else ""}{BASIS}</div>' if basis else '') + f'<div class="pg">{n} / 7</div>'

CARDS = [
f"""<div class="c bg-forest">{HD()}
<div class="bokeh" style="left:90px;top:220px;width:120px;height:120px;background:#ffe3b0;opacity:.25"></div>
<div class="bokeh" style="left:860px;top:260px;width:90px;height:90px;background:#d9f2c4;opacity:.3"></div>
<div class="cv-glow"></div>
<img class="ch" src="ch/wow-magnify.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">상속 집은 형이, 동생은 형 돈으로</div><div class="t">동생은 지분을<br>판 것입니다</div><div class="series">양도세 절세 series 58편</div></div>
{FT(1, False)}</div>""",
f"""<div class="c dk bg-cream">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#a0522d">고객님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:840px"><div class="who">정○○ 고객님</div><div class="say">형이 아파트를 갖고<br>자기 돈 3.5억을 제게 줘요.<br><span class="mk">이건 증여인가요?</span></div></div>
<div class="bub r" style="right:60px;top:690px;width:680px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">내 지분을 판 것이라<br><span class="hl">양도소득세</span>예요</div></div>
<img class="ch" src="ch/smile-thumb.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#a0522d">나누는 방법 →</div>
{FT(2, False)}</div>""",
f"""<div class="c bg-navy">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">나누는 방법에 따라</div><div class="h1" style="margin-top:8px">세금이 달라요</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#2fa36b">①</div><div class="tx">집은 형, 예금은 동생<br><span style="color:#1f8a57">세금 없음(협의분할)</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">②</div><div class="tx">형 자기 돈으로 정산<br><span style="color:#c0392b">동생 양도소득세</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">③</div><div class="tx">함께 팔아서 나눔<br><span style="color:#1b5fa8">각자 양도소득세</span></div></div>
</div>
{FT(3, True, '국세청 재산세과-37, 법규재산2012-237')}</div>""",
f"""<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:60px;font-weight:900;line-height:1.3;letter-spacing:-2px">형이 준 정산금은<br>가족끼리 준 돈이니<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">증여세 대상?</span></div>
<div class="ox x" style="left:60px;top:640px"></div>
<img class="ch" src="ch/wow-none.svg" style="left:470px;top:620px;width:460px">
<div class="note" style="top:1020px">정답은 <b class="hl" style="font-weight:900">X</b>! 지분을 넘긴 대가라<br><b style="font-weight:900">양도소득세 대상이에요</b></div>
{FT(4, True, '국세청 서면-2017-부동산-0582')}</div>""",
f"""<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">상속 평가 6억 아파트, 동생 지분 1/2 (가상)</div><div class="h1" style="font-size:62px;margin-top:6px">양도차익은?</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>받은 대가</small><b style="font-size:54px">3.5억</b></div><div class="op">−</div><div class="bx"><small>상속 평가액 1/2</small><b style="font-size:54px">3억</b></div></div>
<div class="total" style="top:610px"><small>동생의 양도차익</small><b>5,000만 원</b><span>상속 평가액에 맞추면 차익이 줄어요</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e">차익이 없어도<br><b style="color:#e0463c">예정신고는 필수</b></div>
{FT(5, True, '소득세법 제97조·제105조③')}</div>""",
f"""<div class="c bg-sunset">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:34px">동생이 챙길</div><div class="h1" style="margin-top:8px">날짜와 숫자</div></div>
<div class="tiles" style="top:390px">
 <div class="tile t-blue"><div class="who">양도시기</div><div class="amt" style="font-size:50px">대금 받은 날</div></div>
 <div class="tile t-green"><div class="who">등기가 먼저면</div><div class="amt" style="font-size:50px">등기접수일</div></div>
 <div class="tile t-red"><div class="who">예정신고</div><div class="amt" style="font-size:50px">말일+2개월</div></div>
 <div class="tile t-green"><div class="who">취득가액</div><div class="amt" style="font-size:50px">상속 평가액</div></div>
</div>
<div class="abs" style="left:60px;right:60px;top:1060px;font-size:32px;font-weight:800;color:#fff">누구 돈으로 주는지 꼭 남기세요</div>
{FT(6, True, '소득세법 제98조, 시행령 제162조①')}</div>""",
CTA('상속 집을 돈으로 정산하신다면,', '<span class="hl">양도세</span>부터 확인!', '2027.01.01').replace('2026 Ver.', '2027 Ver.'),
]
