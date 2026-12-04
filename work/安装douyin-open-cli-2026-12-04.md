# 安装 douyin-open-cli 与 Skill（工单 9cceae701543）— 2026-12-04

需求（飞书原文）：官方安装指南在 https://lf-aihub.douyin.com/obj/devportal/douyin-open-cli/douyin-open-cli-installation-guide.md ，按指南装好 CLI 和 Skill，再给一张登录二维码。路由注记：装在本机 Mac（macOS Intel）；二维码发回本会话。

## 一、指南地址核查（关键坑）

| 项 | 结果 |
|---|---|
| 用户消息里的域 `lf-aihub.douyin.com` | **权威 DNS NXDOMAIN**（AliDNS 223.5.5.5 与 DoH 均 Status=3；`douyin.com`、`aihub.douyin.com` 均正常解析）→ 用户消息里的域被转述时丢了 `pic` |
| 正确域 `lf-aihub.douyinpic.com` | 多个公开来源（科技媒体报道、掘金实测文）一致指向 `https://lf-aihub.douyinpic.com/obj/developer/douyin-open-cli/...`，实测 HTTP 200 |
| 指南正文 | `{base}/douyin-open-cli-installation-guide.md`（7869 字节，2026-12-04 抓取）；macOS/Linux 一键脚本 `install.sh`（16KB），版本接口 `https://open.douyin.com/api/douyin/v1/cli/version/` |

教训：**转述/转发消息里的 URL 域名要核权威 DNS 再下"链路断了"结论**；本例 NXDOMAIN 不是网络问题，是域名本身不存在（少 `pic`），公开来源交叉比对即定位。

## 二、install.sh 审查（执行前）

- 流程：查最新版本 → 下载版本化包 `douyin-open-cli-<ver>-darwin-amd64.tar.gz` + `SHA256SUMS-<ver>` → sha256 校验 → 事务安装（staging + 失败回滚，`trap 'rm -rf'`）
- 无 sudo/eval/可疑外联；仅访问 `lf-aihub.douyinpic.com` 与 `open.douyin.com`，全部 HTTPS（`--proto '=https'` 强制）
- 目标冲突保护：Skill 目录已存在且非 installer-managed 时拒绝覆盖（`.douyin-open-cli-managed` 标记）

## 三、实际安装与验证（2026-12-04 14:24 实测）

- 环境：macOS 13.7.8，x86_64（Intel）
- 安装：`sh install.sh` → `douyin-open-cli-1.0.3-darwin-amd64`
- CLI：`~/.local/bin/douyin-open-cli`，`--version` = 1.0.3 ✅
- Skill：`~/.agents/skills/douyin-open-cli/`（SKILL.md + references/{auth,avatar,cli,comment,history,search,user,video}）✅，装后即出现在 DSH 会话技能目录
- `auth status`：`logged_in:false / credentials_missing`（全新安装预期状态，要求 22 个默认 scope）

## 四、登录二维码投递（官方 Skill 非阻塞流程）

1. `douyin-open-cli auth login --begin` → pending，`qr_image_path`=/var/folders/.../douyin-login-1940327732.png（512×512 PNG），`expires_at` 14:35（约 10 分钟有效），`retry_after_seconds:0`
2. 按 auth.md 要求先发提示文案（含 CLI 使用说明链接与「已确认」回复约定），紧接着发二维码图片：
   - 文案：post 消息 `om_x100b7e119f48044ccfcc41ae22e0118`（thread position 1）
   - 二维码：**inline image 消息** `om_x100b7e119f3cb8a8cfe4e93691556c8`（position 2）——用 `lark-cli im +messages-reply --image`（本机路径需 copy 到 cwd 用相对路径，绝对路径被拒）；比 lark-send-file 文件附件可扫性更好；发送后 mget 回读确认两条均未删 ✅
3. 待用户扫码回复「已确认」后：`douyin-open-cli auth login --complete` 串行核验（不并发轮询；pending 则按 retry_after 重试；过期则 `--begin --force` 重发新码）

## 五、Windows PC 远程安装（2026-12-04 17:40 用户指令「win系统安装一下」）

- 目标机：PC-20230915XMXX（Win10 Pro，AMD64，Tailscale SSH 免密）；共享记忆无冲突登记
- 流程：本地写 `install_douyin_win.ps1`（强制 TLS1.2 + Invoke-WebRequest 下载 + 记录 SHA256 + 跑安装器 + 验证）→ scp 推送 → ssh `powershell -ExecutionPolicy Bypass -File` 执行（E194/E202 纪律：.ps1 文件而非 stdin）
- 结果：**douyin-open-cli 1.0.6（windows/amd64）** 装至 `C:\Users\Administrator\AppData\Local\douyin-open-cli\bin\`，Skill 至 `C:\Users\Administrator\.agents\skills\douyin-open-cli`，已加用户 PATH；`--version`=1.0.6、`auth status`=credentials_missing（预期）
- install.ps1 SHA256：`5A9C8A17…6F620D`（17497 字节，douyin-setup\install-log.txt 留档）
- Windows 登录：PC 端 `auth login --begin` → QR 在 `F:\Temp\douyin-login-763185893.png`（TEMP 在 F 盘）→ scp 拉回 Mac → 17:44 发回飞书（post om_x100b7e1cf40204b8ce18355fafc987b + image om_x100b7e1cf2ea4c84ce3d7d04885b85a，17:54 前有效，mget 确认送达）
- 版本对齐：Windows 拉 到 1.0.6 时 Mac 还是 1.0.3（同日版本接口已更新）→ Mac 侧 `self update` 升至 1.0.6（updated:true，Skill 同步刷新）
- 完成后 PC 端完整链可用命令（新终端 PATH 已生效）：`douyin-open-cli auth status` / `video list` 等

## 六、进展补记（Mac 线）

- 14:35 首张码过期未扫。17:15 用户问「win系统不支持是吧」→ 已答：官方指南明确支持 Windows（PowerShell 跑 install.ps1，免管理员权限/Node；唯一差别是 Windows 暂不支持 self update 自动升级，更新需重跑 `install.ps1 -Force`），并主动提出可远程装到其 12G PC。
- 17:16 `auth login --begin --force` 重发新码（17:26 前有效），已随答复发回线程；17:26 后再次过期未扫（用户转去 Windows 安装线）。
- 投递工具坑：`+messages-reply --image` 的「uploading image:」进度行走 stdout，与 JSON 返回混在一起会破坏管道解析——先落文件再 grep message_id 判成功；Windows 的 TEMP 在 F 盘，scp 路径注意盘符。

## 七、剩余步骤

- [ ] 用户扫 **Windows 码** + 回复「已确认」→ PC 端 `auth login --complete` → `auth status` 验证 `logged_in:true`
- [ ] Windows 码过期则 PC 端重跑 `login_begin_win.ps1`（--begin 复用/重发）拉新码
- [ ] Mac 线登录仍未完成：用户回头要 Mac 登录时，用 1.0.6 重新 `--begin` 发新码（旧 pending 已过期）
