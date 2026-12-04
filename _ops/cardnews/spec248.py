import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]

NUM = 248
SLUG = 'tax-audit-notice-postponement'
CAT = '세무조사·기타'
DATE = '2026-12-04'
TITLE = '세무조사 사전통지를 받으셨다면 — 조사 시작 20일 전 통지, 질병·재해 등은 연기신청, 수입 100억 원 미만은 조사기간 20일 이내, 끝나면 20일 안 결과통지, 세무사 조력 권리'
DESC = '세무공무원은 세무조사를 시작하기 20일 전에 조사 세목·기간·사유를 사전통지해야 하고(증거인멸 우려 등은 예외), 납세자는 재해, 사업의 현저한 손실, 질병·장기출장, 장부 압수 등 사유가 있으면 조사 연기를 신청할 수 있습니다. 연간 수입금액이나 양도가액이 100억 원 미만인 납세자의 조사기간은 원칙적으로 20일 이내이고, 조사를 마치면 20일 안에 결과를 설명하고 서면으로 통지해야 합니다. 국세기본법 제81조의5·제81조의7·제81조의8·제81조의12, 같은 법 시행령 제63조의7 기준. 2026-12-04 현행 법령 기준.'
OGDESC = '국세기본법 제81조의7·제81조의8·제81조의12, 시행령 제63조의7'
TAGS = ['세무조사', '사전통지', '조사연기신청', '세무조사기간', '납세자권리', '부산세무사']
ALTS = ['세무조사 사전통지 (표지)', '세무조사 사전통지 (상담 질문)', '세무조사 사전통지 (연기 사유)', '세무조사 사전통지 (O·X 퀴즈)', '세무조사 사전통지 (조사 일정)', '세무조사 사전통지 (대응 순서)', '세무조사 사전통지 (상담 안내)']

