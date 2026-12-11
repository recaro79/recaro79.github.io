# 상담 안내(7번) 카드 공용 도우미: CTA(kick, big_html, date='2026.12.11')
import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_S217 = runpy.run_path(os.path.join(_D, 'spec217.py'))
def CTA(kick, big, date='2026.12.11'):
    c = _S217['CARDS'][6]
    return c.replace('공익 출연 전에', kick).replace('<span class="hl">기한</span> 확인!', big).replace('2026.11.27 현행', date + ' 현행')
