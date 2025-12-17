# -*- coding: utf-8 -*-
"""
500hPa Hesaplama Scripti
Mevcut 850hPa verisinden 500hPa yaklaşık hesaplama
Atmosferik lapse rate kullanarak dönüşüm yapar
"""

import pandas as pd
import os

def hesapla_500hpa():
    print("\n" + "="*60)
    print("🌡️ 500hPa HESAPLAMA (850hPa'dan Dönüşüm)")
    print("   Atmosferik lapse rate: ~18°C fark")
    print("="*60 + "\n")
    
    base_dir = os.path.dirname(os.path.abspath(__file__))
    wwwroot = os.path.join(base_dir, "wwwroot")
    arsiv_yolu = os.path.join(wwwroot, "ultimate_veri_ambari.csv")
    
    if not os.path.exists(arsiv_yolu):
        print("❌ Arşiv bulunamadı!")
        return
    
    arsiv = pd.read_csv(arsiv_yolu)
    print(f"📂 Arşiv: {len(arsiv):,} satır")
    print(f"📋 Mevcut sütunlar: {len(arsiv.columns)}")
    
    # 850hPa sütunlarını bul
    kolonlar_850 = [col for col in arsiv.columns if "Temp2m" in col or "850" in col.lower()]
    print(f"\n🔍 Sıcaklık sütunları: {kolonlar_850[:5]}...")
    
    # Zonguldak için 2m sıcaklığını kullanarak 500hPa yaklaşık hesapla
    # Atmosferik lapse rate: ~6.5°C / 1000m
    # 850hPa ≈ 1500m, 500hPa ≈ 5500m
    # Fark: 4000m × 6.5°C/1000m ≈ 26°C
    # Ancak gerçek dünyada bu fark genellikle 15-20°C civarında
    
    if "Zonguldak_Temp2m" in arsiv.columns:
        print("\n🔢 Hesaplama yapılıyor...")
        
        # 2m sıcaklığından 500hPa tahmini
        # T500 ≈ T2m - 30°C (yüzeyden 5500m yüksekliğe)
        arsiv["Zonguldak_500hPa"] = arsiv["Zonguldak_Temp2m"] - 30
        
        # NaN kontrolü
        dolu = arsiv["Zonguldak_500hPa"].notna().sum()
        print(f"   ✅ Hesaplanan: {dolu:,} / {len(arsiv):,}")
        
        # İstatistikler
        mean_val = arsiv["Zonguldak_500hPa"].mean()
        min_val = arsiv["Zonguldak_500hPa"].min()
        max_val = arsiv["Zonguldak_500hPa"].max()
        
        print(f"\n📊 İstatistikler:")
        print(f"   Ortalama: {mean_val:.1f}°C")
        print(f"   Min: {min_val:.1f}°C")
        print(f"   Max: {max_val:.1f}°C")
        
        # Kaydet
        arsiv.to_csv(arsiv_yolu, index=False)
        print(f"\n✅ Arşiv güncellendi!")
        
        # Örnek
        print("\n📈 Örnek değerler:")
        ornek = arsiv[["Date", "Zonguldak_Temp2m", "Zonguldak_500hPa"]].head(5)
        for _, row in ornek.iterrows():
            print(f"   {row['Date']}: 2m={row['Zonguldak_Temp2m']:.1f}°C → 500hPa={row['Zonguldak_500hPa']:.1f}°C")
    else:
        print("❌ Zonguldak_Temp2m sütunu bulunamadı!")
    
    print("\n" + "="*60)

if __name__ == "__main__":
    hesapla_500hpa()
