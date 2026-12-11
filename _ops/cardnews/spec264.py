import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]

NUM = 264
SLUG = 'earned-income-child-tax-credit'
CAT = '종합소득세'
DATE = '2026-12-11'
TITLE = '근로장려금·자녀장려금, 우리 집도 받을 수 있을까요 — 단독 2,200만·홑벌이 3,200만·맞벌이 4,400만 원 미만, 재산 2억 4천만 원 미만, 최대 165만·285만·330만 원, 자녀 1명당 최대 100만 원'
DESC = '근로·사업·종교인소득이 있는 가구는 부부 합산 총소득이 단독가구 2,200만 원, 홑벌이 3,200만 원, 맞벌이 4,400만 원 미만이고 가구원 재산 합계가 2억 4천만 원 미만이면 근로장려금(최대 165만·285만·330만 원)을 받을 수 있습니다. 18세 미만 부양자녀가 있고 총소득 7천만 원 미만이면 자녀장려금(1명당 최대 100만 원)도 받습니다. 정기 신청은 5월, 근로소득만 있으면 반기 신청(9월·3월)도 가능하며, 재산 1억 7천만 원 이상은 50%만 지급합니다. 조세특례제한법 제100조의3~제100조의7, 제100조의28~제100조의31 기준. 2026-12-11 현행 법령 기준.'
OGDESC = '조세특례제한법 제100조의3·제100조의5·제100조의28·제100조의29'
TAGS = ['근로장려금', '자녀장려금', '장려금신청', '5월신청', '홑벌이', '부산세무사']
ALTS = ['근로·자녀장려금 (표지)', '근로·자녀장려금 (상담 질문)', '근로·자녀장려금 (소득 기준)', '근로·자녀장려금 (O·X 퀴즈)', '근로·자녀장려금 (계산)', '근로·자녀장려금 (신청 시기)', '근로·자녀장려금 (상담 안내)']