BODY = '''<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
우편함에 <b>'세무조사 사전통지서'</b>가 와 있으면 누구나 가슴이 철렁합니다. 하지만 세무조사는 법에 정해진 절차대로 진행되고, 납세자에게도 <b>연기를 신청하거나 세무사의 조력을 받을 권리</b>가 있습니다. 당황하지 않고 차분하게 준비하시는 것이 가장 중요합니다. 오늘은 통지를 받은 뒤 알아 두실 절차를 쉽게 정리해 드리겠습니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li>세무조사는 원칙적으로 <b>시작 20일 전</b>에 조사 세목·기간·사유를 <b>사전통지</b>합니다(증거인멸 우려 등은 예외).</li><li>재해, 사업의 현저한 손실·부도 우려, <b>질병·장기출장</b>, 장부 압수 등의 사유가 있으면 <b>연기신청</b>을 할 수 있습니다.</li><li>연간 수입금액(양도가액) <b>100억 원 미만</b>이면 조사기간은 원칙적으로 <b>20일 이내</b>, 조사가 끝나면 <b>20일 안에</b> 결과를 설명하고 서면으로 통지합니다.</li></ol>
<div class="small" style="margin-top:8px">(국세기본법 제81조의5·제81조의7·제81조의8·제81조의12, 시행령 제63조의7 / 2026-12-04 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"세무조사 사전통지서를 받았는데, 하필 그때 수술 일정이 잡혀 있습니다. 미룰 수 있나요?"</div>

<h2>사례로 먼저 보겠습니다</h2>
<p>부산에서 제조업을 하는 홍○○ 대표님(가칭, 연 매출 30억 원)은 12월 초 '종합소득세 세무조사 사전통지서'를 받으셨습니다. 조사 시작일은 20일 뒤인데, 바로 그 주에 수술과 입원이 예정되어 있습니다.</p>
<p class="small">※ 이해를 돕기 위해 구성한 가상 사례입니다.</p>

<h2>1. 사전통지와 연기신청</h2>
<div class="tbl"><table>
<tr><th>구분</th><th>내용</th><th>근거</th></tr>
<tr><td>사전통지</td><td>조사 시작 <b>20일 전</b>(재조사 결정에 따른 재조사는 7일 전)에 세목·기간·사유 등 통지. 증거인멸 등으로 조사 목적을 달성할 수 없는 경우는 예외</td><td>국세기본법 제81조의7제1항</td></tr>
<tr><td>연기 사유(법률)</td><td>천재지변으로 생명·신체·재산 등에 상당한 피해, 사업의 현저한 손실·부도·도산 우려</td><td>같은 조 제2항</td></tr>
<tr><td>연기 사유(시행령)</td><td>화재 등 재해로 사업상 심각한 어려움, <b>납세자·납세관리인의 질병·장기출장</b>, 장부·증거서류의 압수·영치, 이에 준하는 사유</td><td>시행령 제63조의7제1항</td></tr>
<tr><td>연기신청 방법</td><td>성명·주소, 연기받으려는 기간, 사유를 적은 <b>문서</b> 제출</td><td>시행령 제63조의7제2항</td></tr>
<tr><td>결과 통지</td><td>세무관서가 승인 여부와 연기 기간을 <b>조사 개시 전까지</b> 통지</td><td>법 제81조의7제3항</td></tr>
</table></div>
<p>연기 사유가 없어지면 연기 기간이 끝나기 전에라도 <b>5일 전에 통지</b>하고 조사를 시작할 수 있습니다(같은 조 제4항·제5항).</p>

<h2>2. 조사기간과 결과통지</h2>
<div class="tbl"><table>
<tr><th>구분</th><th>내용</th><th>근거</th></tr>
<tr><td>조사기간</td><td>조사 대상 과세기간 중 연간 수입금액(양도가액)이 가장 큰 해가 <b>100억 원 미만</b>이면 <b>20일 이내</b></td><td>법 제81조의8제2항</td></tr>
<tr><td>연장</td><td>장부 제출 지연, 거래처 확인 필요 등 사유가 있으면 승인을 받아 20일 이내씩 연장(상속·증여세 조사 등은 기간 제한 예외)</td><td>같은 조 제1항·제3항</td></tr>
<tr><td>연장·중지 통지</td><td>사유와 기간을 <b>문서로</b> 통지</td><td>같은 조 제7항</td></tr>
<tr><td>결과통지</td><td>조사를 마친 날부터 <b>20일 이내</b>(일정한 경우 40일) 조사 내용, 결정할 세액과 산출근거를 설명하고 서면 통지</td><td>법 제81조의12제1항</td></tr>
<tr><td>세무대리인 조력</td><td>변호사·공인회계사·세무사를 조사에 참여하게 하거나 의견을 진술하게 할 수 있음</td><td>법 제81조의5</td></tr>
</table></div>

<h2>3. 홍○○ 대표님 사례</h2>
<p>수술·입원은 '납세자의 <b>질병</b>'에 해당하므로, 진단서·입원 예정 확인서를 첨부해 <b>연기신청서</b>를 내시면 됩니다. 연 매출 30억 원이므로 조사기간은 원칙적으로 <b>20일 이내</b>이고, 조사가 끝나면 20일 안에 결과통지를 받게 됩니다. 결과에 이견이 있으면 통지를 받은 날부터 <b>30일 안에 과세전적부심사</b>를 청구할 수 있습니다(국세기본법 제81조의15).</p>

<h2>4. 이렇게 준비하세요</h2>
<ul class="check">
<li>☐ 사전통지서의 <b>조사 대상 세목·과세기간</b>을 확인했다.</li>
<li>☐ 연기가 필요하면 사유를 입증할 서류와 함께 <b>문서로 연기신청</b>을 했다.</li>
<li>☐ 해당 과세기간의 장부·증빙·계약서·통장 내역을 정리했다.</li>
<li>☐ 세무대리인과 함께 <b>예상 쟁점</b>을 미리 검토했다.</li>
<li>☐ 조사 기간이 연장·중지되면 <b>문서 통지</b>를 받았는지 확인했다.</li>
</ul>
<p>세무조사는 첫 대응이 중요합니다. 통지서를 받으셨다면 혼자 고민하지 마시고 편하게 상담해 주세요.</p>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>세무조사 사전통지서</td><td>세목·기간·사유</td></tr>
<tr><td>해당 과세기간 신고서·장부</td><td>예상 쟁점</td></tr>
<tr><td>연기 사유 증빙(진단서 등)</td><td>연기신청</td></tr>
<tr><td>주요 거래 계약서·통장 내역</td><td>소명 자료</td></tr>
</table></div>
''' + _CTA

BASIS = '2026.12.04 현행 법령 기준'
def HD(): return '<div class="ver">2026 Ver.</div><div class="brand"><img src="mark.png">세무법인 인성</div>'
def FT(n, basis=True, law=''): return (f'<div class="basis">{law + " · " if law else ""}{BASIS}</div>' if basis else '') + f'<div class="pg">{n} / 7</div>'

