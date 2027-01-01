import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]
CTA = runpy.run_path(os.path.join(_D, 'cta.py'))['CTA']

NUM = 480
SERIES = '67'
SLUG = 'business-owner-insurance-premiums-expense-or-not'
CAT = '종합소득세'
DATE = '2027-01-01'
TITLE = '사장님이 내는 보험료, 경비가 될까요? — 본인 종신·정기보험은 안 되고, 가게 화재보험·직원 단체보험·자영업자 고용·산재보험은 경비가 됩니다'
DESC = '개인사업자가 본인을 위해 가입한 보장성보험(정기보험 등)의 보험료는 사업과 관련 없는 가사 경비로 보아 필요경비에 넣지 않습니다(국세청 서면법규과-1539, 소득세법 제33조①5호, 시행령 제61조①1호). 반면 사업용 자산의 손해보험료(화재보험 등), 종업원을 위한 단체순수보장성·단체환급부보장성보험료, 자영업자가 낸 고용보험료와 중소기업 사업주가 낸 산재보험료는 필요경비입니다(소득세법 시행령 제55조①7호라목·11호의4·11호의5·12호). 2027-01-01 현행 법령 기준.'
OGDESC = '소득세법 제27조·제33조①5호, 시행령 제55조①·제61조①, 국세청 서면법규과-1539'
TAGS = ['종합소득세', '필요경비', '보험료', '개인사업자', '화재보험', '부산세무사']
ALTS = ['사장님 보험료 경비 (표지)', '보험료 경비 문의 (상담 질문)', '본인 보험도 경비 O·X 퀴즈', '경비 되는 보험 (목록)', '보험료 핵심 (숫자 타일)', '잘못 넣으면 세금 (계산 예시)', '개인사업자 경비 (상담 안내)']

