"""받은 곡을 이음매 없이 도는 전투 음악으로 굽는다. python3 tools/fieldbgm.py <곡.wav>  → site/audio/field.mp3
곡은 128 BPM이고 첫머리 화음이 48마디(90초) 뒤에 다시 나온다. 앞뒤에 PAD초씩 이어지는 소리를 덧대서, mp3가 앞에 넣는 짧은 빈틈이 반복에 끼지 않는다(audio.js FILE_LOOP)"""
import subprocess, sys
import numpy as np
SR, L, PAD, X = 48000, 90 * 48000, 9600, 2880  # X: 끝을 첫 박 바로 앞에서 겹치는 길이(60ms)
x = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', sys.argv[1], '-f', 'f32le', '-ac', '2', '-ar', str(SR), '-'], capture_output=True, check=True).stdout, '<f4').reshape(-1, 2)
# 첫 박은 0.026초. 끝(90초)은 그 박이 울리기 직전까지 쓰고, 곡의 맨 처음과 겹친다
y = x[:L].copy(); f = np.linspace(0, 1, X)[:, None] ** .5
y[:X] = x[:X] * f + x[L:L + X] * f[::-1]
out = np.concatenate([y[-PAD:], y, y[:PAD]])
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-', '-af', 'volume=-1.4dB', '-ar', '44100', '-b:a', '160k', 'site/audio/field.mp3'], input=out.astype('<f4').tobytes(), check=True)