_S217 = runpy.run_path(os.path.join(_D, 'spec217.py'))

CARDS = [
# 1 표지
f'''<div class="c bg-navy">{HD()}
<div class="bokeh" style="left:90px;top:220px;width:120px;height:120px;background:#9fe0ff;opacity:.3"></div>
<div class="bokeh" style="left:860px;top:260px;width:90px;height:90px;background:#ffe3b0;opacity:.35"></div>
<div class="cv-glow"></div>
<img class="ch" src="ch/wow-doc.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">세무조사 통지서를 받으셨다면</div><div class="t">당황 말고<br>절차부터 확인!</div><div class="series">부가세·기타 series 12편</div></div>
{FT(1, False)}</div>''',
# 2 대화
f'''<div class="c dk bg-sky">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#1b5fa8">대표님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:820px"><div class="who">홍○○ 대표님</div><div class="say">조사 날짜에<br>수술이 잡혔어요,<br><span class="mk">미룰 수</span> 있나요?</div></div>
<div class="bub r" style="right:60px;top:690px;width:660px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">질병은<br><span class="hl">연기신청</span> 사유예요!</div></div>
<img class="ch" src="ch/smile-doc.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#1b5fa8">연기 사유 →</div>
{FT(2, False)}</div>''',
# 3 목록
f'''<div class="c bg-forest">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">이럴 때 미룰 수 있어요</div><div class="h1" style="margin-top:8px">연기신청 사유</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#3d8bff">①</div><div class="tx">재해 · 화재<br><span style="color:#1b5fa8">사업상 심각한 어려움</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">②</div><div class="tx">질병 · 장기출장<br><span style="color:#c0392b">조사 받기 곤란</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">③</div><div class="tx">사업 손실 · 부도 우려<br><span style="color:#1f8a57">장부 압수·영치도</span></div></div>
</div>
{FT(3, True, '국세기본법 제81조의7②, 시행령 제63조의7')}</div>''',
# 4 OX
f'''<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:62px;font-weight:900;line-height:1.3;letter-spacing:-2px">세무조사 때는<br>세무사와 함께<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">받을 수 없다?</span></div>
<div class="ox x" style="left:60px;top:600px"></div>
<img class="ch" src="ch/wink-thumb.svg" style="left:470px;top:580px;width:480px">
<div class="note" style="top:1000px">정답은 <b class="hl" style="font-weight:900">X</b>! 세무사 등이 <b style="font-weight:900">참여하거나</b><br><b style="font-weight:900">의견을 진술</b>할 수 있어요.</div>
{FT(4, True, '국세기본법 제81조의5')}</div>''',
# 5 숫자 타일
f'''<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">수입 100억 원 미만 납세자</div><div class="h1" style="font-size:62px;margin-top:6px">조사 일정</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>사전통지</small><b style="color:#16213e">20일 전</b></div><div class="op">→</div><div class="bx"><small>조사기간</small><b style="color:#2fa36b">20일 이내</b></div></div>
<div class="total" style="top:610px"><small>조사 끝난 뒤</small><b>20일 안 결과통지</b><span>이견 있으면 30일 안 과세전적부심사</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e"><b style="color:#e0463c">참고</b><br>· 사유 있으면 연장 가능<br>· 연장·중지는 문서 통지</div>
{FT(5, True, '국세기본법 제81조의8·제81조의12')}</div>''',
# 6 확인
f'''<div class="c bg-orange">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#fff3c4;font-size:34px">통지서 받은 날부터</div><div class="h1" style="margin-top:8px">대응 순서</div></div>
<div class="rows" style="top:390px">
 <div class="row"><div class="ic" style="background:#2fa36b">①</div><div class="tx">세목 · 기간<br><span style="color:#1f8a57">통지서 꼼꼼히 확인</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">필요하면<br><span style="color:#1b5fa8">문서로 연기신청</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">장부 · 증빙<br><span style="color:#c0392b">세무사와 미리 검토</span></div></div>
</div>
{FT(6, True, '국세기본법 제81조의7')}</div>''',
# 7 상담 안내
_S217['CARDS'][6].replace('공익 출연 전에', '통지서를 받으셨다면').replace('<span class="hl">기한</span> 확인!', '<span class="hl">상담</span> 먼저!').replace('2026.11.27 현행', '2026.12.04 현행'),
]
