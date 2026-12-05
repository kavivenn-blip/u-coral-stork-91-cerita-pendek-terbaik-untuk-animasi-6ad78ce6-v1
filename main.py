"""Cerita Pendek Terbaik untuk Animasi AI.

Program ini menulis satu cerita pendek (662 karakter) ke /output/entry.txt.
Deterministik, tanpa jaringan, tanpa dependensi.
"""

import os

STORY = '''Dani, sembilan tahun, membangun kota dari kardus mi instan di bawah tangga. Ada balai kota, ada stasiun, ada menara dari gulungan tisu. Malam itu hujan bocor dari atap, dan kota itu runtuh sebelum Dani sempat memberinya nama. Dani tidak menangis. Ia mengambil kardus baru — dan ayahnya, yang selama ini melarangnya bermain di bawah tangga karena berantakan, duduk di sampingnya semalaman, memegang kardus itu supaya tidak goyang. "Kota yang runtuh dibangun dua kali," kata ayahnya. "Yang kedua lebih kuat." Pagi harinya kota itu berdiri lagi, kali ini dengan atap dari plastik bekas jas hujan — dan sebuah papan kecil di gerbangnya: "Kota Dani. Wali kota: Ayah."'''

OUTPUT_PATH = "/output/entry.txt"


def main():
    # Gate bounty: /output/entry.txt harus UTF-8, 1-1000 karakter, bukan
    # hanya whitespace. Validasi di sini supaya pelanggaran tertangkap
    # sebelum file ditulis, bukan di penilai.
    chars = len(STORY)
    assert 1 <= chars <= 1000, f"panjang cerita {chars} karakter, di luar 1-1000"
    assert STORY.strip(), "cerita tidak boleh hanya whitespace"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(STORY)
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
