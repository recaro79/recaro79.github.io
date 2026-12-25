import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]
CTA = runpy.run_path(os.path.join(_D, 'cta.py'))['CTA']

NUM = 393
SLUG = 'missing-person-declaration-inheritance-date'
CAT = '상속세'
DATE = '2026-12-25'
TITLE = '가족이 실종되어 법원에서 실종선고를 받으셨다면 — 상속세는 "실종선고일"을 상속개시일로 봅니다(민법상 사망 간주일과 다름), 신고기한·재산 평가·사전증여 합산이 모두 이 날 기준'
DESC = '민법 제27조·제28조에 따라 실종선고를 받은 사람은 실종기간(보통 5년, 선박 침몰·항공기 추락 등 위난은 1년)이 끝난 때 사망한 것으로 보지만, 상속세 및 증여세법 제2조제2호는 실종선고로 상속이 개시되는 경우 실종선고일을 상속개시일로 봅니다. 그래서 상속세 신고기한(상속개시일이 속하는 달의 말일부터 6개월, 제67조), 상속재산 평가기준일(제60조), 사전증여재산 합산 기간 등을 모두 실종선고일 기준으로 계산합니다. 2026-12-25 현행 법령 기준.'
OGDESC = '상속세 및 증여세법 제2조제2호·제13조·제60조·제67조, 민법 제27조·제28조'
TAGS = ['실종선고', '상속개시일', '상속세신고', '상속세', '부재자', '부산세무사']
ALTS = ['실종선고와 상속세 (표지)', '실종선고와 상속세 (상담 질문)', '실종선고와 상속세 (날짜 비교)', '실종선고와 상속세 (O·X 퀴즈)', '실종선고와 상속세 (기한 계산)', '실종선고와 상속세 (기준이 되는 것)', '실종선고와 상속세 (상담 안내)']