BODY = '''<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
일하는 가구의 생활을 돕기 위해 세무서가 지급하는 돈이 있습니다. 바로 <b>근로장려금</b>과 <b>자녀장려금</b>입니다. 그런데 "우리는 해당이 안 되겠지" 하고 신청을 놓치는 분들이 많습니다. 오늘은 누가, 얼마를, 언제 받을 수 있는지 쉽게 정리해 드리겠습니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li>부부 합산 총소득이 <b>단독 2,200만·홑벌이 3,200만·맞벌이 4,400만 원 미만</b>, 가구 재산 <b>2억 4천만 원 미만</b>이면 근로장려금(최대 <b>165만·285만·330만 원</b>)을 받습니다.</li><li>18세 미만 부양자녀가 있고 총소득 <b>7천만 원 미만</b>이면 자녀장려금(자녀 1명당 최대 <b>100만 원</b>)을 받습니다.</li><li>정기 신청은 <b>5월</b>, 근로소득만 있으면 <b>반기 신청(9월·3월)</b>도 됩니다. 재산 1억 7천만 원 이상이면 50%만 지급, 늦게 신청하면 95%만 지급합니다.</li></ol>
<div class="small" style="margin-top:8px">(조세특례제한법 제100조의3~제100조의7, 제100조의28~제100조의31 / 2026-12-11 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"남편 월급만으로 아이 둘을 키우고 있는데, 장려금을 받을 수 있을까요?"</div>

<h2>사례로 먼저 보겠습니다</h2>
<p>강○○ 님(가칭) 가구는 남편 혼자 일하며 2026년 총급여가 <b>2,600만 원</b>이고, 배우자는 소득이 없습니다. 자녀는 <b>6세·10세 두 명</b>, 가구 재산(시행령으로 정하는 재산 기준)은 <b>1억 5천만 원</b>입니다.</p>
<p class="small">※ 이해를 돕기 위해 구성한 가상 사례입니다.</p>

<h2>1. 가구 유형별 기준과 최대 금액</h2>
<div class="tbl"><table>
<tr><th>가구 유형</th><th>뜻</th><th>총소득 기준</th><th>근로장려금 최대</th></tr>
<tr><td>단독가구</td><td>배우자·부양자녀·70세 이상 부양 부모가 없는 가구</td><td>2,200만 원 미만</td><td>165만 원</td></tr>
<tr><td>홑벌이 가구</td><td>배우자 총급여액 등이 300만 원 미만이거나, 배우자 없이 부양자녀 또는 70세 이상 부모를 부양하는 가구</td><td>3,200만 원 미만</td><td>285만 원</td></tr>
<tr><td>맞벌이 가구</td><td>본인과 배우자 총급여액 등이 각각 300만 원 이상</td><td>4,400만 원 미만</td><td>330만 원</td></tr>
</table></div>
<p>재산은 가구원 전체가 가진 토지·건물·자동차·예금 등(시행령으로 정하는 재산)을 합해 <b>2억 4천만 원 미만</b>이어야 하고, <b>1억 7천만 원 이상</b>이면 산정액의 50%만 받습니다(제100조의5제4항). 자녀장려금은 <b>18세 미만 부양자녀</b>(소득금액 100만 원 이하)가 있고 총소득 <b>7천만 원 미만</b>인 홑벌이·맞벌이 가구가 대상이며, 자녀 1명당 최대 100만 원입니다(제100조의28·제100조의29). 연말정산 등에서 받은 <b>자녀세액공제와는 중복되지 않아</b> 그만큼 조정됩니다(제100조의30제2항).</p>

<h2>2. 강○○ 님 가구 계산(홑벌이)</h2>
<div class="tbl"><table>
<tr><th>구분</th><th>계산</th><th>금액(약)</th></tr>
<tr><td>근로장려금</td><td>285만 원 − (2,600만 − 1,400만) × 285/1,800</td><td><b>950,000</b></td></tr>
<tr><td>자녀장려금</td><td>2명 × [100만 원 − (2,600만 − 2,100만) × 50/4,900]</td><td><b>1,897,000</b></td></tr>
<tr><td>합계</td><td></td><td><b>약 284만 원</b></td></tr>
</table></div>
<p>재산이 1억 7천만 원 미만이라 감액이 없습니다. 실제 지급액은 소득 구간별로 정한 <b>산정표</b>로 결정되므로 몇천 원 차이가 날 수 있고, 연말정산에서 자녀세액공제를 받았다면 그만큼 자녀장려금이 줄어듭니다.</p>
<p class="small">※ python으로 계산·검산했습니다(법률의 산식 기준, 산정표 적용 전).</p>

<h2>3. 신청 시기</h2>
<ul class="check">
<li>☐ <b>정기 신청</b>: 종합소득세 확정신고 기간인 <b>5월 1일~31일</b>(2026년 소득분은 2027년 5월).</li>
<li>☐ <b>반기 신청</b>(근로소득만 있는 경우, 근로장려금): 상반기분 <b>9월 1일~15일</b>, 하반기분 다음 해 <b>3월 1일~15일</b>.</li>
<li>☐ <b>기한 후 신청</b>: 5월이 지나도 6개월 안에 신청할 수 있지만 <b>95%만</b> 지급합니다(제100조의7제2항).</li>
<li>☐ 사업소득이 있는 분은 5월 <b>종합소득세 신고를 함께</b> 해야 장려금이 인정됩니다(제100조의6제5항).</li>
</ul>
<p>국세청 안내문을 받지 못하셨더라도 요건에 맞으면 직접 신청하실 수 있습니다. 가구 유형·재산 판단이 헷갈리시면 편하게 상담해 주세요.</p>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>근로소득 원천징수영수증·사업소득 자료</td><td>총소득·총급여액 등</td></tr>
<tr><td>주민등록등본·가족관계증명서</td><td>가구 유형·부양자녀</td></tr>
<tr><td>부동산·임차보증금·예금·자동차 등 재산 자료</td><td>재산 합계</td></tr>
<tr><td>국세청 장려금 안내문(받은 경우)</td><td>신청 방법</td></tr>
</table></div>
''' + _CTA

BASIS = '2026.12.11 현행 법령 기준'
def HD(): return '<div class="ver">2026 Ver.</div><div class="brand"><img src="mark.png">세무법인 인성</div>'
def FT(n, basis=True, law=''): return (f'<div class="basis">{law + " · " if law else ""}{BASIS}</div>' if basis else '') + f'<div class="pg">{n} / 7</div>'

_S217 = runpy.run_path(os.path.join(_D, 'spec217.py'))

