import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]
CTA = runpy.run_path(os.path.join(_D, 'cta.py'))['CTA']

NUM = 484
SERIES = '72'
SLUG = 'farm-stay-minbak-one-of-two-buildings-one-house-exemption'
CAT = '양도세'
DATE = '2027-01-01'
TITLE = '한 울타리 안 두 동 중 한 동을 민박으로 썼다면, 1세대1주택 비과세는 어떻게 될까요? — 주택으로 쓴 기간만 따지고, 2년을 못 채운 동은 과세됩니다'
DESC = '한 울타리 안의 2동을 1세대가 하나의 주거공간으로 쓰면 1주택으로 봅니다. 다만 그중 1동을 농어촌민박으로 쓰다가 다시 주택으로 쓴 경우 그 동의 보유·거주기간은 주택으로 사용한 기간만 통산하며, 그 동이 소득세법 시행령 제154조제1항 요건(보유 2년 등)을 채우지 못하면 그 부분은 과세됩니다. 일괄 양도 시 주택 1동의 가액은 양도 당시 개별주택가격으로 안분합니다(국세청 서면-2026-부동산-1400, 2026.12.18.). 2027-01-01 현행 법령 기준.'
OGDESC = '소득세법 제88조·제89조, 시행령 제154조, 국세청 서면-2026-부동산-1400, 재산세과-2794, 부동산거래관리과-0658'
TAGS = ['양도소득세', '1세대1주택', '비과세', '농어촌민박', '한울타리', '부산세무사']
ALTS = ['민박 쓴 동의 비과세 (표지)', '시골집 민박 문의 (상담 질문)', '민박 기간도 보유기간 O·X 퀴즈', '판단 순서 (목록)', '핵심 기준 (숫자 타일)', '가액 안분 예시 (계산 예시)', '양도세 상담 (상담 안내)']

