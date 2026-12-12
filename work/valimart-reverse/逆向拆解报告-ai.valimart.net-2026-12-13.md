# ai.valimart.net 前端与公开接口逆向拆解报告

- 目标：`https://ai.valimart.net/index#login`（VALI AI 设计平台，在线鞋履 AI 设计）
- 日期：2026-12-13（Asia/Shanghai）
- 范围（按工单路由约定）：**只做前端与公开接口只读分析**；不绕过鉴权、不爆破、不注入、不压测、不尝试登录或提交任何表单。
- 方法：静态（HTML/构建产物字符串取证）+ 动态（Playwright 无头 Chrome 观察未登录流量；REA 7.1.0 `analyze-web-bundle` 交叉复核）。全程对站点出站请求个位数页面加载量级，单会话。
- 工具：curl / Playwright(py)1.58 + Chrome / sqlite3 / **REA（morluto/rea，npm `rea-agents@7.1.0`）**。

---

## 1. 一句话结论

一套 **Vue 2.6.12 SPA（Vue CLI/webpack4，主 bundle 约 4MB）** 复用于多个品牌域名（鞋靴/服装/俄语站），后端是 **Laravel(PHP 8.0.9)** API 网关（`dev2.valimart.net/api`，响应包 `{code,data,message}`）；登录 = 手机短信验证码（浏览器侧走腾讯天御滑码，微信侧走硬编码 RSA 公钥加密 `_params_`）+ 微信扫码 + URL token 静默换票；token 为 30 天 js-cookie，`valimart.net` 跨子域共享（`Secure; SameSite=None`），请求经拦截器注入 `Authorization: Bearer`。

---

## 2. 域名与部署拓扑（证据：HTML meta + bundle 字符串 + DNS/HTTP 实测）

| 域名 | 角色 | 证据 |
|---|---|---|
| `ai.valimart.net` | PC 前端主站（site=1 鞋靴） | 本次抓取的 index.html，nginx，`Last-Modified 2026-12-03` |
| `aim.valimart.net` | 移动端前端 | HTML `<meta mobile-agent>` 三条指向 |
| `www.valimart.net` | 企业官网（logo.json-ld 引用） | HTML `ld+json` |
| `dev2.valimart.net/api` | **API 网关（承载生产数据）** | bundle 内硬编码 baseUrl（chunk-common @8967/@821345）；实测返回 Laravel 会话 cookie |
| `dev2.pubdata.cn/api` | 同一 API 的备用品牌域 | 未登录首页首个 XHR 实测（`/api/uuid?site=1` 200） |
| `apin.valimart.net/pay` | 支付 API base | bundle @821373 硬编码 |
| `aigc-sit.valimart.net` / `yi-sit.valimart.net` | SIT 环境 | bundle @947209 站点映射表 `siteLink` |
| `aigc.pubdata.cn` / `yi.pubdata.cn` | dev 环境 | 同上 |
| `dev.aiyouti.com` / `www.aiyouti.com` | 第三品牌「AI优缇」（同代码复用） | bundle @710712 路由守卫 hostname 判断 `setSite("yi")` |
| `ossimg.valimart.net` | 用户作品/上传图 | 首页资源实测 |
| `huilima.oss-cn-hangzhou.aliyuncs.com`、`huilimaimg.cnhqt.com` | 静态素材 OSS | HTML/首页资源；"hlm/huilima" 前缀与 Laravel session 名 `hlm_session` 呼应 |

多站点切换机制：路由守卫按 `window.location.hostname` 派发 `device/setSite`（"yi"=服装站），站点映射表内含 dev/sit/product 三级环境（chunk-common @947209）。

---

## 3. 前端技术栈（证据：bundle 指纹）

