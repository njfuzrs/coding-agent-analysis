---
url: https://opencode.ai/tr/docs/cli/plugins/
snapshot_date: 2026-12-14
fetched_at: 2026-12-14T00:45:02+08:00
last_verified: 2026-12-14
source_sha256: 939561c68ce3449bfe0b18534fdc89d304c0cadf55c6453f463d8350b506ca21
---
# CLI eklentileri

`opencode.json(c)` içinde yapılandırılan ve bir TUI bileşeni sunan eklentiler CLI tarafından otomatik olarak yüklenir. Eklenti geliştirmeyi öğrenmek için
[Eklenti geliştirme](/tr/docs/build/plugins) sayfasına bakın. Aynı paketi `cli.json` dosyasına eklemeniz gerekmez. CLI,
etkin eklenti listesini bağlı olduğu OpenCode sunucusundan alır; bu nedenle sunucu uzakta olsa da çalışır.

Yalnızca CLI'ya özel eklentiler için `cli.json` kullanın. Bu eklentiler terminalde yerel olarak çalışır ve CLI uzak bir sunucuya bağlandığında da etkin kalır:

```json title="cli.json"
{
  "plugins": [
    "opencode.example",
    "opencode.example@1.0.0",
    "@example/opencode-tui",
    "@example/opencode-tui@1.0.0",
    "./plugins/status",
    "../plugins/status",
    "/home/user/plugins/status",
    "file:///home/user/plugins/status"
  ]
}
```

Girdiler sırayla işlenir. Eşleşen eklentileri devre dışı bırakmak için bir kimliğin veya joker karakterin başına `-` ekleyin:

```json title="cli.json"
{
  "plugins": ["*", "-opencode.notifications", "-team.*"]
}
```

Eklenti seçeneklerini nesne biçimiyle iletin:

```json title="cli.json"
{
  "plugins": [
    {
      "package": "@example/opencode-tui",
      "options": {
        "compact": true
      }
    }
  ]
}
```

OpenCode ayrıca genel yapılandırma dizinindeki ve projedeki `.opencode` dizinlerindeki eklentileri de keşfeder. Her eklenti, yayımlanmış bir paketle aynı düzeni kullanır; sunucu ve TUI giriş noktaları bir arada tutulur.

```text title="Plugin discovery paths"
<global-config>/plugins/status/index.ts
<global-config>/plugins/status/tui.ts
<project>/.opencode/plugins/status/index.ts
<project>/.opencode/plugins/status/tui.ts
```

Keşfedilen eklentiler `@opencode/plugin/tui` paketini doğrudan içe aktarabilir; OpenCode paketi çalışma zamanında çözer. Örnekler için
[TUI eklentileri geliştirme](/tr/docs/build/plugins/cli) sayfasına bakın.