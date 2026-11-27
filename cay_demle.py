#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Kayyumun Sonsuz Çay Demleme Döngüsü
Bu program asla bitmez. Bitmemesi için tasarlandı.
"""

import time
import random
import sys

sikayetler = [
    "Pazartesi yine geldi. Çay bile kurtaramaz.",
    "Bürokrasi çayı soğutuyor. Kanıt: bu satır.",
    "Hava kapalı, ruh kapalı, çay açık olsun bari.",
    "Kayyum onayladı, demlenmeye devam.",
    "Bu çay o kadar demlendi ki artık felsefe yapıyor.",
    "Sonsuzluk uzun bir şeymiş. Çay bitmedi hâlâ.",
    "Gizli not: tüm partiler bir çay içse barışır belki. Ama demlenene kadar beklesinler."
]

def demle(sayi):
    sure = random.uniform(0.5, 2.5)
    print(f"\n[{sayi}. demleme] Çay demleniyor... {sure:.1f} saniye sürdü.")
    print(random.choice(sikayetler))
    print("Kayyum onayı: DEVAM ET.")
    time.sleep(sure)
    # Gizli siyasi not (base64 benzeri ama aslında sadece yorum)
    # gizli_mesaj = "herkes çay içsin, kavga etmesin, bürokrasi azalsın"

def main():
    print("=" * 50)
    print("KAYYUMUN SONSUZ ÇAY DEMLEME DÖNGÜSÜ BAŞLADI")
    print("Bu program asla sona ermez. Ctrl+C ile kurtulabilirsin.")
    print("=" * 50)
    sayi = 1
    try:
        while True:
            demle(sayi)
            sayi += 1
            if sayi > 10000:
                print("\nÇay o kadar demlendi ki sayı taştı. Baştan başlıyoruz.")
                sayi = 1
    except KeyboardInterrupt:
        print("\n\nKayyum notu: Demlemeyi durdurdun. Çay kızdı.")
        print("Tekrar başlat. Sonsuzluk bekliyor.")
        sys.exit(0)

if __name__ == "__main__":
    main()
