# 쇼츠 내레이션(AI 음성) — Supertonic 3 (sherpa-onnx, 오프라인·한국어). 기원님 본인 목소리가 아닌 AI 내레이터 음성입니다.
# 모델 받기: https://github.com/k2-fsa/sherpa-onnx/releases/download/tts-models/sherpa-onnx-supertonic-3-tts-int8-2026-05-11.tar.bz2
#   → 압축을 풀어 _ops/shorts/tts/ 아래에 둡니다(저장소에는 올리지 않음). pip install sherpa-onnx soundfile
# 화자 번호(sid): 0~4 여성, 5~9 남성. 기본 6(낮고 차분한 남성, 2026-12-03 기원님 선택).
import os, numpy as np
D = os.path.dirname(os.path.abspath(__file__))
M = os.environ.get("SHORTS_TTS_DIR", os.path.join(D, "tts", "sherpa-onnx-supertonic-3-tts-int8-2026-05-11")) + "/"
SR = 44100
_tts = None

def _load():
    global _tts
    if _tts is None:
        import sherpa_onnx
        c = sherpa_onnx.OfflineTtsSupertonicModelConfig(
            duration_predictor=M + "duration_predictor.int8.onnx", text_encoder=M + "text_encoder.int8.onnx",
            vector_estimator=M + "vector_estimator.int8.onnx", vocoder=M + "vocoder.int8.onnx",
            tts_json=M + "tts.json", unicode_indexer=M + "unicode_indexer.bin", voice_style=M + "voice.bin")
        _tts = sherpa_onnx.OfflineTts(sherpa_onnx.OfflineTtsConfig(model=sherpa_onnx.OfflineTtsModelConfig(supertonic=c, num_threads=2, provider="cpu")))
    return _tts

def say(text, sid=6, speed=1.15, steps=16):
    import sherpa_onnx
    g = sherpa_onnx.GenerationConfig(); g.sid = sid; g.num_steps = steps; g.speed = speed; g.extra["lang"] = "ko"
    a = _load().generate(text, g)
    y = np.array(a.samples, dtype=np.float64)
    if a.sample_rate != SR:
        import librosa; y = librosa.resample(y, orig_sr=a.sample_rate, target_sr=SR)
    # 앞뒤 무음 정리 후 짧은 페이드
    nz = np.where(np.abs(y) > 0.01)[0]
    if len(nz): y = y[max(0, nz[0] - 400): nz[-1] + 2000]
    f = int(0.01 * SR); y[:f] *= np.linspace(0, 1, f); y[-f:] *= np.linspace(1, 0, f)
    return y / (np.max(np.abs(y)) + 1e-9) * 0.9
