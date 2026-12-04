# 项目复盘：安装 douyin-open-cli 与 Skill（工单 9cceae701543，2026-12-04）

## 一、最终事实

- **交付物**：douyin-open-cli **v1.0.6** + 官方配套 Skill，两台机器装好并验证：
  - Mac（Intel，macOS 13.7.8）：`~/.local/bin/douyin-open-cli` + `~/.agents/skills/douyin-open-cli/`（先 1.0.3 装成，后 `self update` 对齐 1.0.6）
  - Windows PC（PC-20230915XMXX，Win10 AMD64）：`%LOCALAPPDATA%\douyin-open-cli\bin\douyin-open-cli.exe` + `%USERPROFILE%\.agents\skills\douyin-open-cli`，用户 PATH 已加；install.ps1 SHA256 留档（`5A9C8A17…6F620D`）
- **登录状态：未完成**。共发过 3 张二维码（Mac 两张、Windows 一张），全部过期未扫；两台机器 `auth status` 均为 `credentials_missing`。用户「收工」时登录链停在等待扫码，属用户主动放弃节点，非技术故障。
- **验证过的事实**（实测）：正确指南域为 `lf-aihub.douyinpic.com`（用户消息里的 `lf-aihub.douyin.com` 为 NXDOMAIN）；Windows 官方支持（install.ps1），唯一平台差异是 Windows 无 self update；同日版本接口从 1.0.3 → 1.0.6。
- **声称完成但未验证的**：无。所有"已装好"结论都有 `--version` / `auth status` / mget 送达回执支撑。

## 二、做得对的

1. **先核官方源再动手**：下载并审查 install.sh（版本接口/SHA256 校验/事务安装/无危险操作）后才执行；Windows 侧同样强制 TLS1.2 + 记录 SHA256。
2. **NXDOMAIN 不当网络故障盲试**：权威 DNS（DoH Status=3）判定域不存在 → web_search 交叉比对出正确域，没在错误域上浪费时间。
3. **跨机按既有纪律走**：共享记忆盘点 → SSH 直连 → .ps1 文件（非 stdin，E194/E202）→ 产物/回执逐步验证；Windows TEMP 在 F 盘的路径差异当场处理。
4. **送达回执闭环**：每条飞书消息 mget 回读确认，没有出现"以为发了其实没发"的重发事故（E172 预防生效）。
5. **顺手对齐双机版本**：Windows 拉到 1.0.6 后发现 Mac 还是 1.0.3，官方 `self update` 补齐，避免两机行为不一致。

## 三、犯过的错（每条附推翻证据）

1. **没先扫 LESSONS 就写 `… | tail` 管道取退出码**，`push_rc=0` 假成功（实际 push 失败"Empty reply from server"）——E95 已有该坑且我开工时未检索。*推翻证据：若 E95 判定有误（如该坑仅限安装循环场景），则本次用法不算命中；但 `PIPESTATUS` 修法在本例同样适用，命中成立。*
2. **`--image` 发送走裸管道 `json.load` 解析**，被 `uploading image:` 进度行炸掉——E172 同族坑（输出混入非 JSON 内容）。*推翻证据：E172 症状是 `_notice` 尾巴截断，与进度行前缀不完全同型；但预防方案（落文件解析）同源，算变体命中，已补进 E172。*
3. **HTTP2 framing 后只换了 HTTP/1.1 姿态、没有同时上间隔重试**，白白多等一轮。E223（前一天刚录的同类故障）开工时没检索到。*推翻证据：当时 HTTP/1.1 失败原因是"Empty reply"非"HTTP2 framing"，若属不同故障则 E223 不直接命中；后续 90s 重试成功证明更可能是同时段抖动，E223 补充了该数据点。*
4. **第一张二维码发完后没有在过期前主动跟进**（14:35 过期，2h40m 内无人扫也没提醒）。复盘看：过期后趁用户下次交互时重发是对的，但首次发送时未附"约 10 分钟有效"提示，用户错过窗口无感知。*推翻证据：若官方文案明确要求不添加额外说明，则未附时限不是错；实测 auth.md 无此禁令，本条成立。*

## 四、如果重来会怎么做

1. 开工先 `grep LESSONS`（第五节规则对"写命令"同样适用，不只对"报错"）——E95/E172/E223 三个坑本次全在册。
2. 发二维码时文案自带"约 10 分钟有效，过期我重发"，并约定用户就绪时说一声再发码，避免无效等待。
3. Windows 安装与 Mac 安装并行推进（用户问 Windows 支持时就问是否顺装 PC，可省一轮往返）。

## 五、仍未解决的

- **两台机器均未登录**：需要用户在方便时扫码；届时说一声即可，Mac 用 `auth login --begin` 重发、Windows 重跑 `login_begin_win.ps1`（登录态与安装解耦，随时可补）。
- 指南正文提到的投放渠道安装（aihsx/kaka 等）本任务不需要，未验证。
- Windows 端 `self update` 官方明确不支持——后续升级需手动重跑 install.ps1 -Force（已在工作笔记标注）。

## 六、时间与效率口径

- 各步骤耗时来自命令时间戳与消息 create_time（14:19 请求 → 14:26 首码发出 → 17:42 Windows 装好 → 17:44 Windows 码发出），仅反映操作时刻，不含等待人工扫码的间隔；无效率估算结论。

## 七、经验归位（第十节自查：下个会话换人看得到吗）

| 经验 | 载体 | 状态 |
|---|---|---|
| 域名缺字 NXDOMAIN 判定法 | LESSONS **E226**（新增） | ✅ |
| lark-cli --image 进度行混 stdout | LESSONS **E172**（补变体） | ✅ |
| GitHub 推送时段抖动：间隔重试+换姿态两手抓 | LESSONS **E223**（补实测） | ✅ |
| 双机安装位置/版本/登录补办入口 | 本复盘 + work/安装douyin-open-cli-2026-12-04.md + 共享记忆 state/LEDGER | ✅ |
| 无用户拍板级新约定 | 不需进 ~/.dsh/AGENTS.md | — |
