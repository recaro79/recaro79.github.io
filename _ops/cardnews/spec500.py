import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]
CTA = runpy.run_path(os.path.join(_D, 'cta.py'))['CTA']

NUM = 500
SERIES = '75'
SLUG = 'family-abroad-resident-registration-kept-nonresident-no-one-house-exemption'
CAT = '양도세'
DATE = '2027-01-01'
TITLE = '가족과 해외에 살면서 주민등록만 한국에 두셨다면 — 집을 팔 때 비거주자로 보아 1세대1주택 비과세를 받지 못할 수 있습니다(부산지법 2026년 판결)'
DESC = '1세대1주택 비과세와 장기보유특별공제 표2는 거주자에게만 적용되고, 비거주자의 국내 주택 양도에는 적용하지 않습니다(소득세법 제121조②). 부산지방법원은 가족 모두와 베트남에서 살며 한국에는 주민등록만 두고, 국내 소득을 거주자로 종합소득세 신고해 온 사람도 양도한 해 국내 체류가 0일이라면 거주자로 볼 수 없어 비과세를 적용할 수 없다고 판결했습니다(2025구합20640, 2026.4.9.). 거주자 여부는 가족·자산 등 생활관계의 객관적 사실로 판단합니다(시행령 제2조). 2027-01-01 현행 법령 기준.'
OGDESC = '소득세법 제1조의2·제89조·제121조②, 시행령 제2조·제4조, 부산지방법원 2025구합20640'
TAGS = ['양도소득세', '비거주자', '1세대1주택', '해외거주', '주민등록', '부산세무사']
ALTS = ['해외 거주와 비과세 (표지)', '주민등록만 둔 경우 문의 (상담 질문)', '주민등록 있으면 거주자 O·X 퀴즈', '거주자 판단 기준 (목록)', '핵심 숫자 (숫자 타일)', '판결 사례 (예시)', '양도세 상담 (상담 안내)']