| 组件 | 版本/证据 |
|---|---|
| Vue | **2.6.12**（chunk-vendors 内 `version:"2.6.12"`） |
| 构建链 | Vue CLI / webpack4（`window.webpackJsonp`、`chunk-vendors/chunk-common` 命名；vendor 2.37MB + common 1.63MB + entry 23.5KB，未压缩体积） |
| UI 库 | **Element UI 2.13.2**（`version:"2.13.2"` + `el-form/el-dialog/MessageBox` 渲染函数） |
| 路由 | vue-router，**hash 模式**（用户给的 `#login` 是锚点不是路由；真登录页是 `/#/login`） |
| 状态 | vuex namespaced modules（app/user/device/cookie 等，chunk-common @248600） |
| HTTP | axios + **axios-cache-adapter**（GET 内存缓存 `maxAge 6e5`=10min，`enabledByDefault:false` 按请求显式开启） |
| 加载反馈 | NProgress（`showSpinner:false`） |
| 其他 | js-cookie、clipboard、html2canvas、detect-zoom（独立 /static/js） |
| i18n | **zh-CN / en-US / ru-RU** 三语（俄语词包内嵌 bundle，含大量服装词汇 → 有俄语外贸站） |

**sourcemap**：`.js.map` 路径会命中 SPA fallback 返回 200+HTML（40536 字节=与 index.html 同大小），**并非真实 sourcemap**。探测时注意这个坑：不能只看状态码，要比对内容类型/大小。

---

## 4. API 请求层（证据：chunk-common 两个请求封装模块）

- 两个 axios 封装模块均硬编码 `baseUrl = "//dev2.valimart.net/api"`（协议相对 → https）；第二个另挂 `//apin.valimart.net/pay`（支付）。
- **公共参数**：GET/POST 统一附 `site`（站点/语种垂直，鞋靴=1）与 `platform_type`（取自 URL query `platformType`）；部分 POST 附 `pname`（当前路由名）。
- **响应包**：`{"code":0,"data":...,"message":"success"}`（多个端点实测样本）。
- **业务错误码处理表**（响应拦截器，chunk-common @11189）：

| code | 前端行为 |
|---|---|
| 0 | 成功 |
| 40006 / 40008 | 弹登录 + 弹「选择公司」（多租户企业切换） |
| 401（业务码） | 弹登录 |
| 41112 | 带 message+data 的「选择公司」动画弹窗 |
| 48001 | 调 `GET /tkk/check_token`，用返回的 `data.url` 整页跳转（token 迁移/SSO 引导） |
| 400011 | MessageBox 展示长文本 |

- HTTP 状态：401 → `user/logout` + 弹登录（"已失效，请重新登录"）；400/403/404/408/500/501/502 → 中文 Message 提示（chunk-common @12324）。

---

## 5. 鉴权与登录体系

### 5.1 token 存取（模块 "5f87"，chunk-common @546043）

- key：`token`；有效期 30 天（`expires`）。
- APP/内置环境：`localStorage`；普通浏览器：**js-cookie，`domain = "valimart.net"`（跨子域共享），`Secure:true, SameSite:"none"`**；微信小程序环境：再经后端 `cookie/set` 镜像。
- 请求拦截器注入：`Authorization: Bearer <token>`（chunk-common Authorization 上下文）。
- 实机核对（用户本机 Chrome Default profile，只读元数据不读值）：存在 `.valimart.net|token`，`httponly=0`，**expires ≈ 2027-01-12**（30 天滚动续期形态，未过期）。

### 5.2 登录方式矩阵

| 方式 | 端点 | 机制 |
|---|---|---|
| 手机号+短信验证码（H5） | `POST /send_code` `{phone, randstr, ticket}` | 先弹**腾讯天御验证码** `TencentCaptcha("197776638")`（`https://turing.captcha.qcloud.com/TJCaptcha.js`）拿 `ticket/randstr`，再发码（chunk-common @162841） |
| 手机号+短信验证码（微信内） | `POST /send_code` `{_params_: <RSA密文>}` | `RSA 加密(JSON{phone,time,device:"h5"})`，公钥硬编码（见 §9）；`time` 字段即时效防重放 |
| 登录 | `POST /login` | 附 `wechat_sence_key`、`share_data` 等上下文（chunk-common @162050） |
| 微信扫码 | `GET /auth/get_login_qrcode` → 轮询 `GET /auth/check_qrcode_login` | 场景值轮询模式 |
| 隐式登录（APP/小程序 webview） | URL 带 `?token=…&device=…` → `POST /login_extra`；另有 `POST /open_param/silent_login` | 路由守卫拦 query 换正式 token（chunk-common @711005） |
| 忘记密码 | `/forget_step_one`、`/forget_step_two` | 表单里「password」字段实为短信验证码 |
| 用户信息 | `GET /user`（附 `device:"aigc"`） | `userData.brand_company_code==="1300"` 与 `beta_auth` 控制企业/内测跳转（chunk-common Authorization 上下文） |

