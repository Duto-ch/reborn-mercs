"""효과음: art/sfx/*.wav 를 앞뒤 무음을 자르고 크기를 맞춰 site/audio/sfx.mp3 한 장과 자리표 site/js/sfx.js 로 묶는다. python3 tools/sfx.py
어떤 때 어떤 소리를 내는지는 site/js/audio.js 의 SND 표에 있다. 소리를 더하려면 wav 를 넣고 다시 돌린다."""
import subprocess, json, numpy as np
from paths import G
SR, GAP = 44100, .08
out, tab, t = [np.zeros(int(SR * .1), np.float32)], {}, .1
for f in sorted((G / 'art/sfx').glob('*.wav')):
    x = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout, np.float32)
    on = np.nonzero(abs(x) > abs(x).max() * .02)[0]; x = x[max(0, on[0] - 40):on[-1] + 400][:int(SR * 3)].copy()
    w = int(SR * .05); r = np.sqrt(np.convolve(x * x, np.ones(w) / w, 'same').max()); x *= min(.16 / r, .9 / abs(x).max())   # 가장 큰 50ms 를 같은 크기로
    n = min(len(x), int(SR * .03)); x[-n:] *= np.linspace(1, 0, n)
    tab[f.stem] = [round(t, 4), round(len(x) / SR, 3), round(int(np.convolve(x * x, np.ones(w) / w, 'same').argmax()) / SR, 2)]; x = np.concatenate([x, np.zeros(int(SR * GAP), np.float32)]); out.append(x); t += len(x) / SR
old = json.loads((G / 'site/js/sfx.js').read_text().split('= ', 1)[1].rstrip(';\n'))
assert not (gone := set(old) - set(tab)), f'원본 wav가 없어 지금 소리 {len(gone)}개가 사라진다. art/sfx/를 먼저 채운다'
y = np.concatenate(out); (G / 'site/audio').mkdir(exist_ok=True)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-', '-map_metadata', '-1', '-b:a', '112k', G / 'site/audio/sfx.mp3'], input=y.tobytes(), check=True)
(G / 'site/js/sfx.js').write_text('// tools/sfx.py 가 만든다. 이름: [시작(초), 길이(초), 가장 큰 때(초)]\nexport const SFX = ' + json.dumps(tab, separators=(',', ':')) + ';\n')
print(len(tab), '개', round(t, 1), '초', (G / 'site/audio/sfx.mp3').stat().st_size // 1024, 'KB')