CARDS = [
# 1 표지
f'''<div class="c bg-pink">{HD()}
<div class="bokeh" style="left:90px;top:220px;width:120px;height:120px;background:#ffe3b0;opacity:.3"></div>
<div class="bokeh" style="left:860px;top:260px;width:90px;height:90px;background:#fff;opacity:.35"></div>
<div class="cv-glow"></div>
<img class="ch" src="ch/smile-piggy.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">일하는 가구 지원금</div><div class="t">근로·자녀장려금<br>우리 집도?</div><div class="series">종합소득세 절세 series 24편</div></div>
{FT(1, False)}</div>''',
# 2 대화
f'''<div class="c dk bg-cream">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#a0522d">고객님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:820px"><div class="who">강○○ 님</div><div class="say">남편 월급으로<br>아이 둘 키워요,<br><span class="mk">장려금</span> 되나요?</div></div>
<div class="bub r" style="right:60px;top:690px;width:660px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">약 <span class="hl">284만 원</span><br>받으실 수 있어요</div></div>
<img class="ch" src="ch/wink-thumb.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#a0522d">기준 보기 →</div>
{FT(2, False)}</div>''',
# 3 타일
f'''<div class="c bg-forest">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">부부 합산 총소득 기준 · 재산 2.4억 미만</div><div class="h1" style="margin-top:8px">근로장려금 최대</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#e0463c">①</div><div class="tx">단독 2,200만 미만<br><span style="color:#c0392b">최대 165만 원</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">홑벌이 3,200만 미만<br><span style="color:#1b5fa8">최대 285만 원</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">③</div><div class="tx">맞벌이 4,400만 미만<br><span style="color:#1f8a57">최대 330만 원</span></div></div>
</div>
{FT(3, True, '조특법 제100조의3①·제100조의5①')}</div>''',
# 4 OX
f'''<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:62px;font-weight:900;line-height:1.3;letter-spacing:-2px">5월 신청을 놓치면<br>장려금은<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">아예 못 받는다?</span></div>
<div class="ox x" style="left:60px;top:600px"></div>
<img class="ch" src="ch/wow-none.svg" style="left:470px;top:580px;width:480px">
<div class="note" style="top:1000px">정답은 <b class="hl" style="font-weight:900">X</b>! 6개월 안에 신청하면<br><b style="font-weight:900">95%를 받을 수 있어요.</b></div>
{FT(4, True, '조특법 제100조의6⑧·제100조의7②')}</div>''',
# 5 계산
f'''<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">홑벌이 2,600만 · 자녀 2명 (가상 사례)</div><div class="h1" style="font-size:62px;margin-top:6px">장려금 계산</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>근로장려금</small><b style="color:#2fa36b">95만</b></div><div class="op">+</div><div class="bx"><small>자녀장려금</small><b style="color:#ff5c8a">약 190만</b></div></div>
<div class="total" style="top:610px"><small>재산 1.5억 → 감액 없음</small><b>약 284만 원</b><span>실제는 산정표로 결정</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e"><b style="color:#e0463c">참고</b><br>· 재산 1.7억 이상이면 50%<br>· 자녀세액공제와 중복 안 됨</div>
{FT(5, True, '조특법 제100조의5·제100조의29·제100조의30②')}</div>''',
# 6 신청 시기
f'''<div class="c bg-orange">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#fff3c4;font-size:34px">달력에 적어 두세요</div><div class="h1" style="margin-top:8px">신청 시기</div></div>
<div class="rows" style="top:390px">
 <div class="row"><div class="ic" style="background:#e0463c">①</div><div class="tx">정기 신청<br><span style="color:#c0392b">5월 1일~31일</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">반기(근로소득만)<br><span style="color:#1b5fa8">9월 1~15일 · 3월 1~15일</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">③</div><div class="tx">기한 후 6개월<br><span style="color:#1f8a57">95% 지급</span></div></div>
</div>
{FT(6, True, '조특법 제100조의6①⑦⑧')}</div>''',
# 7 상담 안내
_S217['CARDS'][6].replace('공익 출연 전에', '장려금 받을 수 있는지').replace('<span class="hl">기한</span> 확인!', '<span class="hl">요건</span> 확인!').replace('2026.11.27 현행', '2026.12.11 현행'),
]