BODY = """<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
종합소득세 신고 때 "제가 내는 보험료도 다 경비로 넣어 주세요"라는 말씀을 자주 듣습니다. 그런데 보험료는 <b>누구를, 무엇을 위한 보험인지</b>에 따라 경비가 되기도 하고 안 되기도 합니다. 헷갈리기 쉬운 보험료를 정리해 드립니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li>사장님 <b>본인을 위한 종신·정기·건강(보장성)보험</b> 보험료는 가사 경비로 보아 <b>경비가 되지 않습니다</b>(국세청 서면법규과-1539). 근로자처럼 연말정산 보험료 세액공제도 없습니다.</li><li><b>가게·건물·기계 등 사업용 자산의 손해보험료</b>(화재보험 등)와 <b>직원을 위한 단체보장성보험료</b>는 경비입니다(소득세법 시행령 제55조①7호라목·12호).</li><li>사장님이 낸 <b>자영업자 고용보험료</b>, 중소기업 사업주로서 낸 <b>산재보험료</b>, 본인 <b>건강보험료</b>도 경비입니다(같은 항 11호의2~11호의5).</li></ol>
<div class="small" style="margin-top:8px">(소득세법 제27조·제33조, 시행령 제55조·제61조 / 2027-01-01 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"가게 화재보험하고, 제 이름으로 든 정기보험, 직원들 단체보험이 있습니다. 모두 사업 때문에 드는 건데 다 경비로 넣어도 되죠?"</div>

<h2>1. 법은 이렇게 정하고 있습니다</h2>
<div class="tbl"><table>
<tr><th>조문</th><th>내용</th></tr>
<tr><td>소득세법 제27조</td><td>필요경비는 해당 과세기간의 총수입금액에 대응하는 비용으로서 <b>일반적으로 용인되는 통상적인 것</b></td></tr>
<tr><td>소득세법 제33조①5호, 시행령 제61조①1호</td><td><b>가사와 관련하여 지출</b>한 경비는 필요경비 불산입</td></tr>
<tr><td>시행령 제55조①7호라목</td><td><b>사업용 자산의 손해보험료</b>는 필요경비</td></tr>
<tr><td>시행령 제55조①11호~11호의5</td><td>사용자로서 부담하는 건강·고용·장기요양보험료, 사업자 본인의 건강보험료(직장·지역), <b>자영업자 고용보험료</b>, 노무제공자·<b>중소기업 사업주 산재보험료</b></td></tr>
<tr><td>시행령 제55조①12호</td><td><b>단체순수보장성보험</b> 및 단체환급부보장성보험의 보험료</td></tr>
</table></div>

<h2>2. 국세청은 이렇게 봅니다</h2>
<div class="tbl"><table>
<tr><th>해석</th><th>내용</th></tr>
<tr><td>서면법규과-1539<br>(2012.12.27.)</td><td>사업을 하는 거주자가 <b>보장성보험</b>에 가입하고 지출하는 보험료(사업자 자신의 정기보험)는 소득세법 제33조①5호 및 시행령 제61조①1호에 따라 <b>필요경비에 산입하지 않음</b></td></tr>
</table></div>

<h2>3. 한눈에 정리하면</h2>
<div class="tbl"><table>
<tr><th>보험 종류</th><th>경비 여부</th></tr>
<tr><td>사장님 본인 종신·정기·실손·암보험</td><td><b>X</b> (가사 경비)</td></tr>
<tr><td>가게·창고·기계 등 사업용 자산의 화재보험 등 손해보험</td><td><b>O</b></td></tr>
<tr><td>직원을 위한 단체보장성보험</td><td><b>O</b></td></tr>
<tr><td>직원 4대보험 중 회사 부담분</td><td><b>O</b></td></tr>
<tr><td>사장님 본인 건강보험료(지역·직장), 자영업자 고용보험료, 사업주 산재보험료</td><td><b>O</b></td></tr>
<tr><td>사장님 본인 국민연금</td><td>경비 아님 → <b>연금보험료 소득공제</b>(<a href="/column/177-owner-social-insurance-deduction.html">칼럼 177</a>)</td></tr>
</table></div>
<p class="small">※ 업무용 차량의 자동차보험료는 차량 유지비로 따로 따집니다.</p>

<h2>4. 잘못 넣으면 이렇게 됩니다 (가상 사례)</h2>
<p>사장님 본인 정기보험료 연 300만 원을 경비로 넣었다가 부인되는 경우(한계세율 24%)입니다.</p>
<div class="tbl"><table>
<tr><th>구분</th><th>금액</th></tr>
<tr><td>경비 부인액</td><td>300만 원</td></tr>
<tr><td>추가 소득세·지방소득세</td><td><b>약 79만 원</b></td></tr>
<tr><td>그 밖에</td><td>과소신고·납부지연 가산세</td></tr>
</table></div>
<p class="small">※ 가상 사례입니다. 실제 세액은 과세표준 구간에 따라 달라집니다(세율: 소득세법 제55조①).</p>

<h2>5. 챙겨 두실 것</h2>
<ul class="check">
<li>☐ 보험증권(계약자·피보험자·보험목적물 확인)</li>
<li>☐ 사업장 화재보험 등 보험료 납입 내역</li>
<li>☐ 직원 단체보험 가입자 명단</li>
<li>☐ 자영업자 고용보험·산재보험 납부 내역</li>
</ul>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>보험증권·납입증명서</td><td>보험 종류·대상(사업용 여부)</td></tr>
<tr><td>4대보험 납부 내역</td><td>사용자 부담분, 본인 부담분</td></tr>
<tr><td>장부·카드 내역</td><td>경비 처리 현황</td></tr>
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
<img class="ch" src="ch/wow-doc.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">사장님이 내는 보험료</div><div class="t">경비 되는 보험,<br>안 되는 보험</div><div class="series">종합소득세 절세 series {SERIES}편</div></div>
{FT(1, False)}</div>""",
f"""<div class="c dk bg-mint">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#11684a">사장님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:840px"><div class="who">이○○ 사장님</div><div class="say">가게 화재보험, 내 정기보험,<br>직원 단체보험…<br><span class="mk">다 경비죠?</span></div></div>
<div class="bub r" style="right:60px;top:690px;width:680px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">본인 정기보험만<br><span class="hl">경비가 안 돼요</span></div></div>
<img class="ch" src="ch/smile-thumb.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#11684a">퀴즈로 확인 →</div>
{FT(2, False)}</div>""",
f"""<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:58px;font-weight:900;line-height:1.3;letter-spacing:-2px">사장님 본인<br>종신·정기보험도<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">사업 경비</span>다?</div>
<div class="ox x" style="left:60px;top:640px"></div>
<img class="ch" src="ch/wink-none.svg" style="left:470px;top:620px;width:460px">
<div class="note" style="top:1020px">정답은 <b class="hl" style="font-weight:900">X</b>! 본인 보장성보험은<br><b style="font-weight:900">가사 경비</b>예요</div>
{FT(3, True, '서면법규과-1539')}</div>""",
f"""<div class="c bg-navy">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">이 보험은 경비 O</div><div class="h1" style="margin-top:8px">꼭 챙기세요</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#2fa36b">①</div><div class="tx">가게·기계 화재보험<br><span style="color:#1f8a57">사업용 자산 손해보험</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">직원 단체보험<br><span style="color:#1b5fa8">단체보장성보험</span></div></div>
 <div class="row"><div class="ic" style="background:#e08a1e">③</div><div class="tx">자영업자 고용·산재보험<br><span style="color:#b36b12">본인 건강보험료도 O</span></div></div>
</div>
{FT(4, True, '소득세법 시행령 제55조①')}</div>""",
f"""<div class="c bg-forest">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="font-size:34px;color:#fff3b0">보험료 경비 정리</div><div class="h1" style="margin-top:8px">O · X 한눈에</div></div>
<div class="tiles" style="top:390px">
 <div class="tile t-blue"><div class="who">화재보험</div><div class="amt" style="font-size:50px">O</div></div>
 <div class="tile t-green"><div class="who">직원 단체보험</div><div class="amt" style="font-size:50px">O</div></div>
 <div class="tile t-orange"><div class="who">본인 정기보험</div><div class="amt" style="font-size:50px">X</div></div>
 <div class="tile t-violet"><div class="who">본인 국민연금</div><div class="amt" style="font-size:50px">소득공제</div></div>
</div>
<div class="abs" style="left:60px;right:60px;top:1060px;font-size:32px;font-weight:800;color:#fff">보험증권의 '보험 목적물'을 확인하세요</div>
{FT(5, True, '소득세법 제33조①5호, 시행령 제61조①')}</div>""",
f"""<div class="c dk bg-sky">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#1b5fa8">본인 정기보험 300만 원 (가상)</div><div class="h1" style="font-size:62px;margin-top:6px">잘못 넣으면?</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>경비 부인</small><b style="font-size:50px">300만</b></div><div class="op">×</div><div class="bx"><small>세율</small><b style="font-size:54px">26.4%</b></div></div>
<div class="total" style="top:610px"><small>추가로 내는 세금</small><b>약 79만 원</b><span>지방소득세 포함 · 가산세 별도</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e">보험은<br><b style="color:#e0463c">사업용·개인용 나눠 관리!</b></div>
{FT(6, True, '소득세법 제55조①')}</div>""",
CTA('보험료를 경비로 넣으신다면,', '<span class="hl">보험 종류</span>부터 확인해요!', '2027.01.01').replace('2026 Ver.', '2027 Ver.'),
]