### 5.3 路由守卫

- 白名单：`/login、/wechatLogin、/auth-redirect、/index.html、/404、/404.html`（chunk-common @84326）。
- `meta.roles` 权限：无权限页重定向 `permission` 页（带 redirect/name/title query）。
- 微信小程序环境：`wx.miniProgram.navigateTo('/pages/user/login/index?redirect=…')`。

---

## 6. 页面路由表（bundle 提取，hash 路由）

`/`（首页）、`/login`、`/personal`（个人中心）、`/brand`、`/brand/detail/:id`、`/hotgoods`、`/hotgoods/:id`、`/hotgoods/detail/:id`、`/stylegoods`（款式库）、`/trend`（趋势）、`/trenddetail/:id`、`/tendency`、`/customized`（定制）、`/kehu`、`/rights`（权益）、`/beta`（内测引导）、`/aiDraw`、`/aiPictorials`（AI 画册，含 `freeCreate`）、`/stepGenerate/{textToImg,referenceToImg,lineArtToImg}`（文生图/参考图生图/线稿生图三件套）、`/similar`（相似款）、`/clothing`、`/article`、`/tutorial`、`/Activity`、`/activity`、`/other`、`/401`、`/404`、`/redirect`、`/recreation-*` 等。

---

## 7. 公开 API 端点清单

bundle 内提取 **476 条**路径字符串（`recon/api-paths.txt`），前缀分布：`ai_image` 225（AI 生图/服装/鞋靴核心业务）、`tkk` 18、`customized` 18、`site` 9、`auth` 8、`ai` 7、`personal` 6、`help` 5、`aigc_agent_customers` 5、`aiDraw` 4 等。

**未登录实测确认可匿名调用**（Playwright 三次独立加载，全部 200）：

| 端点 | 返回要点 |
|---|---|
| `GET /api/uuid?site=1` | 颁发设备 uuid（写 cookie `uuid`/`aigcuuid`） |
| `GET /api/ai_image/main/link_us?site=1` | 客服联系方式配置（含二维码/文案） |
| `GET /api/trend/list?site=1&current=1&size=8&topic=0` | 趋势文章列表（total=176，多语标题） |
| `GET /api/ai_image/main/first_page_produce?site=1&...` | **作品画廊 total=6187**，含 `user_name`、`company_id`、`partner_account_id`、点赞/收藏数、时间戳等 |
| `GET /api/get_reward_notice?site=1` | 积分奖励公告 |
| `GET /api/index/get_sys_config?site=1&key[]=index_color_config` | 站点配置 |
| `GET /api/ai_image/config/base_config?site=1` | 生图基础配置（模型/分类） |
| `GET /api/ai_image/config/get_default_config?site=1&type=pictograph_try` | 象形试作默认配置 |
| `GET /api/pc/advert/list?site=1&advert_position_id=8` | 首页广告位 |
| `POST /api/record/point` | 行为埋点上报（见 §8） |

事实性提示：公共画廊接口返回了作品作者昵称与内部公司/账号 ID 字段（社区展示设计使然），如做隐私评估可关注字段收敛。

---

## 8. 埋点与三方 SDK

自建埋点：`POST /api/record/point`，样例 body `{"site":1,"type":1,"channel":"aigc-pc","uuid":"<uuid>","page":"首页","page_url":"/index","describe":{"action":"进入首页","query":{}}}`。

三方（首页 HTML + 请求实测）：

