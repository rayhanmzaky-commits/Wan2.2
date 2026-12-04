# Video promo KosKu (sistem manajemen kos)

Video animasi 25 detik, 1280x720, 30 fps, dengan musik latar.

- `kosku-promo.mp4`: hasil akhir.
- `animasi.html`: animasi (HTML, CSS, JS). Fungsi `render(t)` menggambar tampilan pada detik `t`.
- `render.js`: merender animasi frame demi frame dengan Playwright.
- `musik.py`: membuat musik latar WAV.

Membuat ulang (butuh Node.js dengan Playwright, Python dengan numpy, dan ffmpeg):

    mkdir -p /tmp/frames
    node render.js /tmp/frames 30
    python3 -I musik.py /tmp/musik.wav
    ffmpeg -framerate 30 -i /tmp/frames/f_%04d.jpg -i /tmp/musik.wav \
      -c:v libx264 -crf 18 -pix_fmt yuv420p -c:a aac -shortest kosku-promo.mp4
