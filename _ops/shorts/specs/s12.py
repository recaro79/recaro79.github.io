import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from parts import *
NAME = "s12_동거주택상속공제"; KEY = 6
BASIS = "상속세 및 증여세법 제23조의2, 같은 법 시행령 제20조의2 · 2026.12.02 현행 법령 기준"
SCENES = [
 cover("부모님과 10년 함께 산 집", ["상속세", "6억 더 빼 준다?"], "상속세 절세 series 3편", "smile-doc", bg="bg-forest", glow="#ffe3a0"),
 chat("상담실에서 자주 듣는 질문", "어머니를 모시고<br><span class='mk'>15년</span> 같이 산 집,<br>상속세 혜택 있나요?", "요건이 맞으면<br><span class='hl'>최대 6억</span><br>더 공제돼요!", "smile-thumb"),
 tiles("동거주택 상속공제", "요건 3가지", [
   ("상속개시일부터<br>거꾸로 계속", "10년", "동거", "#3d8bff", "#e2eeff"),
   ("그 10년 동안<br>1세대", "1주택", "", "#18b48a", "#dcf7ee"),
   ("상속받는 자녀는<br>상속 당시", "무주택", "", "#ff9f2e", "#fff0dc")],
   "· 자녀가 미성년자였던 기간은 10년에서 빼요<br>· 부모님과 공동으로 1주택을 가진 경우도 돼요<br>· 주택가액(담보 채무 차감)의 100%, <span class='hl'>한도 6억 원</span>"),
 ox("따로 살다가<br>돌아가시기 1년 전<br>합쳤다면 공제?", "X", "상속개시일부터 거꾸로<br><span class='hl'>10년 이상 계속</span> 함께<br>살아야 해요", "wow-none", bg="bg-lilac dk"),
 ending("함께 산 기간, 서류로 챙겨 두세요", "미리 <span class='hl'>상담</span><br>받아 보세요!"),
]
