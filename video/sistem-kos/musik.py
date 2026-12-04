# Membuat musik latar 25 detik (pad dan arpeggio lembut) sebagai WAV stereo.
import sys, wave
import numpy as np

SR = 44100
DUR = 25.0
BPM = 96
beat = 60 / BPM
t = np.arange(int(SR * DUR)) / SR
mix = np.zeros_like(t)

def note(freq, start, length, amp, kind):
    i0 = int(start * SR)
    n = int(length * SR)
    if i0 >= len(mix):
        return
    n = min(n, len(mix) - i0)
    tt = np.arange(n) / SR
    wave_ = np.sin(2 * np.pi * freq * tt) + 0.35 * np.sin(2 * np.pi * 2 * freq * tt) + 0.12 * np.sin(2 * np.pi * 3 * freq * tt)
    if kind == 'pad':
        env = np.minimum(1, tt / 0.6) * np.minimum(1, (length - tt) / 0.8).clip(0, 1)
    else:
        env = np.exp(-tt * 5.5) * np.minimum(1, tt / 0.01)
    mix[i0:i0 + n] += amp * env * wave_

hz = lambda m: 440 * 2 ** ((m - 69) / 12)
# C, Am, F, G (nada MIDI), satu akor per 4 ketukan
chords = [(48, [60, 64, 67]), (45, [57, 60, 64]), (41, [53, 57, 60]), (43, [55, 59, 62])]
bar = 4 * beat
bars = int(DUR / bar) + 1
for b in range(bars):
    root, tones = chords[b % 4]
    s = b * bar
    note(hz(root - 12), s, bar + 0.2, 0.10, 'pad')
    for m in tones:
        note(hz(m), s, bar + 0.2, 0.055, 'pad')
    # arpeggio delapanan
    arp = tones + [tones[1] + 12, tones[2] + 12, tones[1] + 12, tones[0] + 12, tones[2]]
    for k in range(8):
        note(hz(arp[k % len(arp)] + 12), s + k * beat / 2, 0.7, 0.07, 'pluck')

fade_in = np.minimum(1, t / 1.0)
fade_out = np.minimum(1, (DUR - t) / 2.0)
mix = mix * fade_in * fade_out
mix = mix / (np.max(np.abs(mix)) + 1e-9) * 0.55
pcm = (mix * 32767).astype('<i2')
stereo = np.column_stack([pcm, pcm]).reshape(-1)
with wave.open(sys.argv[1], 'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(stereo.tobytes())
print('musik ok')
