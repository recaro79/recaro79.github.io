import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from parts import *
NAME = "s13_일시적2주택기한"; KEY = -5
BASIS = "소득세법 제89조, 같은 법 시행령 제154조·제155조, 같은 법 시행령 부칙(2026.9.30) 제2조 · 2026.12.02 현행 법령 기준"
SCENES = [
 cover("새 집을 먼저 샀다면", ["살던 집,", "언제까지 팔까?"], "양도세 절세 series 4편", "worry-wave-sweat", bg="bg-sunset", glow="#9fb6ff"),
 tiles("일시적 2주택 비과세", "3가지 체크!", [
   ("살던 집 산 날부터<br>지나서 새 집 취득", "1년", "", "#3d8bff", "#e2eeff"),
   ("새 집 산 날부터<br>살던 집 매도", "3년", "안에", "#18b48a", "#dcf7ee"),
   ("살던 집 자체", "2년", "보유", "#ff9f2e", "#fff0dc")],
   "· 살 때 조정대상지역이던 집은 2년 거주도 필요해요<br>· 파는 가격 12억 원 초과분은 과세돼요"),
 big("둘 다 조정대상지역이라면?", "2년", "안에 팔아야!", [
   ("대상", "#ff5c8a", "조정지역 집을 가진 채<br><span style='color:#e83e6f'>2026.8.4 이후</span> 조정지역 새 집"),
   ("적용", "#ff9a3c", "<span style='color:#e8761e'>2026.10.1 이후</span><br>살던 집을 파는 경우부터")],
   "8월 3일까지 계약금을 냈다면<br>종전대로 3년이에요", "wow-none-sweat", bg="bg-orange"),
 ox("살던 집은 비조정지역,<br>새 집만 조정대상지역<br>이라면 2년?", "X", "살던 집이 조정대상지역이<br>아니면 <span class='hl'>3년</span>이에요", "smile-magnify", bg="bg-sky dk"),
 ending("이사 계획 있으면 먼저 확인하세요", "계약 <span class='hl'>전에</span><br>물어보세요!"),
]