BODY = """<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
바다에 나가신 가족이 돌아오지 않거나 오랫동안 연락이 끊기면, 남은 가족은 법원에 <b>실종선고</b>를 청구해 재산 정리를 하게 됩니다. 이때 많이 헷갈리시는 것이 "언제 돌아가신 것으로 보느냐"입니다. 민법은 <b>실종기간이 끝난 날</b>에 사망한 것으로 보지만, 상속세는 <b>법원이 실종선고를 한 날</b>을 상속개시일로 봅니다. 날짜가 다르면 신고기한과 재산 평가가 모두 달라집니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li>민법: 생사 불명 <b>5년</b>(전쟁·선박 침몰·항공기 추락 등 위난은 위난 종료 후 <b>1년</b>)이 지나면 실종선고를 청구할 수 있고, 선고를 받으면 <b>그 기간이 끝난 때</b> 사망한 것으로 봅니다.</li><li>상속세: 실종선고로 상속이 개시되면 <b>실종선고일</b>이 상속개시일입니다.</li><li>그래서 <b>신고기한(선고일이 속하는 달 말일부터 6개월)</b>, <b>재산 평가(선고일 현재 시가)</b>, <b>사전증여 합산(선고일 전 10년·5년)</b>을 모두 실종선고일 기준으로 봅니다.</li></ol>
<div class="small" style="margin-top:8px">(상속세 및 증여세법 제2조제2호·제13조·제60조·제67조, 민법 제27조·제28조 / 2026-12-25 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"아버지께서 2019년 3월 조업 중 배가 침몰해 실종되셨고, 올해 11월에야 법원에서 실종선고를 받았습니다. 상속세 신고는 언제까지 해야 하나요? 벌써 기한이 지난 건 아닌지 걱정입니다."</div>

<h2>1. 두 날짜, 이렇게 다릅니다</h2>
<div class="tbl"><table>
<tr><th>구분</th><th>기준 날짜</th><th>근거</th></tr>
<tr><td>실종선고 청구</td><td>생사 불명 <b>5년</b>, 위난(전쟁·선박 침몰·항공기 추락 등)은 위난 종료 후 <b>1년</b></td><td>민법 제27조</td></tr>
<tr><td>민법상 사망으로 보는 때</td><td>위 <b>실종기간이 만료한 때</b></td><td>민법 제28조</td></tr>
<tr><td><b>상속세 상속개시일</b></td><td><b>실종선고일</b></td><td>상증법 제2조2호 단서</td></tr>
</table></div>

<h2>2. 사례로 날짜 계산하기 (가상 사례)</h2>
<div class="tbl"><table>
<tr><th>항목</th><th>날짜</th></tr>
<tr><td>선박 침몰(위난 종료)</td><td>2019.3.10.</td></tr>
<tr><td>민법상 사망 간주(위난 종료 후 1년 만료)</td><td>2020.3.10.</td></tr>
<tr><td>법원 실종선고일 = <b>상속세 상속개시일</b></td><td><b>2026.11.20.</b></td></tr>
<tr><td>상속세 신고기한(11월 말일부터 6개월)</td><td><b>2027.5.31.(월)</b></td></tr>
<tr><td>사전증여 합산 기간(상속인)</td><td>2016.11.20. ~ 2026.11.20.(10년)</td></tr>
</table></div>
<p class="small">※ python으로 요일을 확인한 가상 사례입니다. 피상속인이나 상속인이 외국에 주소를 둔 경우 신고기한은 9개월입니다(상증법 제67조④). 실제 기한은 판결 확정 내용과 사실관계로 다시 확인하셔야 합니다.</p>

<h2>3. 실종선고일 기준으로 보는 것들</h2>
<ul>
<li><b>신고기한</b>: 상속개시일이 속하는 달의 말일부터 6개월 안에 신고합니다(상증법 제67조①). 실종 시점이 오래전이어도 <b>선고일부터</b> 기한을 셉니다.</li>
<li><b>재산 평가</b>: 상속재산은 상속개시일 현재 <b>시가</b>로 평가합니다(상증법 제60조①). 실종 당시가 아니라 <b>선고일 현재</b> 부동산·예금 가액이 기준입니다.</li>
<li><b>사전증여 합산</b>: 상속개시일 전 <b>10년</b>(상속인) · <b>5년</b>(상속인 아닌 사람) 이내 증여재산을 더합니다(상증법 제13조①, <a href="/column/15-prior-gift-inheritance-addition.html">칼럼 15</a>).</li>
<li>실종기간 동안 가족이 부재자 재산을 관리하며 쓴 돈·이자 등은 상속재산에 영향을 줄 수 있으니 <b>관리 내역</b>을 정리해 두세요.</li>
</ul>

<h2>4. 챙겨 두실 것</h2>
<ul class="check">
<li>☐ 법원 <b>실종선고 심판문·확정증명원</b>을 받아 두세요.</li>
<li>☐ 실종선고일 기준 <b>재산 목록</b>(부동산·예금·보험·차량)을 정리하세요.</li>
<li>☐ 실종 기간 중 <b>부재자 재산관리 내역</b>(관리인 선임·처분 허가 등)을 모아 두세요.</li>
<li>☐ 선고일 전 10년 안에 가족에게 <b>증여한 재산</b>이 있는지 확인하세요.</li>
<li>☐ 상속세 계산 전체 흐름은 <a href="/column/280-inheritance-tax-calculation-7-steps.html">칼럼 280</a>, 신고 기한 달력은 <a href="/column/151-inheritance-tax-deadlines-timeline.html">칼럼 151</a>을 보세요.</li>
</ul>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>실종선고 심판문·확정증명원</td><td>실종선고일(상속개시일)</td></tr>
<tr><td>가족관계증명서·제적등본</td><td>상속인 확인</td></tr>
<tr><td>재산 목록·부재자 재산관리 자료</td><td>상속재산·평가</td></tr>
<tr><td>최근 10년 증여 내역</td><td>사전증여 합산</td></tr>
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
<img class="ch" src="ch/smile-doc.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">가족이 실종선고를 받았다면</div><div class="t">상속개시일은<br>실종선고일</div><div class="series">상속세 절세 series 19편</div></div>
{FT(1, False)}</div>""",
f"""<div class="c dk bg-cream">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#a0522d">고객님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:840px"><div class="who">홍○○ 고객님</div><div class="say">2019년 실종된 아버지,<br>올해 실종선고 받았어요.<br><span class="mk">신고기한 지났나요?</span></div></div>
<div class="bub r" style="right:60px;top:690px;width:680px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px"><span class="hl">선고일</span>부터<br>기한을 셉니다</div></div>
<img class="ch" src="ch/smile-thumb.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#a0522d">날짜 비교 →</div>
{FT(2, False)}</div>""",
f"""<div class="c bg-navy">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">민법과 세법이 달라요</div><div class="h1" style="margin-top:8px">두 날짜</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#3d8bff">①</div><div class="tx">생사 불명 5년<br><span style="color:#1b5fa8">위난은 1년</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">②</div><div class="tx">민법: 기간 만료 때<br><span style="color:#1f8a57">사망 간주</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">상속세: <span style="color:#c0392b">실종선고일</span><br>= 상속개시일</div></div>
</div>
{FT(3, True, '민법 제27조·제28조, 상증법 제2조2호')}</div>""",
f"""<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:60px;font-weight:900;line-height:1.3;letter-spacing:-2px">상속재산은<br>실종된 날 가격으로<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">평가한다?</span></div>
<div class="ox x" style="left:60px;top:640px"></div>
<img class="ch" src="ch/wow-none.svg" style="left:470px;top:620px;width:460px">
<div class="note" style="top:1020px">정답은 <b class="hl" style="font-weight:900">X</b>! 상속개시일인<br><b style="font-weight:900">실종선고일 현재 시가</b>로 평가해요.</div>
{FT(4, True, '상증법 제60조①')}</div>""",
f"""<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">실종선고 2026.11.20. (가상)</div><div class="h1" style="font-size:62px;margin-top:6px">신고기한</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>선고일</small><b style="font-size:48px">2026.11.20</b></div><div class="op">→</div><div class="bx"><small>11월 말일 + 6개월</small><b style="color:#e0463c;font-size:48px">2027.5.31</b></div></div>
<div class="total" style="top:610px"><small>사전증여 합산(상속인)</small><b>2016.11.20.~</b><span>선고일 전 10년</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e">해외 거주면<br><b style="color:#e0463c">9개월</b></div>
{FT(5, True, '상증법 제67조①④, 제13조①')}</div>""",
f"""<div class="c bg-sunset">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:34px">실종선고일 기준으로</div><div class="h1" style="margin-top:8px">보는 것들</div></div>
<div class="rows" style="top:390px">
 <div class="row"><div class="ic" style="background:#3d8bff">①</div><div class="tx">상속세<br><span style="color:#1b5fa8">신고기한</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">②</div><div class="tx">상속재산<br><span style="color:#1f8a57">평가(시가)</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">사전증여<br><span style="color:#c0392b">합산 기간</span></div></div>
</div>
<div class="abs" style="left:60px;right:60px;top:1060px;font-size:34px;font-weight:800;color:#fff">심판문·확정증명원 꼭 챙기세요!</div>
{FT(6, True, '상증법 제2조2호·제13조·제60조·제67조')}</div>""",
CTA('실종선고를 받으셨다면,', '<span class="hl">선고일</span>부터 계산!', '2026.12.25'),
]
