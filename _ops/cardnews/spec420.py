import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]
CTA = runpy.run_path(os.path.join(_D, 'cta.py'))['CTA']


NUM = 420
SLUG = 'fishery-land-in-kind-contribution-reduction-to-carryover-2027'
CAT = '양도소득세'
DATE = '2026-12-25'
TITLE = '[2027년 개정] 양식장 토지·건물을 영어조합법인·어업회사법인에 현물출자하신다면 — 2026년 12월 31일까지 현물출자분은 양도세 100% 감면, 2027년부터는 감면 대신 "이월과세"로 바뀝니다'
DESC = '현행 조세특례제한법 제67조제4항은 어업용 토지등(육상해수양식업·수산종자생산업에 직접 쓰는 토지·건물)이 있는 지역 등에 거주하며 4년 이상 직접 사용한 어업인이 2026년 12월 31일 이전에 영어조합법인·어업회사법인에 현물출자하면 양도소득세 100%를 감면합니다(시행령 제64조). 2026년 12월 22일 개정으로 2027년 1월 1일 이후 현물출자분부터는 감면이 아니라 이월과세(조특법 제2조제1항제6호)를 적용하고, 3년 안에 출자지분의 50% 이상을 처분하면 이월과세액에 이자상당액을 더해 양도소득세로 냅니다(개정 제67조④~⑧, 부칙 제15조). 영어조합법인 법인세 면제·배당소득 비과세 기한은 삭제되었습니다.'
OGDESC = '조세특례제한법 제67조(2027.1.1. 시행), 부칙(법률 제22152호) 제15조'
TAGS = ['영어조합법인', '어업회사법인', '현물출자', '이월과세', '양도소득세', '부산세무사']
ALTS = ['어업용 토지 현물출자 (표지)', '어업용 토지 현물출자 (상담 질문)', '2026년과 2027년 비교', '어업용 토지 현물출자 (O·X 퀴즈)', '이월과세 흐름', '어업용 토지 현물출자 (요건)', '어업용 토지 현물출자 (상담 안내)']

