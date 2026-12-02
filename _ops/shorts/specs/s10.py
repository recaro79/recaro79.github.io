import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from parts import *
NAME = "s10_가족간차용이자"; KEY = 1
BASIS = "상속세 및 증여세법 제41조의4, 같은 법 시행령 제31조의4, 같은 법 시행규칙 제10조의5, 법인세법 시행규칙 제43조 · 2026.12.02 현행 법령 기준"
SCENES = [
 cover("부모님께 집값을 빌렸다면", ["이자 안 내면", "증여세 낼까?"], "증여세 절세 series 5편", "worry-magnify-sweat", bg="bg-pink", glow="#fff3a0"),
 chat("상담실에서 자주 듣는 질문", "아버지께 <span class='mk'>3억</span>을 빌렸어요.<br>가족끼리도<br>이자를 내야 하나요?", "안 내면<br><span class='hl'>이자만큼</span>이<br>증여가 돼요!", "smile-magnify", bg="bg-lilac dk", topc="#5a3fb0"),
 big("세법이 정한 적정 이자율", "연 4.6%", "기준으로 계산", [
   ("기준", "#ff5c8a", "1년 이자 차이가<br><span style='color:#e83e6f'>1천만 원 미만</span>이면 과세 X"),
   ("0%", "#ff9a3c", "약 <span style='color:#e8761e'>2억 1,700만 원</span>까지는<br>차이가 1천만 원 미만")],
   "기간을 안 정하면 1년씩<br>새로 빌린 것으로 계산해요", "wink-calc", bg="bg-orange"),
 compare("부모님께 3억 원을 빌린 경우 (가상 사례)", "무이자 vs 연 2% 이자", ("무이자 · 증여 이익", "1,380만", "#ff5c72", 84), "vs", ("연 2% · 증여 이익", "780만", "#3d8bff", 84),
   "연 2% 이자를 실제로 내면", "780만 원", "1천만 원 미만 → <span class='hl'>증여세 X</span>",
   "<b style='color:#e0463c'>꼭 확인!</b><br>차용증·이자 이체·원금 상환<br>기록이 없으면 증여로 볼 수 있어요", "worry-doc", bg="bg-sky dk"),
 ending("가족 간 돈거래, 기록이 생명이에요", "빌리기 <span class='hl'>전에</span><br>물어보세요!"),
]
