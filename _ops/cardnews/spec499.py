import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]
CTA = runpy.run_path(os.path.join(_D, 'cta.py'))['CTA']

NUM = 499
SERIES = '76'
SLUG = 'long-term-deduction-residence-period-whole-family-moved-vs-one-member-away'
CAT = '양도소득세'
DATE = '2027-01-01'
TITLE = '전근으로 집을 비웠던 기간, 장기보유특별공제 거주기간에 들어갈까요 — 가족이 모두 이사 갔다면 빠지고, 한 사람만 떨어져 살았다면 들어갑니다'
DESC = '12억 원 넘는 1세대 1주택의 장기보유특별공제(표2) 거주기간을 셀 때, 근무·취학상 형편으로 세대 전원이 다른 곳으로 이사 간 기간은 거주기간에 넣지 않습니다(사전-2021-법령해석재산-1812, 서면-2022-부동산-1685, 서면-2021-부동산-4877). 반대로 세대원 일부만 근무상 형편 등 부득이한 사유로 따로 살고 나머지 가족이 그 집에 살았다면 그 기간을 거주기간에 포함할 수 있습니다(서면-2020-부동산-4972, 기획재정부 재산세제과-942). 2027-01-01 현행 법령 기준.'
OGDESC = '소득세법 제95조②(표2), 시행령 제159조의4, 국세청 사전-2021-법령해석재산-1812·서면-2020-부동산-4972, 기획재정부 재산세제과-942'
TAGS = ['양도소득세', '장기보유특별공제', '거주기간', '고가주택', '주말부부', '부산세무사']
ALTS = ['전근 기간 거주기간 (표지)', '서울 발령으로 집 비운 경우 문의 (상담 질문)', '가족 모두 이사 가도 포함 O·X 퀴즈', '상황별 거주기간 (목록)', '표2 공제율 (숫자 타일)', '거주기간 차이 세액 예시 (계산 예시)', '양도세 상담 (상담 안내)']

