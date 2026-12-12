# ai.valimart.net 功能拆解（网站功能面清单）

- 日期：2026-12-13（Asia/Shanghai）；与《逆向拆解报告-ai.valimart.net-2026-12-13.md》（技术栈/API/鉴权）互补，本篇回答"这个网站有哪些功能"。
- 证据源：①首页 SSR 导航（index.html + sitemap/static 全量页面表）②vue-router 路由表与 meta 标题 ③bundle 内中文 i18n 词表（约 1.5 万条 UI 文案）④API 端点命名（`recon/api-paths.txt`）⑤未登录实测。
- 标注：功能存在性=已核实（有路由/端点/文案三重证据之一以上）；**登录后才能实测的操作深度（生成质量、次数限制实际值）未验证**，涉及具体配额的数字均来自站点自述文案，未实测。

---

## 0. 一句话定位

面向鞋服行业的 AIGC 设计 SaaS：给设计师/品牌商提供「AI 生成设计稿 + 图片编辑工具箱 + 灵感素材库 + 积分/企业订阅」的网页工作台，鞋靴（site=1）与服装（yi 站）两条产品线共用一套工程。

## 1. 功能地图（六大块）

### A. AI 生成与改款（鞋靴线，核心卖点）

| 功能 | 入口路由 | 说明（证据） |
|---|---|---|
| 文字创款 | `/customized/characters/model.html`、`/characters/keyword.html` | 「模型创款」「基于文字发散」——文本描述直出鞋款 |
| 三种做设计模式 | `/stepGenerate/textToImg`「无参考图做设计」、`/lineArtToImg`「线稿图做设计」、`/referenceToImg`「参考图做设计」 | 步骤式生成向导（路由 meta 实名） |
| AI 绘图/自由创作 | `/aiDraw/freeCreate.html`、`/styleCreation.html` | 自由画布生成（AI绘图 词频 30） |
| AI 涂鸦改款 | AI绘图编辑器内 | 画笔涂抹指定改款区域+提示词；支持改结构（饰扣/跟高）、画笔/橡皮擦/撤销/图层/吸色器（i18n 词表） |
| 单款延申 | `/customized/pictograph/keyword.html`「用词改款」、`/pictograph/model.html`「模型改款」 | 基于同款延展变体 |
| 款式融合 | `/customized/styleFusion.html` | 多款融合 |
| 选区换料 | `/customized/refuelling.html` | 指定区域换材质/面料（面料 词频 64） |
| 改颜色/配色 | `/customized/colorMatching/`：random 随机配色、practicality 实物配色、line 线稿配色、linecolor 有色线稿 | 配色 词频 405，是站点最高频业务词 |
| 底花设计 | `/customized/solePattern.html` | 鞋底花纹 |
| 鞋面替换 | `/customized/basalSurface.html` | 鞋面部件替换 |
| 贴图拼接 | `/customized/maps.html` | 素材贴图 |
| 风格定制 | `/styleCustom.html` | 风格模板定向生成 |
| 辅助工具箱 | `/customized/transline.html` 一键转线稿、`ImageMatting.html` 一键抠图（词频 50）、`remove.html` 涂抹消除、`ImageToVector.html` 图案转矢量 | 传统图像 AI 工具 |

### B. AI 服装线（`/cloth`，yi 站）

| 功能 | 证据端点 |
|---|---|
| AI 虚拟试衣 | `/ai_image/clothing/ai_virtual_fitting` |
| 模特试衣 | `/ai_image/clothing/model_fitting`、`get_default_face`（内置模特脸）、`upload_face_image`（自传人脸） |
| 上装/下装分件处理 | i18n「已选上装/已选下装/上装/下装」+ `clothes/automatic/judgment` 自动识别品类 |
| 换风格/灵感改款 | `/ai_image/clothing/change_style`、`inspired/clothes_change_style` |
| 图案设计/款式评分 | `/ai_image/clothing/pattern_design`、`clothing_config/compute_score`（款式评分） |

### C. 灵感与素材库（内容运营面）

