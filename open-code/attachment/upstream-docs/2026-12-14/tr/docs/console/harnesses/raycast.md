---
url: https://opencode.ai/tr/docs/console/harnesses/raycast/
snapshot_date: 2026-12-14
fetched_at: 2026-12-14T00:45:02+08:00
last_verified: 2026-12-14
source_sha256: 2876e031d50410f128a7469b471b6b513cb436ad8ec650c06e0c716e1892b15b
---
# Raycast

Console ve Go modellerini [OpenCode uzantısı](https://www.raycast.com/vimtor/opencode) üzerinden Raycast AI Chat,
Quick AI ve AI Commands içinde kullanın. Uzantıların sağladığı modeller
[Raycast Pro](https://www.raycast.com/pro) gerektirir.

## Yapılandırma

Uzantı, çalışma alanınızda etkin olan modelleri yükler. Kullanım ücretleri çalışma alanınıza yansıtılır. Ücretli modelleri veya Go modellerini seçin. Ücretsiz sohbet modelleri yalnızca OpenCode'da kullanılabilir. Raycast'ten bu modellere yapılan istekler HTTP `403` ile reddedilir.

1. Uzantıyı Raycast Store'dan kurun.
2. Bir [kişisel API anahtarı](/tr/docs/console/harnesses#get-an-api-key) oluşturun ve uzantının **API Key** tercihine yapıştırın.
3. Uzantının Raycast model seçicide model sağlamasına izin verin.

Console'da modelleri etkinleştirdikten veya devre dışı bıraktıktan sonra **Refresh Models** çalıştırın.

```text
Refresh Models
```

## Go

[Go](/tr/docs/console/go) aboneliği olan bir çalışma alanından alınan anahtarı kullanın. Uzantı ardından Go modellerini model
seçicide listeler.

## Console MCP

[Console MCP](/tr/docs/console/harnesses#console-mcp) sunucusunu **Install MCP Server** komutuyla ekleyin.

| Alan       | Değer                             |
| ---------- | --------------------------------- |
| Transport  | HTTP                              |
| URL        | `https://opencode.ai/console/mcp` |
| OAuth Type | Dynamic                           |

Raycast sunucuyu ilk kullandığında oturum açmanızı ister.