BODY = """<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
부산 집을 두고 <b>서울로 발령</b>이 나서 몇 년 떠나 있었던 분들이 많으시지요. 12억 원이 넘는 집을 팔 때는 장기보유특별공제(표2)의 <b>거주기간</b>에 따라 세금이 크게 달라지는데, 집을 비운 기간이 거주기간에 들어가는지는 <b>가족 모두가 떠났는지, 한 사람만 떠났는지</b>에 따라 갈립니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li>근무·취학 형편으로 <b>세대 전원이 이사 간 기간</b>은 표2 거주기간에 <b>넣지 않습니다</b>(사전-2021-법령해석재산-1812 등).</li><li><b>세대원 일부만</b> 근무상 형편 등으로 따로 살고 <b>나머지 가족이 그 집에 살았다면</b> 그 기간은 거주기간에 <b>포함할 수 있습니다</b>(서면-2020-부동산-4972, 재산세제과-942).</li><li>거주기간 1년마다 공제율이 <b>4%씩</b>(최대 40%) 달라지니, 주민등록·실거주 기록을 잘 남겨 두세요.</li></ol>
<div class="small" style="margin-top:8px">(소득세법 제95조②, 시행령 제159조의4 / 2027-01-01 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"부산 아파트에서 5년 살다가 서울로 발령이 나서 온 가족이 5년 동안 서울에 살다 왔습니다. 남편 혼자 서울에 갔으면 달라졌을까요?"</div>

<h2>1. 표2 장기보유특별공제, 거주기간이 절반입니다</h2>
<div class="tbl"><table>
<tr><th>구분</th><th>공제율</th></tr>
<tr><td>대상</td><td>양도일 현재 1세대 1주택(고가주택 포함)으로 <b>보유기간 중 거주기간 2년 이상</b>(시행령 제159조의4)</td></tr>
<tr><td>보유기간별</td><td>3년 이상 12%, 1년마다 4%씩 늘어 <b>10년 이상 40%</b></td></tr>
<tr><td>거주기간별</td><td>2년 이상 8%(보유 3년 이상), 3년 이상 12%, 1년마다 4%씩 늘어 <b>10년 이상 40%</b></td></tr>
<tr><td>합계</td><td>최대 <b>80%</b></td></tr>
</table></div>

<h2>2. 국세청은 이렇게 나눕니다</h2>
<div class="tbl"><table>
<tr><th>상황</th><th>해석</th><th>거주기간</th></tr>
<tr><td>직장이 서울→부산으로 바뀌어 <b>가족 모두</b> 부산으로 이사 갔다가 돌아온 기간</td><td>사전-2021-법령해석재산-1812 (2021.12.24.)</td><td><b>포함 안 함</b></td></tr>
<tr><td>근무상 형편 등으로 <b>세대 전부</b>가 거주하지 못한 기간</td><td>서면-2022-부동산-1685 (2022.4.14.)</td><td><b>포함 안 함</b></td></tr>
<tr><td><b>취학상 형편</b>으로 세대 전원이 거주하지 않은 기간</td><td>서면-2021-부동산-4877 (2022.11.9.)</td><td><b>포함 안 함</b></td></tr>
<tr><td>본인은 근무상 형편으로 <b>처음부터</b> 못 살고 배우자·자녀가 산 기간 (부산 아파트 사례)</td><td>서면-2020-부동산-4972 (2023.3.24.)</td><td><b>포함 가능</b></td></tr>
<tr><td>사업상 형편 등 부득이한 사유로 거주자가 <b>일시 퇴거</b>하고 나머지 세대원이 산 기간</td><td>기획재정부 재산세제과-942 (2022.8.10.), 서면-2021-법규재산-6615 (2022.8.17.)</td><td><b>포함 가능</b></td></tr>
</table></div>
<p class="small">※ 1세대에는 취학·질병 요양·근무상 또는 사업상 형편으로 본래 주소에서 <b>일시 퇴거한 사람</b>도 포함됩니다(소득세법 제88조제6호). 그래서 가족 일부가 잠시 떨어져 살아도 그 집에 남은 가족이 살았다면 ‘1세대가 거주한 것’으로 보는 것입니다.</p>

<h2>3. 세금 차이는 (가상 사례)</h2>
<p>부산 아파트를 8억 원에 사서 10년 보유 후 20억 원에 팝니다(1세대 1주택). 12억 원 초과분에 해당하는 양도차익은 <b>4억 8천만 원</b>입니다.</p>
<div class="tbl"><table>
<tr><th>구분</th><th>가족 모두 5년 이사</th><th>남편만 5년 서울 근무</th></tr>
<tr><td>인정 거주기간</td><td>5년</td><td>10년</td></tr>
<tr><td>장기보유특별공제율</td><td>40% + 20% = 60%</td><td>40% + 40% = <b>80%</b></td></tr>
<tr><td>양도소득금액</td><td>1억 9,200만 원</td><td>9,600만 원</td></tr>
<tr><td>과세표준(기본공제 250만 원)</td><td>1억 8,950만 원</td><td>9,350만 원</td></tr>
<tr><td>산출세액</td><td>5,207만 원</td><td><b>1,728만 5천 원</b></td></tr>
</table></div>
<p class="small">※ python으로 계산·검산한 가상 사례입니다(지방소득세 10% 별도, 필요경비 생략). 차이는 약 <b>3,478만 원</b>입니다.</p>

<h2>4. 이런 점을 꼭 확인하세요</h2>
<ul>
<li>남은 가족이 <b>실제로 그 집에 살았다는 기록</b>(주민등록, 자녀 학교, 관리비·공과금)을 남겨 두세요.</li>
<li>떨어져 산 사유가 <b>근무·사업·취학·요양 등 부득이한 사유</b>인지, 일시 퇴거인지가 중요합니다. 사실관계에 따라 판단이 달라질 수 있습니다.</li>
<li>1세대 1주택 비과세의 기본은 <a href="/column/01-one-house-exemption.html">칼럼 01</a>, 동일세대 상속주택의 거주기간 통산은 <a href="/column/481-same-household-inherited-house-holding-period-long-term-deduction.html">칼럼 481</a>을 참고하세요.</li>
</ul>

<h2>5. 챙겨 두실 것</h2>
<ul class="check">
<li>☐ 가족 전원의 주민등록초본(전입·전출 이력)</li>
<li>☐ 인사발령·재직증명서(근무상 형편)</li>
<li>☐ 자녀 재학증명서</li>
<li>☐ 관리비·공과금 납부 내역</li>
</ul>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>주민등록초본</td><td>세대원별 거주기간</td></tr>
<tr><td>매매계약서</td><td>보유기간·양도차익</td></tr>
<tr><td>발령·재학 서류</td><td>부득이한 사유</td></tr>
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
<div class="cv-txt"><div class="kick">전근으로 집을 비웠다면</div><div class="t">가족 모두 떠나면 빼고<br>한 명만 떠나면 넣어요</div><div class="series">양도세 절세 series {SERIES}편</div></div>
{FT(1, False)}</div>""",
f"""<div class="c dk bg-mint">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#11684a">고객님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:840px"><div class="who">정○○ 님</div><div class="say">서울 발령으로 5년간<br>부산 집을 비웠어요.<br><span class="mk">거주기간에 들어가나요?</span></div></div>
<div class="bub r" style="right:60px;top:690px;width:680px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">가족이 남아 살았다면<br><span class="hl">들어갈 수 있어요</span></div></div>
<img class="ch" src="ch/smile-thumb.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#11684a">퀴즈로 확인 →</div>
{FT(2, False)}</div>""",
f"""<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:56px;font-weight:900;line-height:1.3;letter-spacing:-2px">전근으로 가족이<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">모두 이사 간</span> 기간도<br>거주기간이다?</div>
<div class="ox x" style="left:60px;top:640px"></div>
<img class="ch" src="ch/wink-none.svg" style="left:470px;top:620px;width:460px">
<div class="note" style="top:1020px">정답은 <b class="hl" style="font-weight:900">X</b>! 세대 전원이 떠난<br><b style="font-weight:900">기간은 빠져요</b></div>
{FT(3, True, '사전-2021-법령해석재산-1812')}</div>""",
f"""<div class="c bg-navy">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">상황별로 달라요</div><div class="h1" style="margin-top:8px">표2 거주기간</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#e0463c">✕</div><div class="tx">가족 모두 전근 이사<br>거주기간 아님</div></div>
 <div class="row"><div class="ic" style="background:#e0463c">✕</div><div class="tx">자녀 학교 따라 모두 이사<br>거주기간 아님</div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">○</div><div class="tx">한 사람만 근무지로<br><span style="color:#2456b3">남은 가족 거주 → 포함</span></div></div>
</div>
{FT(4, True, '서면-2020-부동산-4972 · 재산세제과-942')}</div>""",
f"""<div class="c bg-forest">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="font-size:34px;color:#fff3b0">1세대 1주택 표2</div><div class="h1" style="margin-top:8px">숫자로 기억</div></div>
<div class="tiles" style="top:390px">
 <div class="tile t-blue"><div class="who">보유 10년</div><div class="amt">40%</div></div>
 <div class="tile t-green"><div class="who">거주 10년</div><div class="amt">40%</div></div>
 <div class="tile t-orange"><div class="who">거주 1년마다</div><div class="amt">4%</div></div>
 <div class="tile t-violet"><div class="who">최대</div><div class="amt">80%</div></div>
</div>
<div class="abs" style="left:60px;right:60px;top:1060px;font-size:32px;font-weight:800;color:#fff">거주기간 2년 이상이어야 표2 적용</div>
{FT(5, True, '소득세법 제95조②, 시행령 제159조의4')}</div>""",
f"""<div class="c dk bg-sky">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#1b5fa8">8억→20억, 10년 보유 예시</div><div class="h1" style="font-size:62px;margin-top:6px">거주 5년 vs 10년</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>가족 모두 이사</small><b style="font-size:50px">5,207만</b></div><div class="op">→</div><div class="bx"><small>한 명만 근무지</small><b style="font-size:50px">1,729만</b></div></div>
<div class="total" style="top:610px"><small>공제율 60% → 80%</small><b>약 3,478만 원 차이</b><span>산출세액 기준 가상 사례</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e">주민등록·실거주 기록<br><b style="color:#e0463c">꼭 남겨 두세요!</b></div>
{FT(6, True, '소득세법 제95조②')}</div>""",
CTA('전근·유학으로 집을 비우셨다면,', '<span class="hl">누가 살았는지</span>부터 확인해요!', '2027.01.01').replace('2026 Ver.', '2027 Ver.'),
]
