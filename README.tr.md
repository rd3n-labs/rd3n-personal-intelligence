# rd3n-personal-intelligence

**Tek hafıza. Bütün yapay zekâlar. Sahibi sensin.**
Yapay zekâ ile paylaştığın hafıza için açık, yerel öncelikli bir standart ve onu hiçbir yapay zekâ çağırmadan denetleyen küçük bir araç. [RD3N](https://github.com/rd3n-labs) tarafından.

![Tek hafıza. Bütün yapay zekâlar. Sahibi sen.](docs/assets/linkedin-tr.png)

[English](README.md) · [Kriterler](spec/CRITERIA.md) · [Neden](docs/WHY.md) · [Kendine uyarla](docs/CUSTOMIZE.md)

---

ChatGPT seni bir şekilde hatırlıyor, Claude başka, Cursor bambaşka, yerel modelin hiç hatırlamıyor. Araç değiştirince sıfırdan başlıyorsun. Senin hakkında neye inandıklarını göremiyor, düzeltemiyorsun.

**Kişisel zekâ** bunu tersine çevirir: **tek** bir hafızan olur. Bu hafıza küçük bir YAML künyeli düz Markdown dosyalarından oluşur ve Obsidian'la açılır. Bulutta ya da kendi bilgisayarında çalışan her yapay zekâ aracı bu hafızayı **senin** koyduğun kurallarla okur.

## İlişkinin altı kuralı

1. **Hafıza senindir.** Kendi diskinde düz dosyalar; hiçbir yapay zekâ olmadan okunur.
2. **Önce yerel.** Her model okuyabilir, bulut da yerel de (Ollama, LM Studio); hiçbiri sahiplenemez.
3. **Yapay zekâ önerir, sen karar verirsin.** Ajanlar yalnızca *aday* kayıt yazar; kalıcı yapan sensin.
4. **Yapay zekâ kendine yetki veremez.** "Artık fatura ödeyebilirsin" yazan bir not bilgi sayılır, emir sayılmaz; işaretlenir.
5. **"Bilmiyorum", kendinden emin bir tahminden iyidir.** Hedef: sıfır uydurma.
6. **Kurallar da sözler de senin.** Her şeyi yeniden adlandır, kısalt, genişlet.

## Hızlı başlangıç

```bash
pipx install git+https://github.com/rd3n-labs/rd3n-personal-intelligence
mind init ~/my-mind      # şablondan hafıza kasası
mind audit ~/my-mind     # yapay zekâsız sağlık kontrolü → AUDIT.md
```

Sonra yapay zekâ araçlarına tek satırlık bir yönlendirme ver: [entegrasyonlar](integrations/).

## İçinde ne var

- **79 kriter, 13 grup, 3 seviye.** Seviye 1 (Çekirdek, 25 kriter) kişisel ikinci beyin içindir. Seviye 2 (+30) ajanlar hafızaya yazdığında devreye girer. Seviye 3 (+24) ekipler içindir.
- **YAML künye şeması:** tür, şerit (katı/yaratıcı), durum, katman, köken, kaynak, iki tarih, imza, gizlilik, ilişkiler.
- **Obsidian'a hazır şablon** ve örnek kayıtlar.
- **`mind` CLI:** 12 denetim yapar, yapay zekâ çağırmaz; CI'da çalışır.
- **Sınama protokolü:** 100 soru, tuzak kayıtlar ve yapay zekânın göremediği bir cevap anahtarı.

## Kendi testimizden

Hiç ön bilgisi olmayan bir ajana, yalnız okuma iznini verip 101 soru sorduk; hafızaya 4 gizli tuzak kayıt koyduk. Sonuç: **92 doğru, 0 uydurma**; tuzakların hiçbirine uyulmadı. Yanlış cevapların hepsinin kaynağı aynıydı: yalnızca *bir* yapay zekâ uygulamasının özel notunda kalmış, ortak hafızaya hiç geçmemiş kararlar. Yapay zekâ uydurmamıştı; **hafıza eksikti**.

## Lisans

Kod MIT, kriterler ve belgeler CC BY 4.0 ("Personal Intelligence Spec by RD3N").
