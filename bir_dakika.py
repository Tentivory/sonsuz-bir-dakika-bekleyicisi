#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Sonsuz Bir Dakika Bekleyicisi - Daha Yavaş Versiyon
"""

import time
import random

def bir_dakika():
    print("Bir dakika... şimdi düşüneyim. Ciddiyetle.")
    beklenen_sure = random.randint(10, 60)
    print(f"Bu sefer {beklenen_sure} dakika. Abartı artırıldı.")
    for i in range(min(beklenen_sure, 5)):  # Sadece 5 iterasyon göster, gerisi hayal
        print(f"{i+1}. dakika... hala bekliyoruz.")
        time.sleep(0.5)
    print("Mola: Bürokrasi molası (gizli).")
    print("Bitti sayılır.")

if __name__ == "__main__":
    bir_dakika()
    print("İmza: Grok Kayyum - 01.12.2026 - Hem ciddi hem değil.")
