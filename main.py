import time
import sys

def nyanyi_lirik(teks, speed=0.1):
    for char in teks:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(speed)
    print()

def main():
    # Daftar lirik dan jeda antar baris (dalam detik)
    lirik_hal = [
        ("Selalu aku lihat belakang punggungmu...", 0.15, 0.13),
        ("Disaat kau lihat belakang punggung pria lain.", 0.10, 1.30),
        ("Menunggu kau menoleh dan berlari ke arahku...", 0.15, 0.13),
        ("Dan memelukku ", 0.15, 1.0),
        ("Seerat-eratnya...", 0.15, 0.40),
        ("Selalu aku lihat belakang punggungmu...", 0.15, 0.13),
        ("Disaat ku lihat belakang punggung pria lain.", 0.13, 1.20),
        ("Menunggu kau menoleh dan berlari kearahku...", 0.15, 0.13),
        ("Dan memelukku", 0.10, 1.0),
        ("Seerat-eratnya.", 0.15, 1.0),
        ("♪ ♫ ♪ ♫ ♪", 0.30, 1.0)
    ]
    print("\n")
    print("===============================")
    print("            HAL - L            ")
    print("===============================\n")
    for baris, speed, jeda in lirik_hal:
        nyanyi_lirik(baris, speed)
        time.sleep(jeda)

if __name__ == "__main__":
    main()