BODY = """<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
시골집이나 전원주택을 고치면서 한 울타리 안에 건물을 두 동 짓고, <b>한 동은 농어촌민박</b>으로 운영하고 다른 동에서는 가족이 사는 경우가 있습니다. 나중에 민박을 접고 두 동을 한꺼번에 팔 때 <b>1세대1주택 비과세</b>가 전부 되는지 묻는 분이 많습니다. 2026년 12월 국세청 회신을 바탕으로 정리해 드립니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li>한 울타리 안의 2동을 1세대가 <b>하나의 주거공간</b>으로 쓰면 <b>1주택</b>으로 봅니다.</li><li>민박으로 쓰다 다시 주택으로 쓴 동은 <b>주택으로 사용한 기간만 통산</b>해 보유·거주기간을 따집니다. 사업용 숙박을 제공하는 건물은 주택이 아닐 수 있습니다.</li><li>그 동이 보유 2년 등 요건을 못 채우면 <b>그 동 부분만 과세</b>됩니다. 가액은 양도 당시 <b>개별주택가격</b>으로 나눕니다.</li></ol>
<div class="small" style="margin-top:8px">(소득세법 제88조·제89조, 시행령 제154조, 국세청 서면-2026-부동산-1400 / 2027-01-01 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"시골집을 두 동으로 고쳐서 한 동은 1년 정도 민박을 하다 접었습니다. 이제 두 동을 같이 팔려는데, 집이 이것 하나뿐이니 전부 비과세되겠죠?"</div>

<h2>1. 법은 이렇게 정하고 있습니다</h2>
<div class="tbl"><table>
<tr><th>조문</th><th>내용</th></tr>
<tr><td>소득세법 제88조 7호</td><td>"주택"은 공부상 용도와 관계없이 독립된 주거생활을 할 수 있는 구조로 <b>사실상 주거용으로 사용하는 건물</b></td></tr>
<tr><td>소득세법 제89조①3호</td><td>1세대1주택(양도가액 12억 원 초과 고가주택 제외)과 딸린 토지의 양도소득은 비과세</td></tr>
<tr><td>시행령 제154조①</td><td>양도일 현재 국내 1주택, <b>보유기간 2년 이상</b>(취득 당시 조정대상지역이면 거주 2년 이상도)</td></tr>
<tr><td>시행령 제154조⑤</td><td>주택이 아닌 건물을 사실상 주거용으로 쓰면 그 보유기간은 <b>사실상 주거용으로 사용한 날</b>부터 셉니다</td></tr>
</table></div>

<h2>2. 국세청은 이렇게 봅니다</h2>
<div class="tbl"><table>
<tr><th>해석</th><th>내용</th></tr>
<tr><td>서면-2026-부동산-1400<br>(2026.12.18.)</td><td>① 주택을 주택 외 용도로 쓰다 다시 주택으로 바꿔 양도하면, 보유·거주기간은 취득일부터 양도일까지 중 <b>주택으로 사용한 기간을 통산</b>(사실상 주거용으로 쓴 날은 사실판단)<br>② 한 울타리 안 2동을 하나의 주거공간으로 쓰면 1주택이지만, <b>그중 1동이 시행령 제154조①을 못 채우면 그 부분은 과세</b><br>③ 주택부수토지 면적 = 전체 토지면적 × 주택부분 연면적 ÷ 건물 전체 연면적<br>④ 일괄 양도 시 주택 1동의 가액은 양도 당시 <b>개별주택가격</b>으로 안분(없거나 한꺼번에 고시되면 기준시가)</td></tr>
<tr><td>재산세과-2794<br>(2008.9.11.)</td><td>사실상 <b>사업용 숙박용역을 제공하는 건물은 주택에 해당하지 않음</b>. 민박용 건물이 주택인지는 사실판단</td></tr>
</table></div>

<h2>3. 가액은 이렇게 나눕니다 (예시)</h2>
<div class="tbl"><table>
<tr><th>구분</th><th>개별주택가격</th><th>안분한 양도가액</th></tr>
<tr><td>a동(민박 사용, 주택 사용 2년 미만)</td><td>1억 2천만 원</td><td><b>2억 4천만 원 → 과세 대상</b></td></tr>
<tr><td>b동(계속 거주, 요건 충족)</td><td>1억 8천만 원</td><td>3억 6천만 원 → 비과세</td></tr>
<tr><td>합계</td><td>3억 원</td><td>6억 원(일괄 양도)</td></tr>
</table></div>
<p class="small">※ 계산: 6억 원 × 1.2억 ÷ 3억 = 2.4억 원. 이해를 돕기 위한 단순 예시이며, 실제 취득가액·부수토지 안분과 세액은 따로 계산합니다. 주택으로 쓰지 않은 건물의 부수토지가 비사업용 토지에 해당하는지도 함께 살펴야 합니다.</p>

<h2>4. 이런 점을 꼭 확인하세요</h2>
<ul>
<li>민박 <b>신고·폐업 날짜</b>와 실제로 가족이 살기 시작한 날을 증빙으로 남겨 두세요(주거용 사용일은 사실판단입니다).</li>
<li>두 동을 <b>하나의 주거공간</b>으로 썼는지(한 세대가 함께 사용)가 출발점입니다. 다른 세대가 따로 살면 1주택으로 보지 않을 수 있습니다.</li>
<li>민박을 접은 뒤 <b>주택 사용 기간이 2년</b>을 채운 다음 파는 것이 유리한지 따져 보세요.</li>
<li>용도를 바꾼 건물의 보유기간 계산은 <a href="/column/46-one-house-holding-period.html">칼럼 46</a>도 참고하세요.</li>
</ul>

<h2>5. 챙겨 두실 것</h2>
<ul class="check">
<li>☐ 농어촌민박 사업 신고확인증·폐업 신고 서류</li>
<li>☐ 건축물대장(동별 연면적·용도), 토지대장</li>
<li>☐ 동별 개별주택가격 확인서</li>
<li>☐ 전입·거주 증빙(공과금 등)</li>
</ul>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>민박 신고·폐업 서류</td><td>주택 외 용도 사용 기간</td></tr>
<tr><td>건축물대장</td><td>동별 연면적(부수토지 안분)</td></tr>
<tr><td>매매계약서</td><td>일괄 양도가액</td></tr>
</table></div>
""" + _CTA

BASIS = '2027.01.01 현행 법령 기준'
def HD(): return '<div class="ver">2027 Ver.</div><div class="brand"><img src="mark.png">세무법인 인성</div>'
def FT(n, basis=True, law=''): return (f'<div class="basis">{law + " · " if law else ""}{BASIS}</div>' if basis else '') + f'<div class="pg">{n} / 7</div>'

