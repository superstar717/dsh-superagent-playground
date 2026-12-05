# 调研：抖音官方 CLI（douyin-open-cli）用途与应用场景 — 2026-12-05

工单：842beaffe511（飞书原话「调研一下这个工具能用做什么 有哪些应用场景」；路由注记：结合已装 CLI 能力清单与官方文档，给可落地场景）。

**验收标准（开工时定）**：①交付物=本报告 + PR；②命令面以本机当日实测 `--help`/`auth status`/官方 Skill 为准，媒体报道只作时间线旁证；③场景分档标注证据等级（本机实测 / 官方文档 / 媒体实测 / 装机留档）；④边界=纯调研，两台机器均未登录，业务命令未实弹验证，如实标注。

---

## 一、一句话结论

`douyin-open-cli` 是抖音开放平台 2026-12-03 刚上线的**官方命令行工具**：用户扫码授权后，AI Agent（本机 DSH、Codex、豆包等均可）通过它以官方接口读写抖音账号——设计目的就是给 AI Agent 当「操作抖音的遥控器」。**但能力面正处在逐日变动的实验期**：媒体上线日实测还有 9 组 37 命令（投稿/评论/搜索/分身/历史），本日（12-05）最新版 1.0.12 已收缩到 **4 组 8 个子命令**（只剩查自己作品数据、取作品文本、查收藏 + 登录/升级）。所以「能做什么」分两档看：**查询类三场景当前就能落地**（前提是扫码登录）；投稿/评论/搜索/分身等完整能力曾开放、现随版本收缩，需盯版本接口回归，不能当现状承诺。

## 二、工具定位与官方口径

| 维度 | 口径 | 来源 |
|---|---|---|
| 上线 | 2026-12-03 官方宣布，一次开放 **抖音 CLI、AI 分身 CLI、兴趣卡 CLI** 三项 | IT之家/驱动中国报道（12-03/04） |
| 定位 | 把账号接入 AI Agent，自然语言完成作品分析、投稿、评论互动；命令全 JSON 返回，面向大模型编排 | 官方安装指南 + 官方论坛帖 |
| 账号类型 | **仅个人号，暂不支持企业号** | IT之家（12-04） |
| 登录 | 抖音 App 扫码 OAuth，**单次登录有效期 1 天**，过期 Agent 重新发起；一次申请全部默认 scope | 官方安装指南 |
| 平台 | macOS/Linux/Windows（Intel/AMD/ARM64），预编译单二进制，免 Node/管理员，**免费** | 官方安装指南 |
| 更新 | 每 24h 自动检测版本；macOS/Linux 支持 `self update`，Windows 需重跑 install.ps1 | 官方安装指南 |
| 性质 | **实验性**：「能否访问由服务端渠道、应用权限和用户授权决定」（Skill 原话）；写操作须显式 `--yes` 且用户先确认，`--dry-run` 仅本地预演不触网 | 官方 Skill + 掘金实测 |
| 安装 | 一键指南（写给 AI 看）：`https://lf-aihub.douyinpic.com/obj/developer/douyin-open-cli/douyin-open-cli-installation-guide.md`；版本接口 `https://open.douyin.com/api/douyin/v1/cli/version/` | 本机实测 |

## 三、本机现状（2026-12-05 实测）

