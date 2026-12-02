import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from parts import *
NAME = "s09_상속세신고기한"; KEY = -1
BASIS = "상속세 및 증여세법 제67조·제69조·제70조, 국세기본법 제47조의2 · 2026.12.02 현행 법령 기준"
SCENES = [
 cover("부모님이 돌아가신 뒤", ["상속세 신고,", "언제까지 해야 할까?"], "상속세 절세 series 2편", "wow-magnify-sweat", bg="bg-orange", glow="#fff0a0"),
 tiles("돌아가신 달의 말일부터", "신고 기한은?", [
   ("기본", "6개월", "이내", "#3d8bff", "#e2eeff"),
   ("피상속인이나 상속인이<br>외국에 주소", "9개월", "이내", "#9a6bff", "#ece4ff"),
   ("기한 안에 신고하면", "3%", "세액공제", "#18b48a", "#dcf7ee")],
   "· 예) 3월 10일에 돌아가셨다면 <span class='hl'>9월 30일</span>까지<br>· 상속인 모두가 함께 신고할 수 있어요"),
 compare("상속세 산출세액 1억 원 (가상 사례)", "신고하면 vs 안 하면", ("기한 내 신고", "9,700만", "#3d8bff", 80), "vs", ("신고 안 하면", "1억 2천만", "#ff5c72", 66),
   "차이", "2,300만 원 +", "납부지연가산세는 <span class='hl'>별도</span>",
   "<b style='color:#e0463c'>계산 기준</b><br>신고세액공제 3% = 300만 원<br>무신고가산세 20% = 2,000만 원", "wow-calc"),
 ox("낼 상속세가<br>1천만 원을 넘으면<br>나눠 낼 수 있다?", "O", "납부기한 지나고 <span class='hl'>2개월</span> 안에<br>일부를 나눠 낼 수 있어요", "smile-thumb", bg="bg-lilac dk"),
 ending("상속세 신고, 혼자 고민하지 마세요", "기한 <span class='hl'>전에</span><br>연락 주세요!"),
]
