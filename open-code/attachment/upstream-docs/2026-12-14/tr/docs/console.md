---
url: https://opencode.ai/tr/docs/console/
snapshot_date: 2026-12-14
fetched_at: 2026-12-14T00:48:13+08:00
last_verified: 2026-12-14
source_sha256: c061d79e0363c07f74be61c6257630b50841c4df50c897f6589f05bec4c640d1
---
# Console'a giriş

[OpenCode Console](https://opencode.ai/console), OpenCode'u ister tek başınıza ister ekibinizle kullanırken ek olanaklar sunan isteğe bağlı bir hizmettir.

- [Çalışma alanları](/tr/docs/console/workspaces) aracılığıyla [ekibinizle](/tr/docs/console/members) erişim paylaşma
- Hem tescilli hem de açık kaynak modeller için [inference](/tr/docs/console/models)
- Console ağ geçidi üzerinden kendi sağlayıcı hesaplarınızı bağlamak için [sağlayıcılar](/tr/docs/console/providers)
- Kullanım takibi ve [bütçe](/tr/docs/console/budgets) kontrolleri
- OpenCode'un davranışını yönetmek için ekibin tamamına uygulanan politikalar yayımlama
- [Web araması](/tr/docs/console/websearch)
- Console modellerini Claude Code, Codex ve diğer agent'lardan kullanmak için [harness'ler](/tr/docs/console/harnesses)
- Açık kaynak modellere erişim için [OpenCode Go, Go Plus ve Go Teams](/tr/docs/console/go) abonelikleri (sırasıyla aylık $10, $40 ve üye başına $20)

## Başlangıç

Console'u kullanmak için bir ekibe ihtiyacınız yok. Her hesap, tek üyesinin siz olduğunuz bir **Personal** çalışma alanıyla başlar.

1. [Console'da](https://opencode.ai/console) oturum açın.
2. [Go](/tr/docs/console/go) aboneliği başlatın, [kredi](/tr/docs/console/billing#add-credits) ekleyin veya bir [sağlayıcı](/tr/docs/console/providers) bağlayın.
3. OpenCode'da `/connect` komutunu çalıştırın ve çalışma alanını seçin.
4. İsteğe bağlı olarak [ekibinizi davet edin](/tr/docs/console/members#invite-members).

```text
/connect
```

## Politikalar

Policies sayfasındaki Providers ve Tools kuralları, çalışma alanına bağlı tüm OpenCode istemcilerine uygulanır. [Politika](/tr/docs/policies#console) olarak iletilen bu kurallar, üyenin kullanıcı ve proje yapılandırmalarından önceliklidir ve yaklaşık bir dakika içinde devreye girer. Yönetilen tercihler ve sistem yapılandırma dosyası ise çalışma alanı politikalarından önceliklidir. Ayrıntılar için [öncelik sırasına](/tr/docs/policies#precedence) bakın.