| 板块 | 入口 | 说明 |
|---|---|---|
| 趋势资讯 | `/trend.html` + `news/{design,trend,intelligent,industry}` 四频道 | 趋势报告（趋势 词频 66；API total=176 篇） |
| 专家配色库 | `/tendency/colorLibrary.html` | 配色方案库（`/ai_image/config/color/scheme`、`color_case`） |
| 热销爆款 | `/hotgoods/1.html`（淘宝爆款）、`/hotgoods/2.html` | 电商热款监测 |
| 达人种草 | `/stylegoods/1.html`（小红书）、`/stylegoods/2.html`（INS） | 社媒款式抓取 |
| 风格广场 | `/style.html` | 风格模板浏览 |
| 作品广场 | `/works.html` | UGC 社区：发布/点赞/收藏/分享（匿名可见 6187 件，含作者昵称） |
| 灵感搜索 | 站内搜索 `/search?q=` | 灵感 词频 156 |

### D. 生产力输出

| 功能 | 证据 |
|---|---|
| 产品场景图 | `/aiDraw/attachScenarios.html` + `/ai_image/clothing/*_with_scene`（场景图 词频 70） |
| 白底图 | 词频 28（"1024*1024 白底"尺寸选项） |
| 营销图 | `/ai_image/aigc/marketing_create`、`random_marketing`、`search_prompt_data`（营销图 词频 30） |
| 批量生成 | `/ai_image/clothes/generate/batch`（批量 词频 36） |
| 3D/渲染 | 词频 3D=36、渲染=20（模型预处理/渲染流程 i18n） |

### E. 账号、积分与商业化

| 模块 | 机制（证据） |
|---|---|
| 积分体系 | 生成消耗积分：`aigc_order/aigc_create_order` 下单 → `/aigc/pay` 支付（payType 默认 5）→ `/payQuery` 轮询 txSN；免费获取：签到 2 分、发布优质作品 2 分（每日上限 6 分）、分享 2 分、新用户额外 10 分（`/ai_image/main/link_us` 与 `get_reward_notice` 实测文案）；充值页 `pointsChargeSuccess/Cancel.html` |
| 会员/订阅 | 首页 meta 自述「个人免费试用，企业版 1.98 万/账号/年起」；`/rights` 权益页、`/personal` 个人中心 |
| 多租户企业 | 业务码 40006/40008/41112 触发「选择公司」弹窗；`brand_company_code`（1300=特殊企业）与 `beta_auth` 控制内测功能（beta 路由）；`/kehu` 客户管理（CustomerList）、`aigc_agent_customers` 代理客户端点 |
| 登录矩阵 | 短信验证码（腾讯天御滑码）/ 微信内 RSA 加密 / 微信扫码 / APP·小程序 URL token 静默换票（详见技术报告 §5） |
| 协作 | chunk 名 `collab`（协作）、`revision`（修订/版本）——企业向功能，端点名已提取、未实测 |

### F. 平台与端侧

- 多语言：zh-CN / en-US / ru-RU（俄语词包含完整服装词汇 → 面向俄语外贸客户）。
- 多端：PC 主站、移动端 `aim.valimart.net`、微信小程序（wx.miniProgram 跳转 `/pages/user/login/index`）、APP（localStorage token 分支）。
- 内容 SEO：sitemap 每日自动重建（trend/news/hotgoods/stylegoods/colorLibrary/style 八个分区，lastmod 当天）。
- 客服：7moor 云客服浮窗；埋点：自建 `record/point` 全行为上报（channel=aigc-pc）。

## 2. 用户角色与权限分层（从路由守卫与拦截器还原）

| 角色 | 能力 |
|---|---|
| 游客 | 浏览全部内容库（趋势/爆款/款式/作品/配色）、使用 `pictograph_try` 象形试作默认配置（未登录试作入口），操作触发 401 弹登录 |
| 个人免费用户 | 积分制生成（签到/发布/分享攒分）、发布作品到广场、收藏 |
| 企业用户 | 多公司切换（selectCompany）、客户管理、代理客户、协作/修订、beta 功能白名单（beta_auth + meta.roles 权限表）、订阅计费 |

## 3. 与技术报告的衔接

- 各功能对应 API 端点全量见 `recon/api-paths.txt`（476 条，其中 ai_image 前缀 225 条即 A/B/D 三块的实现面）。
- 鉴权与积分扣减机制见技术报告 §4/§5/§7。
- 未覆盖：登录后各功能的实际生成配额、次数限制、企业后台（tkk/data 路由）——需真实账号实测，超出本次只读授权边界。

## 4. 截图证据

- `dyn/home.png`：首页（顶部导航含全部功能入口）
- `dyn/page-trend.png`：趋势资讯页
- `dyn/page-works.png`：作品广场
- `dyn/login-modal.png`：登录弹窗
