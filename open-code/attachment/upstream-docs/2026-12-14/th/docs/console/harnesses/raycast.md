---
url: https://opencode.ai/th/docs/console/harnesses/raycast/
snapshot_date: 2026-12-14
fetched_at: 2026-12-14T00:45:02+08:00
last_verified: 2026-12-14
source_sha256: 1efab7cbaabf77ce38d1ce4cc6adf7d32f98f6fd484436c6bc803af73c94b10e
---
# Raycast

ใช้โมเดลของ Console และ Go ใน Raycast AI Chat, Quick AI และ AI Commands ผ่าน
[ส่วนขยาย OpenCode](https://www.raycast.com/vimtor/opencode) โมเดลที่มาจากส่วนขยายต้องใช้
[Raycast Pro](https://www.raycast.com/pro)

## การกำหนดค่า

ส่วนขยายจะโหลดโมเดลที่เปิดใช้งานในเวิร์กสเปซของคุณ และระบบจะคิดค่าใช้งานกับเวิร์กสเปซนั้น ให้เลือกโมเดลแบบเสียค่าใช้จ่ายหรือโมเดล Go เพราะโมเดลแชตฟรีใช้ได้ใน OpenCode เท่านั้น หากเรียกจาก Raycast จะได้รับ HTTP `403`

1. ติดตั้งส่วนขยายจาก Raycast Store
2. สร้าง[คีย์ API ส่วนตัว](/th/docs/console/harnesses#get-an-api-key) แล้ววางในค่ากำหนด **API Key** ของส่วนขยาย
3. อนุญาตให้ส่วนขยายเสนอโมเดลในตัวเลือกโมเดลของ Raycast

รัน **Refresh Models** หลังจากเปิดหรือปิดโมเดลใน Console

```text
Refresh Models
```

## Go

ใช้คีย์จากเวิร์กสเปซที่มีการสมัครสมาชิก [Go](/th/docs/console/go) จากนั้นส่วนขยายจะแสดงโมเดล Go ในตัวเลือก
โมเดล

## Console MCP

เพิ่มเซิร์ฟเวอร์ [Console MCP](/th/docs/console/harnesses#console-mcp) ด้วยคำสั่ง **Install MCP Server**

| ฟิลด์      | ค่า                               |
| ---------- | --------------------------------- |
| การรับส่ง  | HTTP                              |
| URL        | `https://opencode.ai/console/mcp` |
| ประเภท OAuth | Dynamic                         |

Raycast จะขอให้คุณลงชื่อเข้าใช้ในครั้งแรกที่ใช้เซิร์ฟเวอร์