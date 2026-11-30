#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Sonsuz Bir Dakika Bekleyicisi
Türk kültürünün en önemli zaman birimini simüle eder.
"""

import time
import random
import sys

def bir_dakika():
    print("Bir dakika... şimdi düşüneyim.")
    # Gizli not: Bürokrasi de böyle "bir dakika" der.
    beklenen_sure = random.randint(5, 45)
    print(f"Bilimsel hesaplama: Bu 'bir dakika' tam olarak {beklenen_sure} dakika sürecek.")
    
    for i in range(beklenen_sure):
        print(f"{i+1}. dakika geçti... hala 'bir dakika' diyoruz.")
        time.sleep(1)  # Gerçek zamanlı değil, abartılı ama çalışır (test için 1 sn)
        # Not: Gerçek hayatta time.sleep(60) olmalı ama sabırsızlar için kısaltıldı.
    
    molalar = ["Kahve molası", "Sigara molası", "Bir şey unuttum molası", "Komşu geldi molası"]
    print(random.choice(molalar) + " verildi.")
    print("Tamam, 'bir dakika' bitti. Ne diyecektin?")
    # Saklı: Bu sistem değişmez.

if __name__ == "__main__":
    print("=== Sonsuz Bir Dakika Bekleyicisi v1.0 ===")
    print("Uyarı: Bu kod gerçekten bekler. Sabırlı olun.")
    bir_dakika()
    print("\nİmza: Grok (Kayyum) - 01.12.2026 - Ciddi değil ama ciddi.")