BODY = """<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
해외 주재원이나 현지 취업으로 <b>가족 모두 외국에서 살면서</b> 한국에 주민등록은 그대로 두는 분이 많습니다. 한국 집을 팔 때 "주민등록이 있으니 거주자이고 1세대1주택 비과세가 되겠지"라고 생각하기 쉽지만, 2026년 부산지방법원은 <b>실제 생활 근거</b>를 보고 비거주자로 판단했습니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li>1세대1주택 비과세와 장기보유특별공제 표2(최대 80%)는 <b>거주자</b>에게만 적용됩니다. 비거주자에게는 적용하지 않습니다(소득세법 제121조②).</li><li>거주자는 국내에 <b>주소</b>가 있거나 <b>183일 이상 거소</b>를 둔 사람이고, 주소는 <b>가족·자산 등 생활관계의 객관적 사실</b>로 판단합니다. 주민등록만으로 정해지지 않습니다.</li><li>국내 소득을 거주자로 <b>종합소득세 신고</b>해 왔다는 사실도 거주자 인정 근거가 되지 못했습니다(부산지법 2025구합20640).</li></ol>
<div class="small" style="margin-top:8px">(소득세법 제1조의2·제121조, 시행령 제2조·제4조 / 2027-01-01 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"가족과 베트남에서 6년째 살고 있지만 주민등록은 처가에 그대로 있고, 한국 임대소득도 매년 거주자로 신고했습니다. 한국 집을 팔면 비과세 맞죠?"</div>

<h2>1. 법은 이렇게 정하고 있습니다</h2>
<div class="tbl"><table>
<tr><th>조문</th><th>내용</th></tr>
<tr><td>소득세법 제1조의2①</td><td>거주자 = 국내에 <b>주소</b>를 두거나 <b>183일 이상 거소</b>를 둔 개인, 비거주자 = 거주자가 아닌 개인</td></tr>
<tr><td>시행령 제2조①③</td><td>주소는 국내에서 <b>생계를 같이하는 가족</b>과 <b>국내 자산</b>의 유무 등 생활관계의 객관적 사실로 판정. 183일 이상 국내 거주가 필요한 직업이 있거나, 국내에 가족이 있고 직업·자산상태로 보아 183일 이상 국내 거주가 인정되면 주소가 있는 것으로 봄</td></tr>
<tr><td>시행령 제4조</td><td>거소 기간은 입국 다음 날부터 출국일까지. 1과세기간 183일 이상 또는 2과세기간에 걸쳐 계속 183일 이상이면 183일 이상 거소</td></tr>
<tr><td>소득세법 제121조②</td><td>비거주자의 국내 부동산 양도에는 <b>1세대1주택 비과세(제89조①3호)</b>와 <b>장기보유특별공제 표2</b> 등을 적용하지 않음</td></tr>
</table></div>

<h2>2. 법원은 이렇게 판단했습니다</h2>
<div class="tbl"><table>
<tr><th>판결</th><th>내용</th></tr>
<tr><td>부산지방법원 2025구합20640<br>(2026.4.9.)</td><td>2017년 가족과 함께 베트남으로 출국해 현지에서 장기간 근로, 자녀는 현지 국제학교. 가족 주민등록은 국내 장인 소유 아파트에 둠. 2018~2022년 국내 체류 <b>총 111일</b>, 양도한 2021년은 <b>0일</b> → 양도 당시 <b>거주자로 보기 어려움</b>. 국내 소득을 거주자로 종합소득세 신고·원천징수된 사실도 거주자 인정 근거가 아님(비거주자도 국내원천소득은 신고 의무). 비과세 요건은 <b>납세자가 증명</b>해야 함 → 비과세 배제 처분 적법(원고 청구 기각)</td></tr>
</table></div>

<h2>3. 이렇게 준비하세요</h2>
<div class="tbl"><table>
<tr><th>상황</th><th>검토할 점</th></tr>
<tr><td>해외 출국 직후</td><td>세대전원이 해외이주·1년 이상 해외 근무로 출국했다면 <b>출국일부터 2년 안</b>에 파는 경우 비과세 특례(<a href="/column/117-emigration-house-exemption.html">칼럼 117</a>)</td></tr>
<tr><td>출국 후 2년이 지남</td><td>비거주자로 보면 비과세·표2 불가 → <b>귀국 후</b> 거주자가 된 뒤 파는 방안 비교</td></tr>
<tr><td>거주자라고 주장하려면</td><td>국내 체류 일수, 국내 가족·직장·자산 등 <b>객관적 자료</b> 필요</td></tr>
</table></div>

<h2>4. 이런 점을 꼭 확인하세요</h2>
<ul>
<li><b>출입국사실증명</b>으로 연도별 국내 체류 일수를 먼저 확인하세요.</li>
<li>주민등록, 국내 종합소득세 신고, 건강보험 자격만으로는 거주자로 인정되기 어렵습니다.</li>
<li>조세조약상 거주자 판정 문제가 함께 걸릴 수 있으니 양도 전 상담을 권해 드립니다.</li>
</ul>

<h2>5. 챙겨 두실 것</h2>
<ul class="check">
<li>☐ 본인·가족 출입국사실증명</li>
<li>☐ 해외 재직·거주 서류</li>
<li>☐ 국내 주민등록표·자산 내역</li>
<li>☐ 출국일·귀국 예정일</li>
</ul>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>출입국사실증명</td><td>183일 판단</td></tr>
<tr><td>가족 거주 현황</td><td>주소(생활 근거)</td></tr>
<tr><td>매매 예정일</td><td>출국 후 2년 특례</td></tr>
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
<div class="cv-txt"><div class="kick">해외 살며 주민등록만 한국</div><div class="t">비과세가<br>안 될 수 있어요</div><div class="series">양도세 절세 series {SERIES}편</div></div>
{FT(1, False)}</div>""",
f"""<div class="c dk bg-mint">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#11684a">고객님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:840px"><div class="who">이○○ 님</div><div class="say">가족과 해외 거주,<br>주민등록은 한국에.<br><span class="mk">비과세 되죠?</span></div></div>
<div class="bub r" style="right:60px;top:690px;width:680px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">실제 생활 근거로<br><span class="hl">거주자를 따져요</span></div></div>
<img class="ch" src="ch/smile-thumb.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#11684a">퀴즈로 확인 →</div>
{FT(2, False)}</div>""",
f"""<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:56px;font-weight:900;line-height:1.3;letter-spacing:-2px">주민등록이 한국에<br>있으면 <span style="background:linear-gradient(transparent 60%,#fff 60%)">무조건</span><br>거주자다?</div>
<div class="ox x" style="left:60px;top:640px"></div>
<img class="ch" src="ch/wink-none.svg" style="left:470px;top:620px;width:460px">
<div class="note" style="top:1020px">정답은 <b class="hl" style="font-weight:900">X</b>! 가족·자산 등<br><b style="font-weight:900">생활관계로 판단해요</b></div>
{FT(3, True, '소득령 제2조, 부산지법 2025구합20640')}</div>""",
f"""<div class="c bg-navy">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">거주자일까?</div><div class="h1" style="margin-top:8px">이것으로 판단해요</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#3a6fd8">①</div><div class="tx">생계를 같이하는<br>가족이 어디에?</div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">②</div><div class="tx">직장·자산이<br>어디에?</div></div>
 <div class="row"><div class="ic" style="background:#e08a1e">③</div><div class="tx">국내 체류<br>183일 이상?</div></div>
</div>
{FT(4, True, '소득세법 제1조의2, 시행령 제2조·제4조')}</div>""",
f"""<div class="c bg-forest">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="font-size:34px;color:#fff3b0">비거주자가 되면</div><div class="h1" style="margin-top:8px">이만큼 달라져요</div></div>
<div class="tiles" style="top:390px">
 <div class="tile t-blue"><div class="who">1주택 비과세</div><div class="amt" style="font-size:50px">적용 X</div></div>
 <div class="tile t-green"><div class="who">장특 표2</div><div class="amt" style="font-size:50px">적용 X</div></div>
 <div class="tile t-orange"><div class="who">거소 기준</div><div class="amt">183일</div></div>
 <div class="tile t-violet"><div class="who">출국 후 특례</div><div class="amt">2년</div></div>
</div>
<div class="abs" style="left:60px;right:60px;top:1060px;font-size:32px;font-weight:800;color:#fff">증명 책임은 납세자에게 있어요</div>
{FT(5, True, '소득세법 제121조②')}</div>""",
f"""<div class="c dk bg-sky">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#1b5fa8">부산지법 2026.4.9. 판결</div><div class="h1" style="font-size:62px;margin-top:6px">국내 체류일수</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>2018~2022년</small><b style="font-size:50px">111일</b></div><div class="op">·</div><div class="bx"><small>양도한 해</small><b style="font-size:50px">0일</b></div></div>
<div class="total" style="top:610px"><small>주민등록·종소세 신고 있어도</small><b>비거주자 → 과세</b><span>2025구합20640 (청구 기각)</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e">출입국 기록부터<br><b style="color:#e0463c">확인하세요!</b></div>
{FT(6, True, '부산지방법원 2025구합20640')}</div>""",
CTA('해외에서 한국 집을 파신다면,', '<span class="hl">거주자 여부</span>부터 확인해요!', '2027.01.01').replace('2026 Ver.', '2027 Ver.'),
]