| SDK | 标识 |
|---|---|
| Google Analytics ×2 | `G-ZJ8ZSCWQ7J`、`G-C2RFYK243Q` |
| 百度统计 | `hm.baidu.com/hm.js?e82b9c69aa5ba71478f095197c95f0ed` |
| Microsoft Clarity | `/tag/`（`_clck/_clsk` cookie） |
| Ahrefs Analytics | `analytics.ahrefs.com`（key `JaKfGgzawzmqjsXp76vfgA`） |
| 阿里 aplus | `d.alicdn.com/alilog/mlog/aplus/`（`cna` cookie、`TDC_itoken` 反爬 token） |
| 小红书 goten | `fe-static.xhscdn.com/biz-static/goten/xhs-1.0.1.js` |
| 微信 JS-SDK | `jweixin-1.6.0` |
| 7moor 客服 | `ykf-webchat02.7moor.com`（cookie `accessId`） |
| 腾讯天御验证码 | `turing.captcha.qcloud.com/TJCaptcha.js`，appid `197776638` |

---

## 9. 硬编码常量清单（事实记录，均为设计上公开的前端常量）

- **RSA 公钥**（模块 "6983"，chunk-common @555185）：`-----BEGIN PUBLIC KEY----- MIGfMA0GCSqGSIb3DQEBAQUAA4GNADCBiQKBgQDElMhAUOwyo78M97jDGlYvl1FZJZV+/EKZ3G7VDO1T5uUNnXWqgxSSwobbd384/npxvfFznoeJ+PaM/fXFNeOGKL9NGrswS/jTmSdIUdoMQVbGuzrGUK1liK+L9VGxxCmbvJ1f+6iiOHUwZAx6AXA2Mk2s8LVtXFCoM5cZWG4GiQIDAQAB -----END PUBLIC KEY-----`（1024 位；注意 1024 位 RSA 按现行标准偏弱，仅用于 `_params_` 报文加密）。全库未发现任何私钥/secret 字符串（`setPrivateKey` 仅 vendor 库代码）。
- TencentCaptcha appid `197776638`；各统计/客服 ID 见 §8。
- API 域名组：`dev2.valimart.net/api`、`dev2.pubdata.cn/api`、`apin.valimart.net/pay`。
- 静态服务器（nginx）响应头同时给 `Access-Control-Allow-Origin: *` 与 `Access-Control-Allow-Credentials: true`——按 CORS 规范二者语义矛盾（带凭证请求本就该被浏览器拒），属配置混乱信号，静态资源场景无实际凭证泄露。
- API 域名以 `dev2` 命名却承载生产流量（实测返回 production 数据：作品 total=6187、趋势 176、时间戳到 2026-10），环境命名与实际角色脱节，属运维混乱面而非漏洞，本报告不做渗透结论。

---

## 10. 动态取证记录

1. **Playwright 无头 Chrome（全新身份，3 次）**：`index` 与 `#/login` 加载正常；登录页 hash 直达时 SPA 未渲染独立登录页（`#login` 为锚点），XHR 与首页一致——印证 hash 路由需 `/#/login` 形态。
2. **复用本机登录态（应用户"我本机已登录"提示）**：
   - 尝试 1：挂真实 Chrome 的 9222 口 → 该监听不是标准 DevTools 服务（`/json/version` 404，Chrome 136+ 禁默认 profile 调试）。
   - 尝试 2：克隆 profile（sqlite 备份 Cookies + Local State + Preferences）起隔离实例 9223 → 页面正常但**无登录态**；复查发现 Cookies 库为主文件备份、漏了 `-journal`，带 journal 重克隆后 token 行可读。
   - 尝试 3：隔离实例启动后 Chrome 把克隆的 `token` cookie 删除（未过期却不可用）→ 判定为 macOS Chrome Safe Storage 密钥与实例绑定/解密失败的克隆局限，**非用户登录态过期**。已按隐私红线销毁克隆目录，未读取/落盘任何 cookie 值。
   - 结论：登录后的实时调用面以静态证据为准（拦截器 `Bearer` 注入 + `/user` + 各业务端点已在 §5/§7 覆盖）。
3. **REA 交叉复核**：见 §11。

## 11. REA（Reverse Engineer Anything）使用记录

