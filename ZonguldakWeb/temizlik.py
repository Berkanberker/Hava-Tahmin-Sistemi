# -*- coding: utf-8 -*-
"""
wwwroot Temizlik Aracı
30 günden eski analiz PNG dosyalarını temizler.
"""

import os
import time
from datetime import datetime

def temizle_eski_dosyalar(max_gun=30, kuru_calistir=True):
    """
    wwwroot klasöründeki eski zonguldak_analiz PNG dosyalarını temizler.
    
    Args:
        max_gun: Bu günden eski dosyalar silinir (varsayılan: 30)
        kuru_calistir: True ise sadece listeler, silmez (güvenlik için)
    """
    base_dir = os.path.dirname(os.path.abspath(__file__))
    wwwroot = os.path.join(base_dir, "wwwroot")
    
    if not os.path.exists(wwwroot):
        print("❌ wwwroot klasörü bulunamadı!")
        return
    
    simdi = time.time()
    max_saniye = max_gun * 24 * 60 * 60
    
    silinecekler = []
    korunacaklar = []
    
    for dosya in os.listdir(wwwroot):
        # Sadece zonguldak_analiz_ ile başlayan PNG dosyalarını hedefle
        if dosya.startswith("zonguldak_analiz_") and dosya.endswith(".png"):
            tam_yol = os.path.join(wwwroot, dosya)
            dosya_yasi = simdi - os.path.getmtime(tam_yol)
            
            if dosya_yasi > max_saniye:
                silinecekler.append((dosya, dosya_yasi))
            else:
                korunacaklar.append(dosya)
    
    print(f"\n📊 Temizlik Raporu")
    print(f"{'─'*50}")
    print(f"📁 Tarama: {wwwroot}")
    print(f"⏰ Eşik: {max_gun} gün")
    print(f"🔴 Silinecek: {len(silinecekler)} dosya")
    print(f"🟢 Korunacak: {len(korunacaklar)} dosya")
    
    if silinecekler:
        print(f"\n{'─'*50}")
        print("Silinecek dosyalar:")
        for dosya, yas in silinecekler[:10]:  # İlk 10'u göster
            gun = int(yas / (24 * 60 * 60))
            print(f"  🗑️ {dosya} ({gun} gün)")
        
        if len(silinecekler) > 10:
            print(f"  ... ve {len(silinecekler) - 10} dosya daha")
        
        if not kuru_calistir:
            print(f"\n⚠️ Silme işlemi başlıyor...")
            silinen = 0
            for dosya, _ in silinecekler:
                try:
                    os.remove(os.path.join(wwwroot, dosya))
                    silinen += 1
                except Exception as e:
                    print(f"  ❌ Silinemedi: {dosya} - {e}")
            print(f"✅ {silinen}/{len(silinecekler)} dosya silindi!")
        else:
            print(f"\n💡 Gerçekten silmek için: temizle_eski_dosyalar(max_gun={max_gun}, kuru_calistir=False)")
    else:
        print("\n✅ Silinecek eski dosya yok!")
    
    return silinecekler

if __name__ == "__main__":
    import sys
    
    # Komut satırından gün parametresi al
    max_gun = 30
    kuru = True
    
    if len(sys.argv) > 1:
        try:
            max_gun = int(sys.argv[1])
        except:
            pass
    
    if len(sys.argv) > 2 and sys.argv[2] == "--sil":
        kuru = False
    
    print("🧹 wwwroot Temizlik Aracı")
    print(f"Kullanım: python temizlik.py [gün] [--sil]")
    print(f"Örnek: python temizlik.py 30 --sil")
    
    temizle_eski_dosyalar(max_gun=max_gun, kuru_calistir=kuru)
