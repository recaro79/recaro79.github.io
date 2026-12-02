# 쇼츠 엔진: python3 engine.py <spec.py>  → out/<NAME>/final.mp4
# spec.py: NAME, BASIS, SCENES = [parts.cover(...), parts.chat(...), ...]
import os, sys, subprocess, json, runpy, shutil
from playwright.sync_api import sync_playwright
from engine_css import CSS

W, H, FPS = 1080, 1920, 30
D = os.path.dirname(os.path.abspath(__file__))

def head(ver='2026 Ver.'):
    return f'<div class="ver">{ver}</div><div class="brand"><img src="mark.png"><div class="bt"><div>세무법인 인성</div><div class="bn">남기원 세무사</div></div></div>'

def page(cls, inner, start, total, ver='2026 Ver.'):
    # 2026-12-02 기원님: '걱정(worry, 인상 쓴)' 표정은 쓰지 않고 '놀람(wow)' 표정으로 대신합니다.
    inner = inner.replace("ch/worry-", "ch/wow-")
    bar = f'<div class="top"><i id="bar" style="width:{start/total*100:.2f}%"></i></div>'
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>
<div class="sc {cls}">{bar}{head(ver)}{inner}</div><script>window.T0={start};window.TT={total};</script></body></html>"""

SEEK = "(t=>{document.getAnimations().forEach(a=>a.currentTime=t*1000);document.getElementById('bar').style.width=((T0+t)/TT*100)+'%'})"

def render(spec_path, preview=False):
    S = runpy.run_path(spec_path)
    name, scenes, basis = S["NAME"], S["SCENES"], S["BASIS"]
    # 마지막 장면에 근거 문구 넣기
    dur, cls, inner, acc = scenes[-1]
    scenes[-1] = (dur, cls, inner + f'<div class="abs up" style="left:56px;right:56px;top:1615px;text-align:center;font-size:24px;font-weight:600;opacity:.75;animation-delay:1.2s">{S.get("BASIS_LABEL", "근거")}: {basis}</div>', acc)
    od = os.path.join(D, "out", name); os.makedirs(od, exist_ok=True)
    # 내레이션(선택): spec에 VO = [장면별 문장, ...] 이 있으면 AI 음성을 만들고 장면 길이를 음성에 맞춰 늘립니다.
    vo = S.get("VO"); clips = []
    if vo:
        import numpy as np, voice
        assert len(vo) == len(scenes), "VO 개수는 장면 수와 같아야 합니다"
        LEAD, TAIL = S.get("VO_LEAD", 0.35), S.get("VO_TAIL", 0.55)
        for k, txt in enumerate(vo):
            y = voice.say(txt, sid=S.get("VOICE", 6), speed=S.get("VO_SPEED", 1.15)) if txt else np.zeros(1)
            clips.append(y)
            need = LEAD + len(y) / voice.SR + TAIL if txt else 0
            if need > scenes[k][0]:
                scenes[k] = (round(need, 2),) + tuple(scenes[k][1:])
    total = sum(s[0] for s in scenes)
    starts = [sum(s[0] for s in scenes[:k]) for k in range(len(scenes))]
    parts = []
    with sync_playwright() as pw:
        b = pw.chromium.launch(executable_path="/usr/bin/google-chrome")
        pg = b.new_page(viewport={"width": W, "height": H})
        for i, (dur, cls, inner, acc) in enumerate(scenes, 1):
            p = os.path.join(D, f"_{name}_{i}.html")
            open(p, "w", encoding="utf-8").write(page(cls, inner, starts[i-1], total, S.get('VER', '2026 Ver.')))
            pg.goto("file://" + p); pg.wait_for_timeout(300)
            pg.evaluate("document.getAnimations().forEach(a=>a.pause())")
            if preview:
                pg.evaluate(f"{SEEK}({dur*0.98})")
                pg.screenshot(path=f"{od}/prev{i}.jpg", type="jpeg", quality=85)
                os.remove(p); continue
            tmp = f"{od}/scene{i}.tmp.mp4"
            ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "image2pipe", "-framerate", str(FPS), "-c:v", "mjpeg", "-i", "-",
                                   "-c:v", "libx264", "-crf", "20", "-preset", "veryfast", "-pix_fmt", "yuv420p", "-r", str(FPS), tmp], stdin=subprocess.PIPE)
            for f in range(int(round(dur * FPS))):
                pg.evaluate(f"{SEEK}({f/FPS})")
                ff.stdin.write(pg.screenshot(type="jpeg", quality=92))
            ff.stdin.close(); assert ff.wait() == 0
            os.replace(tmp, f"{od}/scene{i}.mp4"); parts.append(f"scene{i}.mp4"); os.remove(p)
        b.close()
    if preview:
        from PIL import Image
        ims = [Image.open(f"{od}/prev{i}.jpg") for i in range(1, len(scenes)+1)]
        w, h = 270, 480; sh = Image.new("RGB", (len(ims)*(w+10)+10, h+20), "#eee")
        for i, im in enumerate(ims): sh.paste(im.resize((w, h)), (10+i*(w+10), 10))
        sh.save(f"{od}/prev_sheet.jpg"); return
    open(f"{od}/list.txt", "w").write("".join(f"file '{p}'\n" for p in parts))
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", f"{od}/list.txt", "-c", "copy", f"{od}/video.mp4"], check=True)
    accents = [[i+1, t] for i, s in enumerate(scenes) for t in s[3]]
    json.dump({"total": total, "starts": starts}, open(f"{od}/timing.json", "w"))
    subprocess.run(["python3", os.path.join(D, "sound.py"), json.dumps(accents), od, str(S.get("KEY", 0))], check=True)
    audio = f"{od}/bgm.wav"
    if clips:
        import numpy as np, wave, voice
        w = wave.open(f"{od}/bgm.wav"); bgm = np.frombuffer(w.readframes(w.getnframes()), np.int16) / 32767.0; w.close()
        vtrack = np.zeros(len(bgm))
        for k, y in enumerate(clips):
            i0 = int((starts[k] + LEAD) * voice.SR); m = min(len(y), len(vtrack) - i0)
            if m > 0: vtrack[i0:i0 + m] += y[:m]
        # 목소리가 나올 때 배경음을 낮춤(덕킹)
        env = np.convolve((np.abs(vtrack) > 0.02).astype(float), np.ones(int(0.25 * voice.SR)) / int(0.25 * voice.SR), "same")
        env = np.clip(env * 3, 0, 1)
        mix = vtrack + bgm * (0.55 - 0.33 * env)
        mix = mix / np.max(np.abs(mix)) * 0.95
        w = wave.open(f"{od}/mix.wav", "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(voice.SR)
        w.writeframes((mix * 32767).astype(np.int16).tobytes()); w.close()
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", f"{od}/mix.wav", "-af", "loudnorm=I=-14:TP=-1.5:LRA=11", "-ar", "44100", f"{od}/mix_ln.wav"], check=True)
        audio = f"{od}/mix_ln.wav"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", f"{od}/video.mp4", "-i", audio, "-map", "0:v", "-map", "1:a",
                    "-c:v", "copy", "-c:a", "aac", "-b:a", "160k", "-shortest", f"{od}/final.tmp.mp4"], check=True)
    os.replace(f"{od}/final.tmp.mp4", f"{od}/final.mp4")
    print("OK", name, round(total, 1), "s")

if __name__ == "__main__":
    render(sys.argv[1], preview="--preview" in sys.argv)