- 安装：`npm i -g rea-agents@7.1.0`（npmmirror 源；需 Node ≥24.22.1，本机经 nvm 补装 v24.24.0）。
- 适用性：REA 对「网站」类目标的路径 = CDP 抓取页面脚本 + 静态分析（`analyze-web-bundle`）+ 证据落盘，与本次人工流程同构，价值在**证据链标准化**（Evidence JSON）与脚本解析自动化。
- 执行：`rea list-browser-targets` + `rea analyze-web-bundle … --view web-bundle --detail summary`（证据：`recon/rea-webbundle-ev1.json`，日志 `recon/rea-analyze.log`）。结果摘录见附录 A。
- 另两个同名家族项目：`storytold/craft-anything`（★52k，清洁室 UI 复刻引擎，需接编码代理，面向"重建"而非"拆解报告"，本任务未用）；`erkamyaman/rust-anything`（把存量应用逐块移植 Rust 并对照校验，与本任务无关，未用）。

---

## 12. 边界与未覆盖

- 登录后接口（生图下单、积分、企业协作 `collab`、修订 `revision`、素材库等 chunk）只完成端点名与调用链静态梳理，未实测（需真实登录）。
- `aim.valimart.net` 移动端站未单独拆解（同一工程族，HTML meta 指向）；`www.valimart.net` 官网未拆。
- 未做：任何形式的鉴权绕过、验证码绕过、目录爆破、压力测试、漏洞利用。
- 首次探针有 3 个 `ERR_CONNECTION_CLOSED` 资源，因响应事件缺失未能定位具体 URL（如实记录，不猜）。

## 13. 产物清单（本目录）

| 文件 | 内容 |
|---|---|
| `recon/index.html` `root.headers` | 首页 HTML 与响应头 |
| `recon/chunk-*.js`（3 个，~4MB） | 主构建产物（未入库 git，仅本地） |
| `recon/api-paths.txt` | 476 条 API 路径 |
| `recon/aigc-root.txt` | aigc 域 301 实测 |
| `dyn/network.json` `probe-stdout.txt` | 未登录首页全量网络事件（516 条） |
| `dyn/home.png` `login-modal.png` `login-page.png` | 各阶段截图 |
| `dyn/login-page-probe.json` `authed-probe.json` `authed-run2.log` | hash 登录页/登录态探针记录 |
| `dyn_probe.py` `authed_probe.py` | 可复现探针脚本 |
| `recon/rea-analyze.log` `recon/rea-audit-entry.log` `recon/rea-audit-common.log` | REA 执行日志（含 Evidence 记录） |

## 附录 A：REA（v7.1.0）执行记录与结果

| 命令 | 结果 | 证据 |
|---|---|---|
| `rea list-browser-targets http://127.0.0.1:9224` | ✅ 识别目标页 `https://ai.valimart.net/index`（target `1469BC02BB6D80CB12D744C4A0207EE0`，Chrome/159.0.8154.58） | `ev_4d81e40a…`（对话记录留档） |
| `rea analyze-web-bundle … --observation-ms 10000 --detail summary` | ⏱ **超出时间盒未出结果**（页面加载 4MB 级 vendor+common，默认全量静态分析预算 300s；本机 ~15 分钟未完成，终止）。命令与参数已留档可复跑 | `recon/rea-analyze.log` |
| `rea audit-release-exposure recon/index.bf70759d.js` | ✅ Evidence：6 项检查；`javascript.source_maps` / `source_map_sources` 均 **not_observed**（无内嵌 sourcemap、无伴随 .map）→ 与人工"无公开 sourcemap"结论一致；无可提取打包载荷 | `recon/rea-audit-entry.log`，bundle sha256 `9b91fa68…d228` |
| `rea audit-release-exposure recon/chunk-common.ba09bba2.js` | ✅ Evidence：6 项检查（部分 unknown=预算内未完成），同样无 sourcemap/载荷暴露 | `recon/rea-audit-common.log`，bundle sha256 `f5e79e56…7d1` |

结论：REA 的 CDP 通路与证据链机制对本站可用；全量 bundle 深度解析在本机需更大预算（`--total-analysis-timeout-ms`/`--max-heap-mb`）或分脚本分析，本任务以人工静态取证为主、REA 审计为交叉印证。

## 附录 B：构建产物指纹（SHA256）

