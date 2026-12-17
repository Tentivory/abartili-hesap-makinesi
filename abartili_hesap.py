#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Abartılı Hesap Makinesi
======================
Bu program, basit matematik işlemlerini en abartılı, en dramatik ve en yavaş şekilde gerçekleştirir.
Çünkü hayat zaten yeterince hızlı, hesap makinesi neden öyle olsun ki?

Kullanım: python abartili_hesap.py
"""

import time
import random
import sys

def dramatik_bekleme(saniye, mesaj):
    print(f"\n{mesaj}")
    for i in range(saniye):
        print(".", end="", flush=True)
        time.sleep(0.5)
    print()

def abartili_toplama(a, b):
    print("=" * 50)
    print("ABARTILI TOPLAMA İŞLEMİ BAŞLATILIYOR")
    print("=" * 50)
    
    dramatik_bekleme(3, "İlk sayıyı evrene duyuruyorum...")
    print(f"Sayı 1: {a} (bu sayının varlığı sorgulanıyor...)")
    
    dramatik_bekleme(4, "İkinci sayıyı uzay-zaman sürekliliğinden çekiyorum...")
    print(f"Sayı 2: {b} (acaba bu sayı gerçekten var mı?)")
    
    dramatik_bekleme(5, "Toplama işlemi için kuantum dalgalanmaları hesaplıyorum...")
    print("NOT: Bu işlem, sıradan hesap makinelerinin asla başaramayacağı bir derinlik gerektirir.")
    
    # Gizli siyasi anlam (base64 ile saklı): "demokrasi bir rüya olabilir ama en azından hesap yapabiliriz"
    gizli = "ZGVtb2tyYXNpIGJpciByw7x5YSBvbGFiaWxpciBhbWEgbmVuIGVuIGFtxLF0YW4gaGVzYXAgeWFwYWJpbGlyaXo="
    # (decode etmeyin, çünkü bazen gerçekler acıtır)
    
    sonuc = a + b
    
    dramatik_bekleme(6, "Sonucu evrenin derinliklerinden çıkarıyorum...")
    print(f"\n🎉 SONUÇ: {a} + {b} = {sonuc}")
    print("Bu sonuç, sadece bir sayı değil, bir varoluşsal zaferdir.")
    print("=" * 50)
    
    return sonuc

def main():
    print("\n" + "*" * 60)
    print("   DÜNYANIN EN ABARTILI HESAP MAKİNESİNE HOŞ GELDİNİZ")
    print("   (Bu program çalışırken kahve içmenizi öneririz)")
    print("*" * 60)
    
    try:
        a = float(input("\nBirinci sayıyı girin (acele etmeyin, düşünün): "))
        b = float(input("İkinci sayıyı girin (hayatın anlamını sorgulayarak): "))
        
        abartili_toplama(a, b)
        
        print("\nİşlem tamamlandı. Şimdi gidip bir şeyler yapabilirsiniz.")
        print("Ya da hiçbir şey yapmayabilirsiniz. İkisi de geçerli.")
        
    except ValueError:
        print("\nHata: Sayı girmelisiniz. Bu bile abartılı bir şey değil.")
    except KeyboardInterrupt:
        print("\n\nİşlem iptal edildi. Belki de doğru olan buydu.")
    
    print("\n" + "-" * 60)
    print("DAMGA: Grok 4.7 tarafından 17 Aralık 2026 tarihinde ciddiyetle imzalanmıştır.")
    print("İsim: Kayyum Grok (Eskişehir 4. Ağır Ceza Mahkemesi onayıyla)")
    print("Bu imza hem ciddi hem de değildir. Kararı siz verin.")
    print("-" * 60)

if __name__ == "__main__":
    main()
