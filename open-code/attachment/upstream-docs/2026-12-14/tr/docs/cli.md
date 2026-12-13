---
url: https://opencode.ai/tr/docs/cli/
snapshot_date: 2026-12-14
fetched_at: 2026-12-14T00:45:02+08:00
last_verified: 2026-12-14
source_sha256: f192947643d8da0d57002b5cdfe95c0eec3878f89aae6837dc57712848eb0c93
---
# CLI'ya giriş

Tam ekran terminal arayüzünü açmak için CLI'yı bir projede çalıştırın:

```bash
opencode
```

Başka bir projede çalışmak için bir dizin iletin:

```bash
opencode ~/code/my-project
```

Önerilen terminaller:

- [Ghostty](https://ghostty.org)
- [WezTerm](https://wezterm.org)
- [Alacritty](https://alacritty.org)
- [Kitty](https://sw.kovidgoyal.net/kitty/)

Truecolor desteğiyle tema renkleri aslına en yakın biçimde görünür. Bu desteği olmayan terminaller, kendi paletlerindeki
en yakın renkleri kullanır.

## Otomasyon

Etkileşimli arayüzü açmadan bir prompt göndermek için `opencode run` kullanın. Betikler, CI işleri ve model çıktısını
doğrudan terminalde isteyen diğer iş akışları için tasarlanmıştır.

```bash
opencode run "Explain this repository"
```

## Mini

Tam ekran TUI yerine OpenCode'un minimal etkileşimli arayüzünü başlatmak için `opencode mini` kullanın.

```bash
opencode mini
```

Oturum, model, agent, prompt ve yeniden oynatma seçeneklerini görmek için `opencode mini --help` çalıştırın.

## Arka plan hizmeti

Varsayılan olarak OpenCode kullanıcı hesabınız için paylaşılan tek bir arka plan sunucusu bulur veya başlatır. Yerel her
OpenCode istemcisi oturumları, yapılandırmayı, entegrasyonları, izinleri ve araç yürütmesini yöneten o sunucuya bağlanır.

Özel bir sunucuyla çalışmak için `--standalone`, belirli bir sunucu URL'sine bağlanmak için `--server` kullanın:

```bash
opencode --standalone
opencode --server http://localhost:4096
```

Paylaşılan hizmeti başlatmak yerine CLI komutları için özel sunucuları varsayılan yapmak üzere onu devre dışı bırakın:

```bash
opencode service set disabled true
opencode
```

Bu, çalışan arka plan hizmetini durdurur. `--server` yine açıkça seçilmiş bir sunucuya bağlanır; `opencode service start`
paylaşılan hizmeti yine açıkça başlatabilir. Otomatik hizmet kullanımına dönmek için `opencode service unset disabled`
çalıştırın. Eşleştirme paylaşılan hizmeti gerektirir ve hizmet devre dışıyken kullanılamaz.

Paylaşılan hizmette sorunları tanılamak için [Sorun giderme](/tr/docs/troubleshooting), sunucu endpoint'leri için [API referansı](/tr/docs/build/api)
sayfasına bakın.

## Yollar

Diğer araçlarla kullanmak üzere belirli bir yerel yolu yazdırın:

```bash
opencode debug paths db
sqlite3 "$(opencode debug paths db)"
```

İsteğe bağlı seçici `db`, `home`, `data`, `config`, `cache`, `state`, `tmp`, `bin`, `log` veya `repos` kabul eder ve yalnızca
yolu ve bir satır sonu yazdırır. Veritabanı yolu sürüm kanalına ve `OPENCODE_DB` değişkenine uyar; göreli veritabanı
geçersiz kılmaları veri dizini altında çözümlenir ve `:memory:` olduğu gibi yazdırılır. Bu komut bir sunucu başlatmaz veya
veritabanını açmaz.

Tüm yolları etiketleriyle göstermek için seçiciyi atlayın:

```bash
opencode debug paths
```

## Kaldırma

Kaldırılacak dosyaları ve kurulumu önizleyin:

```bash
opencode uninstall --dry-run
```

Kaldırmayı onaylamak için `opencode uninstall` çalıştırın. OpenCode, OpenCode sürümleri ve kanalları tarafından paylaşılan
genel önbellek dizinini kaldırmadan önce kayıtlı arka plan hizmetlerini ve kalıcı terminalleri durdurur. Oturum verileri,
yapılandırma ve durum asla kaldırılmaz.

- `--force` (`-f`) onayı atlar; etkileşimsiz kaldırma için kullanın.
- Paket yöneticisi kurulumları algılanan paket yöneticisini kullanır. Curl kurulumları, çalıştırılabilir dosyayı elle
  kaldırmak için son komutu yazdırır.