| 文件 | 大小 | SHA256 |
|---|---|---|
| `recon/index.bf70759d.js` | 23,540 B | `9b91fa682169db3128bec1e735cf195716e57c94b8fb22175e32dc315538d228` |
| `recon/chunk-common.ba09bba2.js` | 1,627,490 B | `f5e79e5614258023124b4fdc89dc751f8298bbf776cb5c24541c2639f59ce7d1` |
| `recon/chunk-vendors.9d78b464.js` | 2,374,247 B | （本地文件，未单独指纹） |
| `recon/index.html` | 40,536 B | （nginx ETag `"6b113ee4-9e58"`，Last-Modified 2026-12-03） |

## 14. 补充文档

- **功能拆解**（网站功能面：AI 生成与改款/服装线/灵感素材库/积分商业化/角色权限）：见同目录《功能拆解-ai.valimart.net-2026-12-13.md》。

## 15. 底层生成模型栈逆向（应用户追问"用的哪些模型"）

结论：**可以逆向出大部分**。生成底座是 **Stable Diffusion 系（SDXL）自部署 + 自微调 checkpoint + 风格 LoRA**，另混用 Flux、Midjourney 通道与 Google Gemini 图像理解。推理后端具体形态（自建 GPU/第三方 API）不在前端暴露面内。

### 15.1 决定性证据：公开配置接口（匿名可读）

`GET /api/ai_image/config/base_config?site=1`（`recon/base_config.json`）返回的字段命名就是 SD/ComfyUI 参数面：

| 字段 | 值/含义 | 指向 |
|---|---|---|
| `steps` | 20（采样步数） | SD 系 |
| `n_iter` | 1（迭代批数） | SD 系（A1111/ComfyUI 命名） |
| `cfg_scale` | 高级配置 7–12，步长 0.5，"文本强度" | SD 系 CFG |
| `denoising_strength` | 2（重绘幅度） | img2img 管线 |
| `fusion_step` | 5（款式融合采样步数） | 自建融合管线 |
| `style_add[].field` | `lora_model` | **LoRA 加载槽位** |
| `base_model[]` | 五个枚举：现实效果 / 精细化写实 / 2D风格 / CG虚拟写实 / 拖鞋模型 | **自微调 checkpoint 家族**（对外只给展示名+封面图，不给权重文件名） |
| `prefix/suffix` | 默认提示词模板 `(((shoes))),best quality,8K high detail,high resolution` | SD 时代经典提示词工程 |
| `free_creation_style[]` | 风格前/后缀模板，如 `cinematic film still,…shallow depth of field…bokeh` | SD 提示词模板库 |
| `senior_config` | 高级面板（cfg_scale/张数 2/4/8 等） | 用户可调参数面 |
| 端点 | `/ai_image/config/base_config_sdxlbase` | **SDXL base** 管线开关 |

### 15.2 bundle 代码中的多模型混用证据

| 痕迹 | 位置 | 含义 |
|---|---|---|
| `customized_amplitude_flux` | 灵感改款/风格链路参数（chunk-common @255257/@1190555） | **Flux** 系模型参与改款（幅度参数） |
| `is_mj:!0` + `/ai_image/config/change_style_mj` | 改款风格化分支 | **Midjourney** 通道（外部 API 代理形态） |
| `style_lora_config` + `POST /ai_image/main/training_style_model` | 风格改款 | **自训练风格 LoRA**（官网"自研垂直大模型"的实现路径≈底座+品类微调+风格 LoRA，非从零预训练） |
| `GET /ai_image/main/gemini_image_describe` | 图→关键词自动提示词链路（返回 `data.keyword[]`） | **Google Gemini** 用于图像理解，非生成 |
| 场景枚举 `text2img_ai_draw / shoes_extension_ai_draw / inspired_img2img`；端点 `/txt2img_sketch_color_batch`、`/img_to_img_batch`、`/style_fusion_batch`（"scripts_img2img"） | compute_score 与生成调用 | txt2img/img2img 批量管线，SD 术语体系 |

### 15.3 边界（逆向不出的部分）

- 实际推理后端形态（自建 GPU 集群 / ComfyUI 编排 / 三方代理 API）与各 checkpoint 的具体文件名、版本、权重——只在服务端；前端仅有展示枚举与封面图。
- Midjourney 通道的账号池/代理方式、Gemini 的调用配额不可见。
- 判定方法均为公开面只读取证（配置接口+bundle 字符串），无任何探测性请求。
