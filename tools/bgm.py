"""받은 곡을 이음매 없이 도는 음악으로 굽는다. python3 tools/bgm.py <이름> <곡 파일>  → site/audio/<이름>.mp3
CUT 의 구간(초)을 차례로 잇고 끝을 처음과 잇는다. 구간은 박이 울리는 순간에 맞춘다. 끝나는 소리는 다음 구간 첫 박 바로 앞 X초에서 겹친다.
앞뒤에 PAD초씩 이어지는 소리를 덧대서, mp3가 앞에 넣는 짧은 빈틈이 반복에 끼지 않는다. 찍히는 길이를 audio.js FILE_LOOP 에 [.1, .1 + 길이]로 적는다"""
import subprocess, sys
import numpy as np
SR, PAD = 48000, 9600
CUT = {  # 구간, 겹치는 길이, 크기(dB), 음색
    'field': ([(.06, 90.06)], .06, -1.4),  # 128 BPM 48마디. 첫머리 화음이 90초 뒤에 다시 나온다
    'arena': ([(21.1, 63.144), (66.645, 112.195)], .04, -1),  # 137 BPM 50마디. 조용한 도입부와 가운데 3초 빈 곳을 뺐다
    'dungeon': ([(0, 200 * 60 / 104)], .005, -1),  # 104 BPM 200박. 원래 반복 곡이라 끝의 튐만 없앤다
    # 120 BPM 54마디. 소리가 거의 250Hz 아래에만 있어 휴대폰에서 안 들리므로 저음을 덜고 가운데를 올린다
    'tower': ([(.51, 108.51)], .04, 2, 'lowshelf=f=110:g=-5,equalizer=f=450:t=o:w=2.2:g=4,'),
}
seg, X, db, *eq = CUT[sys.argv[1]]; X = round(X * SR)
x = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', sys.argv[2], '-f', 'f32le', '-ac', '2', '-ar', str(SR), '-'], capture_output=True, check=True).stdout, '<f4').reshape(-1, 2)
f = np.linspace(0, 1, X)[:, None] ** .5; out = []
for i, (a, b) in enumerate(seg):
    a, b, n = round(a * SR), round(b * SR), round(seg[(i + 1) % len(seg)][0] * SR)
    y = x[a:b].copy(); y[-X:] *= f[::-1]
    if n >= X: y[-X:] += x[n - X:n] * f  # 곡의 맨 처음이면 앞에 겹칠 소리가 없다
    out.append(y)
y = np.concatenate(out); print('반복 길이', len(y) / SR)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-', '-af', f'{"".join(eq)}volume={db}dB,alimiter=limit=.89:level=0', '-ar', '44100', '-b:a', '160k', f'site/audio/{sys.argv[1]}.mp3'], input=np.concatenate([y[-PAD:], y, y[:PAD]]).astype('<f4').tobytes(), check=True)