- **Mac（Intel）**：`~/.local/bin/douyin-open-cli`，今日已 `self update` 1.0.6 → **1.0.12**；官方 Skill 同步刷新（`~/.agents/skills/douyin-open-cli/`，目录已从 8 个参考文件缩到 4 个）。
- **Windows PC（PC-20230915XMXX）**：1.0.6 已装（`%LOCALAPPDATA%\douyin-open-cli\bin\`，PATH 已加）；Windows 无 self update，升级需重跑 install.ps1 `-Force`。
- **登录状态：两台机器均 `logged_in:false / credentials_missing`**（12-04 发过 3 张码全部过期未扫）。**登录是所有业务场景的第一步**，登录态与安装解耦，随时可补（Mac：`auth login --begin` 发新码，扫码后 `--complete`）。
- 1.0.12 登录只申请 **3 个 scope**：`user_info`、`user.video.engagement.records`、`user.video.list.info`（12-04 装机时是 22 个）。

## 四、关键发现：能力面两天内大幅收缩（本机实测）

| 时点 | 版本 | 命令面 | 默认 scope | 证据 |
|---|---|---|---|---|
| 12-03 上线日（媒体实测） | ~1.0.8 | **9 组 37 命令**：auth/video/search/comment/user/history/avatar/high-code-avatar/self，含投稿、评论、V3搜索、观看历史、AI 分身 | 22 | 七牛/腾讯云转载实测文、IT之家 |
| 12-04 本机装机 | 1.0.3→1.0.6 | **10 组 46 子命令**（同上 + `avatar voice`×4 等），Skill 带 8 个参考文档 | 22 | 工单 9cceae701543 安装留档 + 装机时 Skill |
| **12-05 本日** | **1.0.12** | **4 组 8 子命令**：`auth{login,logout,status}`、`video{list,text,parse}`、`user{favorites}`、`self{update}` | **3** | 本机 `--help` + `auth status` + 刷新后 SKILL.md |

即：**search、comment、history、avatar、high-code-avatar、video upload/publish、user likes/following/follower-count/mutuals 已从当前最新版的命令面撤下**。这不是网络问题，是官方主动收缩（与上线次日实测「`video upload` 报 28001056 接口已下线」的公开记录方向一致——写接口在逐个下线/收紧）。旧版本化包仍在发行 CDN（1.0.6/1.0.8/1.0.12 darwin-amd64 实测 HTTP 200）可手动装，但服务端是否仍受理对应接口没有保证，不建议押注旧版。

**推论：任何基于本工具的自动化方案，命令面必须以当日 `--help` 为准，别照搬媒体/旧版清单**（本报告第五节 B 档场景即属此类）。

## 五、应用场景（分两档，标注证据等级）

### A 档：当前版本（1.0.12）登录后即可落地——查询类三场景

| # | 场景 | 用什么 | 说明与对接点 |
|---|---|---|---|
| A1 | **个人作品数据复盘与创作指导**（官方示例场景） | `video list`（分页拉自己作品+互动数据）→ 交 Agent 归纳内容风格、表现规律、下一步创作建议 | 一句话发本机 DSH 即可跑；官方论坛帖原话场景 |
| A2 | **作品文稿/文案提取入库** | `video text` / `video parse`（官方文本接口，同口径） | 比 ASR 更准且零算力；正好补本机知识库管线的「自己账号」侧——dysub 管别人（下载+SenseVoice 转写），open-cli 管自己（官方文本直出）；提回的文稿可走既有 para 入库链 |
| A3 | **收藏清单资产化** | `user favorites` | 把收藏过的作品列表定期拉快照，作个人兴趣/素材库索引入知识库 |

A 档共 3 个 scope、零写操作、无风控压力，登录当天即可全跑通。

### B 档：曾开放、当前版本已收缩——按官方公告与装机留档，等回归再落地

| # | 场景 | 原命令（1.0.6 时点） | 现状与注意 |
|---|---|---|---|
| B1 | **命令行投稿流水线**（与本机剪辑谱/口播视频链对接：剪完 → upload → 封面 → publish） | `video upload` / `upload-image` / `publish` | 已从 1.0.12 撤下；且上线次日就有「upload 报 28001056 已下线」公开实测——投稿通道最先收紧；回归前发布仍走人工/创作中心 |
| B2 | **评论区半自动运营**（监控+拟回复+人工确认代发；他人公开视频评论也可读） | `comment list` / `reply-list` / `create` / `reply` | 已撤下；uisdc 实测「翻任何人公开视频的评论、带精确时间」当时可用 |
| B3 | **站内搜索选题/竞品监测**（搜同行爆款 → `video text` 扒文案 → 归纳选题库） | `search all/video/image-text/users/vision` | 已撤下；掘金实测的主场景「一句话搜同行爆款、扒文案」即此；这是恢复后价值最大的一档 |
| B4 | **个人数据资产化**（观看/直播/评论/搜索历史、喜欢/关注/粉丝/互关 → 长期快照） | `history video/live/comment/search`、`user likes/following/follower-count/mutuals` | 已撤下；涉及个人数据面最大，回归时间最不确定 |
| B5 | **AI 分身两路线**（官方托管：建分身/人设/音色/私聊-评论-AI聊天场景开关；自建 Agent：取模板或已发布代码包二开、传 ZIP、发布部署——可把本机 agent 代码挂进抖音分身） | `avatar *`（12 子命令）、`high-code-avatar *`（4 子命令） | 已撤下；官方上线公告主推能力之一（「AI 分身 CLI」）；分身场景（私聊/评论/AI聊天）是账号运营自动化的大头，值得盯回归 |

**盯回归的机制**：每天 `douyin-open-cli self update --check`（或看版本接口 `latest_version` 变化）+ 更新后 `--help` 对比命令面；B 档任一命令组重新出现即可按上表直接落地。

## 六、前置条件、限制与风险

1. **扫码登录是硬门槛**：本机两台机器都没登录过，所有业务命令当前都跑不了；登录态 1 天过期，日常使用要接受「每天扫一次码」的节奏（Agent 会自动重新发码）。
2. **仅个人号**；企业号不可用。
3. **实验性 + 服务端可控**：渠道/权限/授权决定可用性，接口可随时收缩（本次两天 46→8 就是实证）；依赖它的流程要按「可能随时失效」设计。
4. **写操作纪律**：任何写命令须用户确认方案后加 `--yes` 才执行；`--dry-run` 只做本地预演不触网；超时/未知结果先查实际状态不自动重发。
5. **隐私面**：授权可读浏览记录、搜索历史、关注列表、互动记录等个人数据；登录凭据含未加密 token，不外传、不入日志。
6. **与 dysub 的关系（互补不重复）**：dysub 走登录态浏览器抓网页+ASR，管「别人的公开内容」（已受风控约束，E103/E191 一套反风控纪律）；douyin-open-cli 走官方授权接口，管「自己账号 + 官方文本」——合规、稳、无反爬压力，但能力面由官方说了算。**能用官方通道的用官方通道**，dysub 继续兜住官方没开放的部分。

## 七、推荐落地顺序

1. **先登录**（Mac 说一声即发码；Windows 同理）——一切场景的前置。
2. **当天跑 A 档三场景**（作品复盘 → 文稿入库 → 收藏导出）：零风险、纯查询，验证链路。
3. **同时挂 B 档回归监视**：`self update --check` + 命令面 diff，投稿/评论/搜索/分身任一恢复即接入对应管线（投稿 ↔ 剪辑谱成片、评论 ↔ 账号运营、分身 ↔ DSH agent 技术栈）。
4. Windows PC 登录后可跑同一链路作双机备份（注意 Windows 需手动重跑 install.ps1 升级）。

## 附录：1.0.12 全部子命令速查（2026-12-05 逐个 `--help` 核对，答复飞书追问用）

| 命令 | 干什么 | 关键参数/输出 |
|---|---|---|
| `auth login` | 抖音 App 扫码登录；发二维码并完成授权 | `--begin` 非阻塞发起（返回二维码 PNG 路径，约 10 分钟有效）/ `--complete` 扫码后核验完成 / `--force` 重新授权；登录态 1 天有效，一次申请全部默认 scope（现版本=3 个） |
| `auth status` | 查登录状态：是否登录、有效期、是否需要重新授权、缺失 scope 清单 | 无 |
| `auth logout` | 退出并删除本地登录态 | 无 |
| `video list` | 查询**自己**已发布的作品列表：标题/作品 ID/发布时间/互动数据等 | `--count` 1–30（默认 20）、`--min-time/--max-time` 时间窗毫秒、`--type` 媒体类型过滤；翻页靠传完整 OpenAPI 参数（`--data`），不自动补齐 |
| `video text` | 取指定作品的文案/文稿文本（官方文本，比 ASR 准且零算力） | `--video-id`（正整数，作品 ID 从 `video list` 拿）；仅自己的作品——现版本无公开/他人作品查询入口 |
| `video parse` | 同 `video text`（同接口别名） | 同上 |
| `user favorites` | 查询**自己**收藏过的作品列表 | `--count`（默认 20）、`--min-time/--max-time` 时间窗 |
| `self update` | 检查并升级 CLI 与配套 Skill（官方版本接口每 24h 也会自动检测） | `--check` 只查不装；Windows 无此命令，需重跑 install.ps1 |

另有内建 `help [命令路径]` 逐层看帮助，不算业务子命令。8 个命令组合出的可落地场景见第五节 A 档；超出这 8 个的能力（投稿/评论/搜索/历史/分身）当前版本均已撤下，见 B 档。

**别人账号的文案能否提取（2026-12-05 追问核查）**：`video text` 底层接口为 `POST /dy_open_api/v1/search/video/high_quality_text/`（官方 Skill 生成参数注明），只收一个 `item_id`，文档未写「仅限自己作品」（对比 `video list` 明确标注「查询自己的作品」）；且文档提示「视频搜索结果已包含 high_quality_text 时直接用」——即该端点是（已撤下的）搜索的配套取文案接口，设计上对查询到的任意作品开放。上线初版媒体实测「搜同行爆款、扒文案」正是此链路（search 找别人的视频 → text 取文案）。**当前限制**：1.0.12 已撤 search，官方通道内无获取他人视频 ID 的入口，ID 需从分享链接等外部来源取得；他人视频是否仍被服务端受理属未验证项（文档载明作品不可用时返回 `item_id not available`），登录后拿一条他人视频 ID 实测一次即可确认。兜底：本机 dysub 管线（下载公开视频 → SenseVoice 转写）不依赖官方接口，随时可提取他人公开视频文案。

## 八、来源清单

- 官方安装指南（本机抓取 7869 字节，2026-12-05 复核）：`https://lf-aihub.douyinpic.com/obj/developer/douyin-open-cli/douyin-open-cli-installation-guide.md`
- 官方版本接口（本日实测 `latest_version: 1.0.12`）：`https://open.douyin.com/api/douyin/v1/cli/version/`
- 本机实测：`--version`/`--help`/`auth status`/`self update`（1.0.6→1.0.12）、刷新后 SKILL.md；装机留档工单 9cceae701543（work/安装douyin-open-cli-2026-12-04.md、work/项目复盘-douyin-open-cli-2026-12-04.md）
- 报道与实测（外部，未逐一复核细节）：[IT之家：抖音官方推出 CLI（仅个人号）](https://tech.ifeng.com/c/8yaR6WUHdZz)、[七牛转载：9 模块 37 命令指南](https://news.qiniu.com/articles/douyin-cli-install-usage-guide)、[腾讯云开发者社区同文](https://cloud.tencent.cn/developer/article/2802519)、[UISDC 实测 8 玩法](https://www.uisdc.com/douyin-cli)、[掘金：搜爆款扒文案实测](https://juejin.cn/post/7715389914153533483)、[掘金：28001056 上传下线实测](https://juejin.cn/post/7715284568967397426)、[抖音开放平台开发者论坛帖](https://developer.open-douyin.com/forum/synthesize/post/6b11b48ad8bbe09fad62690b)
