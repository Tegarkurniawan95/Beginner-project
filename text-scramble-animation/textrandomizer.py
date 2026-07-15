import random as rng
import string as st
import time as wakto
import os

def unscramble(text=""):
    penggunaan = 0
    while True:
        wadah = st.ascii_letters + st.digits
        if penggunaan <= 0:
            print("_\nHalo, ketik keluar untuk keluar\n_")
        else:
            print("~~Sukses... ketik keluar untuk keluar~~")
        text = str(input("Silahkan ketik: "))
        if text.lower() == "keluar":
            break
        else:
            penggunaan += 1
            for tangkap in range(len(text) + 1):
                ketangkawp = text[:tangkap]
                for frame in range(5):
                    wadah_random = ""
                    for _ in range(len(text[tangkap:])):
                        wadah_random = wadah_random + rng.choice(wadah)
                    os.system('clear' if os.name == 'posix' else 'cls')
                    print(ketangkawp + wadah_random)
                    wakto.sleep(0.05)
                continue 


if __name__ == "__main__":
    unscramble()