CARDS = [
f"""<div class="c bg-night">{HD()}
<div class="bokeh" style="left:90px;top:220px;width:120px;height:120px;background:#d9f2c4;opacity:.3"></div>
<div class="bokeh" style="left:860px;top:260px;width:90px;height:90px;background:#ffe3b0;opacity:.25"></div>
<div class="cv-glow"></div>
<img class="ch" src="ch/wow-magnify.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">한 울타리 두 동, 한 동은 민박</div><div class="t">민박 쓴 동은<br>따로 따져요</div><div class="series">양도세 절세 series {SERIES}편</div></div>
{FT(1, False)}</div>""",
f"""<div class="c dk bg-mint">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#11684a">고객님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:840px"><div class="who">윤○○ 님</div><div class="say">한 동은 1년 민박,<br>한 동은 거주했어요.<br><span class="mk">전부 비과세죠?</span></div></div>
<div class="bub r" style="right:60px;top:690px;width:680px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">민박 쓴 동은<br><span class="hl">과세될 수 있어요</span></div></div>
<img class="ch" src="ch/smile-thumb.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#11684a">퀴즈로 확인 →</div>
{FT(2, False)}</div>""",
f"""<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:56px;font-weight:900;line-height:1.3;letter-spacing:-2px">민박으로 쓴 기간도<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">주택 보유기간</span>에<br>들어간다?</div>
<div class="ox x" style="left:60px;top:640px"></div>
<img class="ch" src="ch/wink-none.svg" style="left:470px;top:620px;width:460px">
<div class="note" style="top:1020px">정답은 <b class="hl" style="font-weight:900">X</b>! 주택으로<br><b style="font-weight:900">쓴 기간만 통산</b>해요</div>
{FT(3, True, '서면-2026-부동산-1400')}</div>""",
f"""<div class="c bg-navy">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">이 순서로 판단해요</div><div class="h1" style="margin-top:8px">두 동 일괄 양도</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#2fa36b">①</div><div class="tx">한 세대가 하나의<br>주거공간 → 1주택</div></div>
 <div class="row"><div class="ic" style="background:#e08a1e">②</div><div class="tx">동별로 주택 사용<br>기간 2년 확인</div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">못 채운 동은<br><span style="color:#c0392b">그 부분만 과세</span></div></div>
</div>
{FT(4, True, '소득령 제154조, 서면-2026-부동산-1400')}</div>""",
f"""<div class="c bg-forest">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="font-size:34px;color:#fff3b0">핵심 기준</div><div class="h1" style="margin-top:8px">이것만 기억</div></div>
<div class="tiles" style="top:390px">
 <div class="tile t-blue"><div class="who">보유기간</div><div class="amt" style="font-size:50px">2년 이상</div></div>
 <div class="tile t-green"><div class="who">고가주택</div><div class="amt" style="font-size:50px">12억 초과</div></div>
 <div class="tile t-orange"><div class="who">가액 안분</div><div class="amt" style="font-size:46px">개별주택가격</div></div>
 <div class="tile t-violet"><div class="who">부수토지</div><div class="amt" style="font-size:50px">연면적 비율</div></div>
</div>
<div class="abs" style="left:60px;right:60px;top:1060px;font-size:32px;font-weight:800;color:#fff">사업용 숙박 건물은 주택이 아닐 수 있어요</div>
{FT(5, True, '소득세법 제88조·제89조')}</div>""",
f"""<div class="c dk bg-sky">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#1b5fa8">6억 원 일괄 양도 예시</div><div class="h1" style="font-size:62px;margin-top:6px">민박 동 몫은?</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>a동 주택가격</small><b style="font-size:50px">1.2억</b></div><div class="op">÷</div><div class="bx"><small>전체</small><b style="font-size:50px">3억</b></div></div>
<div class="total" style="top:610px"><small>a동 양도가액</small><b>2억 4천만 원</b><span>6억 × 1.2억 ÷ 3억 · 이 부분 과세 대상</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e">민박 폐업 날짜<br><b style="color:#e0463c">증빙 꼭 남기세요!</b></div>
{FT(6, True, '서면-2026-부동산-1400')}</div>""",
CTA('시골집 두 동을 파신다면,', '<span class="hl">동별 사용 기간</span>부터 확인해요!', '2027.01.01').replace('2026 Ver.', '2027 Ver.'),
]