BODY = """<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
부산·경남 바닷가에서 <b>육상 양식장</b>이나 <b>수산종자 생산시설</b>을 운영하시는 어업인 분들 중에는 시설을 <b>영어조합법인·어업회사법인</b>에 현물출자해 법인으로 운영하려는 분들이 계십니다. 지금까지는 일정 요건을 갖추면 현물출자로 생기는 양도소득세를 <b>100% 감면</b>받았는데, <b>2026년 12월 22일 개정된 조세특례제한법</b>으로 <b>2027년 1월 1일 이후 현물출자분부터는 '이월과세'</b>로 바뀝니다. 올해가 며칠 남지 않았으니 계획 중이신 분은 꼭 확인해 보세요.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li><b>2026년 12월 31일 이전</b> 현물출자: 요건을 갖춘 어업인의 어업용 토지·건물 현물출자 양도소득세 <b>100% 감면</b>(현행 조특법 제67조④). 3년 안에 출자지분을 양도하면 감면세액을 다시 냅니다.</li><li><b>2027년 1월 1일 이후</b> 현물출자: 감면 대신 <b>이월과세</b> — 지금은 세금을 안 내지만, 나중에 <b>법인이 그 토지·건물을 팔 때</b> 개인이 냈어야 할 양도소득세 상당액을 <b>법인세로</b> 냅니다(개정 제67조④, 제2조①6호).</li><li>이월과세를 받은 뒤 <b>3년 안에 출자지분의 50% 이상</b>을 처분하면 이월과세액에 <b>이자상당액</b>을 더해 양도소득세로 냅니다(개정 제67조⑤⑦).</li></ol>
<div class="small" style="margin-top:8px">(조세특례제한법 제67조(현행 및 2027.1.1. 시행본), 같은 법 시행령 제64조, 부칙(법률 제22152호, 2026.12.22.) 제15조 / 2026-12-25 공포 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"20년 운영한 육상 양식장을 내년에 어업회사법인으로 넘기려고 합니다. 양도세 감면이 계속 되나요?"</div>

<h2>1. 2026년과 2027년, 이렇게 달라집니다</h2>
<div class="tbl"><table>
<tr><th>구분</th><th>2026.12.31. 이전 현물출자</th><th>2027.1.1. 이후 현물출자</th></tr>
<tr><td>혜택</td><td>양도소득세 <b>100% 감면</b></td><td><b>이월과세</b>(과세를 법인 양도 때로 넘김)</td></tr>
<tr><td>나중에 세금</td><td>감면받은 세액은 다시 내지 않음(사후관리 위반 제외)</td><td>법인이 그 자산을 팔 때 이월과세액을 <b>법인세로 납부</b></td></tr>
<tr><td>사후관리</td><td>출자일부터 3년 안에 출자지분 양도 시 양도 지분 비율만큼 감면세액 납부(이자상당액 가산)</td><td>출자일부터 3년 안에 지분 <b>50% 이상</b> 처분 시 이월과세액(법인이 이미 낸 세액 제외) 납부 + 이자상당액</td></tr>
<tr><td>감면 종합한도(연 1억·5년 2억)</td><td>적용</td><td>적용 대상 목록에서 빠짐(이월과세이므로)</td></tr>
</table></div>
<p class="small">※ 현행: 조특법 제67조④⑤⑦, 시행령 제64조⑤⑥(현물출자 전 직접 사용 기간과 출자 후 기간을 합쳐 8년 미만인 경우 등). 2027년: 개정 제67조④~⑧, 제133조①(2027.1.1. 시행). 이월과세의 세부 계산·처분 판단 기준은 시행령으로 정하는데, 2026년 12월 25일 현재 관련 시행령 개정은 공포되지 않았습니다.</p>

<h2>2. 누가 받을 수 있나요? (현행 요건)</h2>
<ul>
<li><b>어업인</b>: 「수산업법」에 따른 어업인 또는 일정한 수산종자생산업자</li>
<li><b>거주·경작</b>: 토지·건물이 있는 시·군·구, 연접 시·군·구 또는 직선거리 30km 이내에 거주하면서 <b>4년 이상 직접 어업에 사용</b></li>
<li><b>대상 자산</b>: 육상해수양식업·수산종자생산업(바다·바닷가 등 해수면 이용)에 <b>직접 쓰는 토지·건물</b></li>
<li><b>받는 법인</b>: 농어업경영정보를 등록한 <b>영어조합법인·어업회사법인</b></li>
</ul>
<p class="small">(조특법 시행령 제64조③④) 주거·상업·공업지역에 편입된 경우에는 편입일까지 발생한 소득만 감면됩니다(현행 제67조④ 단서).</p>

<h2>3. 이월과세, 이렇게 흘러갑니다 (2027년 이후)</h2>
<div class="tbl"><table>
<tr><th>시점</th><th>세금</th></tr>
<tr><td>① 어업인이 토지·건물을 법인에 현물출자</td><td>양도소득세 <b>과세하지 않음</b>(이월과세 신청)</td></tr>
<tr><td>② 3년 안에 출자지분 50% 이상 처분</td><td>어업인이 이월과세액 + 이자상당액을 양도소득세로 납부</td></tr>
<tr><td>③ 법인이 나중에 그 토지·건물을 양도</td><td>현물출자일이 속하는 과세기간에 다른 양도자산이 없다고 보고 계산한 <b>양도소득 산출세액 상당액</b>을 법인이 <b>법인세로 납부</b></td></tr>
</table></div>
<p>감면은 세금이 없어지는 것이고, 이월과세는 <b>세금을 나중으로 미루는 것</b>입니다. 법인이 오래 보유하면 부담이 미뤄지지만, 법인이 팔 때는 그 세금을 법인이 떠안게 됩니다.</p>

<h2>4. 이렇게 점검하세요</h2>
<ul class="check">
<li>☐ 올해 안에 현물출자를 마치실 계획이라면, 현물출자 <b>날짜</b>(양도 시기)가 2026년 12월 31일 이전인지 미리 확인하세요.</li>
<li>☐ 4년 이상 <b>직접 사용</b>, 거주 요건을 증명할 자료(어업 면허·허가, 주민등록 등)를 준비하세요.</li>
<li>☐ 출자 후 <b>3년</b> 안에 지분을 처분할 계획이 있는지 확인하세요.</li>
<li>☐ 영어조합법인 법인세 면제·조합원 배당소득 비과세는 2027년부터 기한 없이 계속됩니다(개정 제67조①②). 농업 쪽 개정은 <a href="/column/382-farmland-in-kind-contribution-farming-corporation-carryover.html">칼럼 382</a>·<a href="/column/383-farm-fishery-tax-relief-permanent-2027.html">칼럼 383</a>을 참고하세요.</li>
</ul>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>토지·건물 등기부등본, 취득 계약서</td><td>취득가액·보유기간</td></tr>
<tr><td>양식업 면허·허가, 어업경영체 등록 자료</td><td>어업인·직접 사용 요건</td></tr>
<tr><td>주민등록초본</td><td>거주 요건</td></tr>
<tr><td>법인 정관·농어업경영체 등록확인서</td><td>받는 법인 요건</td></tr>
<tr><td>현물출자 계약서(초안)</td><td>현물출자 날짜·가액</td></tr>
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
<div class="cv-txt"><div class="kick">양식장을 어업법인에 현물출자한다면</div><div class="t">2027년부터<br>감면 → 이월과세</div><div class="series">양도세 절세 series 53편</div></div>
{FT(1, False)}</div>""",
f"""<div class="c dk bg-cream">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#a0522d">어업인의 질문</div>
<div class="bub" style="left:60px;top:240px;width:840px"><div class="who">정○○ 님</div><div class="say">육상 양식장을 내년에<br>어업회사법인으로 넘기려 해요.<br><span class="mk">양도세 감면 되나요?</span></div></div>
<div class="bub r" style="right:60px;top:690px;width:680px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">2027년부터는<br><span class="hl">이월과세</span>로 바뀌어요</div></div>
<img class="ch" src="ch/smile-thumb.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#a0522d">비교하기 →</div>
{FT(2, False)}</div>""",
f"""<div class="c bg-navy">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">현물출자 날짜에 따라</div><div class="h1" style="margin-top:8px">세금이 달라요</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#2fa36b">①</div><div class="tx">2026.12.31.까지<br><span style="color:#1f8a57">양도세 100% 감면</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">2027.1.1. 이후<br><span style="color:#1b5fa8">이월과세(나중에 과세)</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">3년 안 지분 처분 시<br><span style="color:#c0392b">세금 + 이자상당액</span></div></div>
</div>
{FT(3, True, '조특법 제67조④⑤ · 부칙 제15조')}</div>""",
f"""<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:60px;font-weight:900;line-height:1.3;letter-spacing:-2px">이월과세는<br>세금이 아예<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">없어지는 것?</span></div>
<div class="ox x" style="left:60px;top:640px"></div>
<img class="ch" src="ch/wow-none.svg" style="left:470px;top:620px;width:460px">
<div class="note" style="top:1020px">정답은 <b class="hl" style="font-weight:900">X</b>! 법인이 팔 때<br><b style="font-weight:900">법인세로 내는 것</b>이에요.</div>
{FT(4, True, '조특법 제2조①6호')}</div>""",
f"""<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">2027년 이후 현물출자라면</div><div class="h1" style="font-size:62px;margin-top:6px">이월과세 흐름</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>현물출자 때</small><b style="font-size:54px">0원</b></div><div class="op">→</div><div class="bx"><small>법인이 팔 때</small><b style="color:#e0463c;font-size:44px">법인세</b></div></div>
<div class="total" style="top:610px"><small>개인이 냈을 양도세 상당액</small><b>법인이 납부</b><span>세금을 뒤로 미루는 제도</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e">감면 종합한도<br><b style="color:#2fa36b">대상에서 빠져요</b></div>
{FT(5, True, '조특법 제2조①6호 · 제133조①')}</div>""",
f"""<div class="c bg-sunset">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:34px">현행 감면 요건</div><div class="h1" style="margin-top:8px">세 가지 확인</div></div>
<div class="rows" style="top:390px">
 <div class="row"><div class="ic" style="background:#3d8bff">①</div><div class="tx">어업인이<br><span style="color:#1b5fa8">4년 이상 직접 사용</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">②</div><div class="tx">같은·연접 시군구<br><span style="color:#1f8a57">또는 30km 이내 거주</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">육상해수양식·종자생산<br><span style="color:#c0392b">토지·건물</span></div></div>
</div>
<div class="abs" style="left:60px;right:60px;top:1060px;font-size:34px;font-weight:800;color:#fff">현물출자 날짜를 꼭 확인하세요!</div>
{FT(6, True, '조특법 시행령 제64조③④')}</div>""",
CTA('어업법인 현물출자를 계획 중이라면,', '<span class="hl">출자 시기</span> 확인!', '2026.12.25'),
]
