---
url: https://opencode.ai/tr/docs/console/harnesses/hermes/
snapshot_date: 2026-12-14
fetched_at: 2026-12-14T00:45:02+08:00
last_verified: 2026-12-14
source_sha256: 0934a3a1476d818385fb056c6fd8f17668ed57c80d3f551e0bc031b7e7d4fd18
---
# Hermes

[Hermes Agent](https://hermes-agent.nousresearch.com), OpenCode'un kullandıkça öde ve Go sağlayıcılarını hazır olarak sunar. Her ücretli model veya Go modeli için uygun API'yi otomatik olarak seçer. Ücretsiz sohbet modelleri yalnızca OpenCode'da kullanılabilir. Hermes'te bu modellere yapılan istekler HTTP `403` ile reddedilir.

<Callout>
  [Console CLI](/tr/docs/console/harnesses#console-cli) Hermes'i tek komutla, çalışma alanının politikaları, MCP sunucuları,
  skill'leri ve talimatları dahil kurar. `npx @opencode/console setup hermes` çalıştırın. Aşağıdaki adımlar elle
  kurulum içindir.
</Callout>

| Sağlayıcı      | Plan           | Anahtar değişkeni      |
| -------------- | -------------- | ---------------------- |
| `opencode-zen` | Kullandıkça öde | `OPENCODE_ZEN_API_KEY` |
| `opencode-go`  | Go             | `OPENCODE_GO_API_KEY`  |

## Yapılandırma

Model kurulumunu çalıştırın ve kullandıkça öde için **OpenCode Zen**, Go için **OpenCode Go** seçin.

```bash
hermes model
```

Bir [kişisel API anahtarı](/tr/docs/console/harnesses#get-an-api-key) yapıştırın, ardından bir model seçin. Hermes anahtarı
`~/.hermes/.env` dosyasına, seçimi `~/.hermes/config.yaml` dosyasına kaydeder.

```yaml title="~/.hermes/config.yaml"
model:
  provider: opencode-go
  default: kimi-k3
```

<Callout>Go her istekte bir oturum kimliği gerektirir. Hermes v0.21.6 ve üstü bunu otomatik olarak gönderir.</Callout>

## Modeller

[Console](/tr/docs/console/models#endpoints) veya [Go](/tr/docs/console/go#endpoints) tablosundaki model kimliklerini öneksiz kullanın.
Bir oturumda `/model` ile model değiştirin ya da tek bir çalıştırma için bir tane seçin.

```bash
hermes chat --provider opencode-zen --model claude-sonnet-5-5
```

## Console MCP

[Console MCP](/tr/docs/console/harnesses#console-mcp) sunucusunu OAuth ile ekleyin, ardından tarayıcıdan oturum açın.

```bash
hermes mcp add opencode-console --url https://opencode.ai/console/mcp --auth oauth
hermes mcp login opencode-console
```

Veya `~/.hermes/config.yaml` dosyasına ekleyin ve bir oturumda `/reload-mcp` çalıştırın.

```yaml title="~/.hermes/config.yaml"
mcp_servers:
  opencode-console:
    url: https://opencode.ai/console/mcp
    auth: oauth
```