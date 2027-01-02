# SEO Dashboard AI Kit

Kết nối Claude (và các AI khác) với dữ liệu SEO thật của bạn trong
[GSC Dashboard](https://tool.nguyenvietloc.com): Search Console, GA4, Google Ads, Facebook Ads,
hiện diện trên AI, content changes, backlinks. Kèm một bộ skill để **phân tích kết quả → tìm nguyên nhân và cơ hội → lên kế hoạch → triển
khai → đo lại**.

Repo này chỉ chứa phần dùng chung (cấu hình MCP + skill). Dashboard và dữ liệu vẫn nằm ở
tool.nguyenvietloc.com. Không có token hay dữ liệu nào trong repo.

## Cài nhanh

**Claude Code** (mọi project, một lần):
```
/plugin marketplace add vilo0411/seo-dashboard-ai-kit
/plugin install seo-dashboard@seo-dashboard-ai-kit
```
Sau đó chạy `/mcp` → `gsc-dashboard` → **Authenticate** → đăng nhập dashboard → chọn không gian → **Đồng ý**.

**Claude.ai** (cá nhân hoặc công ty): Settings → Connectors → Add custom connector →
`https://tool.nguyenvietloc.com/api/mcp`. Skill: tải các file `.zip` ở
[Releases](https://github.com/vilo0411/seo-dashboard-ai-kit/releases/latest) rồi upload ở
Settings → Capabilities → Skills.

**Hoặc bảo AI:** *"Cài SEO kit từ github.com/vilo0411/seo-dashboard-ai-kit theo INSTALL.md"*.
Chi tiết cho từng client có trong [INSTALL.md](INSTALL.md).

## Có gì bên trong

| | |
|---|---|
| `plugins/seo-dashboard/.mcp.json` | Kết nối MCP tới dashboard (OAuth, không cần token) |
| `plugins/seo-dashboard/skills/` | Các skill `seodash-*`: `core`, `portfolio` (nhiều website), `marketing` (mọi kênh), `diagnose`, `opportunities`, `roadmap` |
| `plugins/seo-dashboard/commands/` | Lệnh tắt Claude Code: `/seo-check`, `/marketing-check`, `/seo-why`, `/seo-wins`, `/seo-plan` |
| `tools.json`, `scripts/check-tool-names.py` | Tool, tham số và giá trị hợp lệ của MCP; CI báo lỗi nếu skill nhắc tên không tồn tại |
| `docs/SKILLS_PLAN.md` | Kế hoạch và mô tả chi tiết bộ skill |

## Cập nhật

Claude Code: `/plugin marketplace update seo-dashboard-ai-kit`. Claude.ai: tải lại zip ở bản Release mới.
Nếu AI báo thiếu công cụ, ngắt rồi kết nối lại để nạp danh sách mới.

Khi MCP đổi công cụ, lấy lại danh sách bằng một mã truy cập của dashboard:
```bash
curl -s https://tool.nguyenvietloc.com/api/v1/tools -H "Authorization: Bearer $GSC_DASHBOARD_TOKEN" \
  | python3 scripts/update-tools.py
python3 scripts/check-tool-names.py
```

## Phát hành

Deploy dashboard trước nếu skill dùng công cụ mới. Sửa skill → commit → `git tag v0.x.y && git push --tags`. GitHub Action sẽ đóng gói zip và tạo Release.
