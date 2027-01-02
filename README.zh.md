# 2026–2027 英国 giffgaff 国内激活、3DS 拒付解决、防扣费与保号开源手册（旗舰版）

[![Updated](https://img.shields.io/badge/版本更新-2026--12%20%7C%202027%20适用-0f766e)](https://getgiffgaff.com/?utm_source=dist_github)
[![Zero-Login Tools](https://img.shields.io/badge/免登录工具-12%20款纯前端离线级小工具-1d4ed8)](https://getgiffgaff.com/tools/?utm_source=dist_github)
[![Python Script](https://img.shields.io/badge/内置脚本-Python%203%20标准库%20.ics-3776ab)](#三内置命令行工具生成第-5-个月保号-ics-日历提醒)
[![License: MIT](https://img.shields.io/badge/License-MIT-slate)](LICENSE)

**语言切换**：**[English Flagship Guide](README.md)** · **简体中文**

**核心入口**：[12 个免费免登录工具 (`/tools/`)](https://getgiffgaff.com/tools/?utm_source=dist_github) · [English Tools Hub (`/en/tools/`)](https://getgiffgaff.com/en/tools/?utm_source=dist_github) · [公开核验数据集 (`datasets/`)](datasets/README.md) · [海外卡横评中心 (`/compare/`)](https://getgiffgaff.com/compare/?utm_source=dist_github) · [姊妹仓库：giffgaff 保号与日常排障百科](https://github.com/siuserxiaowei/giffgaff-keep-number-guide)

> **独立第三方非官方声明**：本仓库由独立第三方双语英国/香港/美国实体 SIM 教程、免费工具与实体卡零售支持站 [getgiffgaff.com](https://getgiffgaff.com/?utm_source=dist_github) 维护，**非英国 giffgaff Ltd.、Virgin Media O2、美国电信美洲公司（ENC Mobile）或任何电信运营商官方组织，不代表官方客服**。所有实时漫游资费、Term 2.9 条款、30 天 PAC 携号转网与 90 天余额退款规则，请始终以 [giffgaff.com](https://www.giffgaff.com/) 与 [help.giffgaff.com](https://help.giffgaff.com/) 官方公示为准。

面向开发者、跨境从业者、英国准留学生与海外数字账户持有者的 **英国 `+44` giffgaff 实体 SIM / eSIM 中国大陆激活、国内银行卡 3DS 拒付解决、G2 预激活卡 4 步安全接管、国行手机 30 秒防扣费与 2026–2027 合规保号** 完整参考手册，内置零依赖 Python 3 `.ics` 保号日历提醒生成脚本。

---

## 目录

- [一、60 秒国内激活速通与国内银行卡 3DS 拒付急救](#一60-秒国内激活速通与国内银行卡-3ds-拒付急救)
- [二、中国大陆漫游资费与国行 iPhone / 安卓 30 秒防扣光设置](#二中国大陆漫游资费与国行-iphone--安卓-30-秒防扣光设置)
- [三、内置命令行工具：生成第 5 个月保号 `.ics` 日历提醒](#三内置命令行工具生成第-5-个月保号-ics-日历提醒)
- [四、G2 预激活成品卡必做：4 步账号接管 SOP](#四g2-预激活成品卡必做4-步账号接管-sop)
- [五、防坑与合规边界（6 个月休眠 vs Term 2.9 漫游、PAC/退款、PIN 5555/PUK、四大红线）](#五防坑与合规边界6-个月休眠-vs-term-29-漫游pac退款pin-5555puk四大红线)
- [六、无信号、收不到验证码、eSIM 误删与 SIM Swap 排障清单](#六无信号收不到验证码esim-误删与-sim-swap-排障清单)
- [七、资源附录：12 款免登录工具、2026–2027 场景速查与透明参考目录](#七资源附录12-款免登录工具20262027-场景速查与透明参考目录)

---

## 一、60 秒国内激活速通与国内银行卡 3DS 拒付急救

> ⚠️ **铁律：未激活空白卡（G0）必须先在网页完成激活并充值拿到 `+44` 号码后再插卡，插卡第一时间关闭数据漫游。**

1. **检查手机无网络锁与机型卡槽边界**：
   - iPhone 打开 *设置 → 通用 → 关于本机 → 运营商锁*，确认显示 `无 SIM 卡限制`。
   - 用 [国行手机与海外 SIM 兼容性检测](https://getgiffgaff.com/tools/china-phone-sim-compatibility/?utm_source=dist_github) 及 [eSIM 机型检测器](https://getgiffgaff.com/tools/esim-compatibility/?utm_source=dist_github) 核对设备形态。
2. **进入官方激活入口（`giffgaff.com/activate`）**：
   - 输入卡板上的 **6 位激活码**（或 SIM 背面 13/19 位序列号）。
   - 若浏览器弹出 Cloudflare `Access Denied` 拦截，按 [giffgaff 激活页 Access Denied 解决指南](https://getgiffgaff.com/guides/giffgaff-activate-access-denied/?utm_source=dist_github) 切换洁净网络与无痕窗口。
3. **注册长期邮箱并校验英国邮编语法**：
   - 绑定本人长期可控邮箱（后续新设备登录、eSIM 补发与换卡均强依赖邮箱验证码）。
   - 填写英国邮编前可用 [英国邮编 BS 7666 格式校验器](https://getgiffgaff.com/tools/uk-postcode/?utm_source=dist_github) 检查空格与字母数字结构（切勿轻信任何“虚假地址生成器”）。
4. **选对 0 月租 `Pay As You Go`（切勿误选英国月度套餐）**：
   - 在选套餐（Choose your plan）页面**一直滑到最底部**，点击 **`Pay as you go`（No monthly plan，仅充 Credit 余额）**。英国本地月度 Plan 在中国大陆无法当流量包用，且每 30 天会自动扣完。
5. **完成最低 `£10` 首充 —— 国内银行卡 3DS2 拒付稳妥解法**：
   - 纯银联单标卡（`62` 开头）无法直接支付；国内发行的双币 Visa / MasterCard 极易在英国电信网关的 **3-D Secure (3DS2)** 验证环节被拒付。
   - **一旦刷卡失败 1–2 次请立即停手**，连续重试极易触发发卡行风控冻结或 giffgaff 结账通道限制。
   - **稳妥绕过方案**：在激活支付页直接选择 **`Redeem a voucher`（兑换充值券）**（老号充值入口为 `https://www.giffgaff.com/buy/redeem`），输入 **16 位官方 `£10` 充值券** 一步完成激活。
   - 完整排障教程：[国内银行卡 3DS 激活失败与 Voucher 解决指南](https://getgiffgaff.com/guides/giffgaff-china-bank-3ds-activation-failed/?utm_source=dist_github)。
6. **插卡注册中国移动 / 中国联通漫游网**：
   - 后台显示分配 `+44 7xxx` 号码后插卡，**立即关闭该卡的数据漫游**，等待 1–5 分钟自动驻网。

---

## 二、中国大陆漫游资费与国行 iPhone / 安卓 30 秒防扣光设置

### 中国大陆漫游 PAYG 基准费率速查

| 操作类型 | 中国大陆漫游费率（从 Credit 扣费） | 是否重置 6 个月保号计时？ | 关键防坑提醒 |
| :--- | :--- | :---: | :--- |
| **接收短信（收验证码）** | **免费（`£0`）** | ❌ **不重置** | **新手头号误区**：只收免费验证码短信不算计费行为，满 6 个自然月照样回收号码 |
| **发送普通蜂窝短信** | **`£0.30` / 条** | ✅ **有效重置** | 最低成本保号法（每 5 个月发 1 条，如按 `30p`/条计发 2 条约 `60p`，以官方实时资费为准）；发完去 Usage Statement 核对扣费 |
| **拨打 / 接听漫游电话** | **`£1.00` / 分钟** | ✅ **有效重置** | 陌生海外来电切勿接听；若开启了语音信箱，拒接/漏接转入信箱也可能按漫游计费 |
| **收听语音信箱（`443`）** | **`£1.00` / 分钟** | ✅ **有效重置** | 长期在境外漫游建议联系官方 Agent 关闭语音信箱 |
| **移动数据漫游流量** | **`£0.20` / MB**（约 `£200/GB` 量级！） | ✅ **有效重置** | **请保持该卡数据漫游关闭**，后台跑 50MB 流量即可清空 `£10` 话费 |

### 国行手机插卡 30 秒必做防偷跑三件套

1. **关数据漫游 + 关双卡自动切换流量**：进入蜂窝网络设置，关闭英国卡槽的 **数据漫游（Data Roaming）**，同时关闭主副卡 **“允许切换蜂窝数据”** 与 **“无线局域网助理（Wi-Fi Assist）”**。
2. **iPhone 必关 `+44` 的 iMessage 与 FaceTime 勾选**：进入 *设置 → App → 信息 → 发送与接收*（以及 *FaceTime 通话*），**取消勾选 `+44` 英国号码**，遇到“运营商可能收取短信费用”弹窗一律点取消——否则每次重启或换卡，iOS 都会在后台静默发一条 `30p` 的英国激活短信（[排障详情](https://getgiffgaff.com/guides/uk-number-imessage-activation-deduction-fix/?utm_source=dist_github)）。
3. **关闭境外语音信箱防漏接扣费**：在国内漫游时直接拨打 `1626` 可能因漫游基站不支持短码而失败，稳妥做法是在官网提交工单请 **giffgaff Agent** 协助关闭 Voicemail（[语音信箱开关说明](https://getgiffgaff.com/qa/07-voicemail-switch/)）。

---

## 三、内置命令行工具：生成第 5 个月保号 `.ics` 日历提醒

本仓库内置零第三方依赖的 Python 3 标准库脚本 `scripts/generate_reminder_ics.py`，可根据你上次计费动作日期，一键生成提前 30 天（第 150 天 / 第 5 个月）触发的标准 `.ics` 日历提醒文件：

```bash
python3 scripts/generate_reminder_ics.py \
  --last-activity 2026-12-26 \
  --remind-days 150 \
  --number "+447700900123" \
  --output giffgaff-reminder.ics
```

- `--last-activity YYYY-MM-DD`：上次发出计费短信、计费通话或成功充值 Credit 的日期（默认今天）。
- `--remind-days N`：距离上次计费多少天后提醒（范围 `1–179`，默认 `150` 天，在 6 个自然月大限前留足约 1 个月安全缓冲）。
- `--number "+447xxxxxxxxx"`：可选号码备注，方便多卡用户区分哪张卡到期。
- `--output PATH`：输出 `.ics` 文件路径，双击即可导入 Apple 日历、Google Calendar 或 Outlook。

不想敲命令行？直接打开纯前端网页版：**[getgiffgaff.com/tools/keep-number-reminder/](https://getgiffgaff.com/tools/keep-number-reminder/)**。

---

## 四、G2 预激活成品卡必做：4 步账号接管 SOP

选购 G2 预激活成品卡（`¥218`）省心跳过激活填表与外币卡 3DS 拒付后，**拿到卡当天、绑定任何重要平台之前**，请花 3 分钟完成以下 4 步操作，即可完成账号独占接管、大幅降低卖家找回风险：

1. **换绑本人长期邮箱**：登录 `giffgaff.com/profile/details`，将初始注册邮箱改为你自己的常用邮箱并完成验证码确认。
2. **重置高强度独立密码**：修改账号登录密码并存入密码管理器，确保只有你能登录后台或发起 SIM Swap。
3. **核查自动续费与扣款开关**：进入 *Payment details*，确认 **Auto top-up（自动充值）= 关闭**、**Recurring plan（自动续订套餐）= 关闭**，且未残留任何银行卡绑定。
4. **开启手机防扣费并导出 `.ics` 保号提醒**：按上一节关掉手机漫游流量与 iMessage 国际短信，根据卡片激活日用 [第 5 个月 `.ics` 保号日历工具](https://getgiffgaff.com/tools/keep-number-reminder/) 写入手机日历。

详见：[giffgaff G2 预激活成品卡安全边界与 4 步账号移交指南](https://getgiffgaff.com/guides/giffgaff-pre-activated-sim-safety-handover/?utm_source=dist_github)。

---

## 五、防坑与合规边界（6 个月休眠 vs Term 2.9 漫游、PAC/退款、PIN 5555/PUK、四大红线）

### 5.1 区分两类停机：6 个自然月无计费休眠 vs Term 2.9 长期海外漫游风控
- **6 个自然月休眠回收**：按 [官方停机规则](https://help.giffgaff.com/en/articles/242797-understanding-why-your-number-has-been-deactivated)，每 **6 个自然月** 必须至少有 1 次合规计费动作（发出蜂窝短信/通话、产生计费流量或充值购买）。**切勿依赖免费收短信或 Wi-Fi 环境下的 RCS 富媒体消息保号**——发出 `30p` 普通短信后，隔 24–48 小时去后台核对余额确实减少了 `£0.30` 才算稳妥（[账单扣费核验教程](https://getgiffgaff.com/guides/giffgaff-usage-statement-balance-deduction-check/?utm_source=dist_github) · [RCS 保号误区](https://getgiffgaff.com/guides/giffgaff-rcs-messaging-china-keep-number/?utm_source=dist_github)）。
- **Term 2.9 长期纯境外漫游政策风险**：[giffgaff 官方服务条款](https://www.giffgaff.com/boiler-plate/terms)（Term 2.9）明确其服务主要面向英国本土居民及短期出境旅行；长期甚至常年在英国境外漫游的号码，即使按时发保号短信，仍存在触发漫游合规审查或漫游受限的政策风险。
  - **风控缓冲建议**：卡内 PAYG 余额保持在 `£10` 左右够用即可（切勿一次性囤积大额英镑），所有核心银行/AI 账号首日配齐 TOTP 验证器 / Passkey，并用 [2026 停机风险与备选卡诊断工具](https://getgiffgaff.com/tools/disconnection-risk-check/?utm_source=dist_github) 评估双卡冗余方案。

### 5.2 停机后两大官方救援窗口：30 天 PAC 携号转网 & 90 天余额退款
- 号码一旦因逾期休眠被官方销户（Deactivated），**无法在 giffgaff 原网恢复**，但请第一时间核查两个官方窗口：
  1. **30 天 PAC 携号转网窗口**：在停机后 **30 天内**，符合条件的账户仍可向官方申请 9 位 **PAC 码（Porting Authorisation Code）**，将原 `+44` 号码携号转入其他英国运营商保住绑定号（[PAC 转网实操](https://getgiffgaff.com/guides/giffgaff-pac-port-to-lebara-3uk/?utm_source=dist_github)）。
  2. **90 天合规余额退款窗口**：停用后 **90 天内** 可联系官方 giffgaff Agent 申请核退账户内符合条件的未使用 PAYG Credit 余额（因违反服务条款/反欺诈封禁的账户除外，详见 [停机退款边界](https://getgiffgaff.com/guides/giffgaff-ban-refund/?utm_source=dist_github)）。

### 5.3 默认 PIN 码 `5555`、PUK 芯片报废风险与 SIM Swap 换卡时间窗
- **默认 SIM PIN 为 `5555`**：若开启了 SIM 卡锁，连续输错 3 次 PIN 会触发 **PUK 校验**。此时必须登录官网 `giffgaff.com/profile/details#puk` 查询准确的 8 位官方 PUK 码解锁；**严禁盲猜 PUK 码**，连续输错 10 次 PUK 会导致实体芯片硬件永久报废（[PIN 与 PUK 解锁指南](https://getgiffgaff.com/guides/giffgaff-sim-pin-puk/?utm_source=dist_github)）。
- **SIM Swap 换卡开放时间（英国时间每日 `04:30–21:30`）**：芯片损坏、PUK 输错报废或 eSIM 误删无法重装时，可在原账号登录状态下用一张全新未激活 **G0 空白实体卡（`¥89`）** 走 `Replace my SIM` 免费继承原 `+44` 号码与余额。**高危避坑**：除非手机真被盗且需紧急止损，**切勿乱点 `Report Lost or Stolen`（挂失加锁）**——一旦挂失加锁，普通空白 G0 卡将无法自助 Swap，只能等待官方寄送专用补卡（[SIM Swap 与挂失边界](https://getgiffgaff.com/guides/giffgaff-sim-swap-lost-sim-replacement/?utm_source=dist_github)）。

### 5.4 严格合规、隐私与服务四条红线
1. **不承诺无条件接码或第三方平台必过**：任何海外实体卡均受第三方平台风控（IP、设备指纹、账单地址、业务合规性）独立影响，绝不承诺任意平台必下发验证码或必过 KYC。
2. **不提供虚拟接码平台与违规绕过教程**：不运营任何共享接码池/代接码服务，不提供或教唆伪造美国 E911 / 英国账单地址，不宣传国行纯 eSIM 设备违规绕过地理围栏。
3. **绝不索要账号密码与敏感凭证**：`getgiffgaff.com` 从不代登录客户运营商后台，**绝不索要**账号密码、短信验证码（OTP）、PAC 转网码、未核销的完整 16 位充值券码、银行卡号或身份证件扫描件。
4. **独立第三方非官方定位**：所有教程、工具与人民币零售参考报价均为独立第三方社区与零售支持服务，与 giffgaff Ltd. 及各电信运营商无官方隶属或代理关系。

---

## 六、无信号、收不到验证码、eSIM 误删与 SIM Swap 排障清单

- **插卡后“无服务” / 搜不到信号**：
  1. 先登官网确认账号顶部已分配 `+44 7xxx` 号码（未激活白卡在国内不会有漫游信号）。
  2. 执行 **手动选网（Manual Roam）**：关闭蜂窝设置里的“自动选网”，手动点选 **中国移动** 或 **中国联通** 并开关一次飞行模式；如需核对 APN 参数（`giffgaff.com` / `gg` / `p`），直接用 [APN 配置生成与手动选网助手](https://getgiffgaff.com/tools/apn-config-generator/?utm_source=dist_github) 或查阅 [无信号排障指南](https://getgiffgaff.com/guides/4-signal/?utm_source=dist_github)。
- **能驻网但收不到短信验证码 / 发不出短信**：
  - 用 [英国 `+44` 号码格式化工具](https://getgiffgaff.com/tools/uk-number-formatter/?utm_source=dist_github) 检查是否多填了首位 `0`；检查国产安卓系统自带“境外短信拦截 / 骚扰拦截箱”。
  - 国内主动发短信失败（如 Google 扫码验证要求发上行短信）：核查卡内英镑 Credit 是否 `>= £0.30`，详见 [国内发不出短信分层排查](https://getgiffgaff.com/guides/giffgaff-sms-send-failed/?utm_source=dist_github)。
- **境外误删 eSIM 怎么救**：
  - giffgaff **没有固定可重复扫的 eSIM 二维码**，仅支持在无锁原生 eSIM 手机的官方 giffgaff App 内配合邮箱 2FA 重新下发，或用 G0 空白实体卡走 SIM Swap 转回实体卡（[eSIM 误删与换机恢复指南](https://getgiffgaff.com/guides/giffgaff-esim-switch-phone-deleted-recovery-2026/?utm_source=dist_github)）。
- **手头多张海外白卡分不清运营商 / 核验手机 EID**：
  - 打开 [离线 ICCID 与 32 位 EID 解码器](https://getgiffgaff.com/tools/iccid-eid-decoder/?utm_source=dist_github) 本地校验卡背 18–20 位 ICCID（如 `894411` 为英国 O2/giffgaff 体系）及 32 位 EID 规范校验位。

---

## 七、资源附录：12 款免登录工具、2026–2027 场景速查与透明参考目录

### 7.1 12 个免费免登录浏览器工具（纯前端本地运算，零隐私上传）

所有工具均在本地浏览器端执行，**免注册、免登录、不收集手机号 / ICCID / EID**：

👉 **工具总入口**：[中文工具中心 (`/tools/`)](https://getgiffgaff.com/tools/?utm_source=dist_github) · [English Tools Hub (`/en/tools/`)](https://getgiffgaff.com/en/tools/?utm_source=dist_github)

| # | 工具名称 | 核心解决痛点 | Canonical 真实直达链接 |
| :---: | :--- | :--- | :--- |
| 1 | **国行手机与海外 SIM / eSIM 兼容性检测** | 核查 9 类手机销售版本（国行/港版/美版/全球版 iPhone 与安卓）× 6 类海外卡、原生 eSIM 限制与实体写卡器边界 | [打开兼容检测](https://getgiffgaff.com/tools/china-phone-sim-compatibility/?utm_source=dist_github) |
| 2 | **30 秒智能海外保号 SIM 选卡器** | 基于英国 4 款 + 港美 6 款精选目录，按使用地区、接码/开户用途、手机卡槽形态、激活偏好与预算筛选英/港/美实体卡 | [开始 30 秒选卡](https://getgiffgaff.com/tools/sim-selector/?utm_source=dist_github) |
| 3 | **giffgaff eSIM 与机型区域兼容性检测** | 下单或换 eSIM 前精确核查机型与销售地区（含**国行 iPhone Air 纯 eSIM 无卡槽限制**与美版无卡槽机型） | [核查机型支持](https://getgiffgaff.com/tools/esim-compatibility/?utm_source=dist_github) |
| 4 | **英国邮编 BS 7666 格式校验与激活辅助** | 本地校验英国 Postcode 标准语法（如 `SW1A 1AA`）与合规地址填写边界，避免激活表单格式报错 | [校验英国邮编](https://getgiffgaff.com/tools/uk-postcode/?utm_source=dist_github) |
| 5 | **giffgaff G0 / G2 现金总成本计算器** | 单路径对比 G2 成品卡（`¥218`）、G0+`£10` 套装（`¥248`）与 G0 白卡（`¥89`）的人民币现金支出与英镑余额 | [对比 G0 vs G2](https://getgiffgaff.com/tools/g0-g2-total-cost/?utm_source=dist_github) |
| 6 | **中国大陆漫游 PAYG 资费试算器** | 按官方费率（发短信 `30p`/条、流量 `20p`/MB、通话 `£1`/分钟、收短信免费）对比按量扣费与旅行流量包 | [试算漫游话费](https://getgiffgaff.com/tools/china-roaming-cost/?utm_source=dist_github) |
| 7 | **英国 O2 网络覆盖与中国漫游信号排查** | 核查英国 O2 宿主网络路由，生成分系统（iOS/安卓）中国移动/中国联通手动选网与防偷跑设置清单 | [排查漫游信号](https://getgiffgaff.com/tools/network-coverage-checker/?utm_source=dist_github) |
| 8 | **giffgaff 2026 停机风险与备选卡诊断** | 区分 6 个自然月休眠回收与 Term 2.9 长期海外漫游风控，给出 30 天 PAC 转网与 90 天退款救援路径 | [运行停机诊断](https://getgiffgaff.com/tools/disconnection-risk-check/?utm_source=dist_github) |
| 9 | **第 5 个月 `.ics` 保号日历提醒生成器** | 核验有效计费保号动作，一键导出第 5 个自然月本地 `.ics` 日历提醒（兼容 Apple / Google / Outlook） | [导出 `.ics` 日历](https://getgiffgaff.com/tools/keep-number-reminder/) |
| 10 | **giffgaff 官方 APN 配置生成与手动选网助手** | 本地生成官方 Internet APN 参数（`giffgaff.com` / `gg` / `p` / MCC `234` / MNC `10`）及中/英/欧手动选网步骤 | [生成 APN 参数](https://getgiffgaff.com/tools/apn-config-generator/?utm_source=dist_github) |
| 11 | **英国 `+44` 号码格式化与官方短码速查** | 本地转换 `07xxx`、`+44 7xxx` 与 E.164 标准格式（防多填 `0` 收不到码），附 `*100#`、`43430`、`43431`、`1626`、`65075` 速查 | [转换 `+44` 格式](https://getgiffgaff.com/tools/uk-number-formatter/?utm_source=dist_github) |
| 12 | **离线 ICCID 与 32 位 EID 解码校验器** | 纯本地 Luhn 校验 18–20 位 SIM 卡 ICCID 并识别英/港/美运营商号段，GSMA SGP.22 Mod-97 校验 32 位 eSIM EID | [离线解码 ICCID/EID](https://getgiffgaff.com/tools/iccid-eid-decoder/?utm_source=dist_github) |

### 7.2 2026–2027 真实实体卡应用场景速查表

| 高频场景 | 为什么优先选英国 `+44` 真实实体卡 | 实操避坑与客观边界 | 专项指南直达 |
| :--- | :--- | :--- | :--- |
| **AI 与开发者账号验证**<br>*(OpenAI Codex / ChatGPT、Claude / Claude Code、Gemini / AI Studio、X / Grok Bot、Meta Muse、Cursor、GitHub)* | 归属英国实体移动网（Virgin Media O2 MVNO 原生号段，非 VoIP 虚拟号），可避开 Google Voice、TextNow 及共享接码平台常见的 VoIP 号段秒拒。 | **任何实体卡均不承诺无条件过审**：各平台会独立审查 IP 纯净度、浏览器环境与账单地区；注册通过当天务必立刻绑定 **TOTP 验证器（Authenticator）或 Passkey**。 | [2027 五大 AI 平台 2FA 矩阵](https://getgiffgaff.com/guides/ai-account-2fa-uk-sim-matrix-2027/?utm_source=dist_github) · [Codex 验证排障](https://getgiffgaff.com/guides/codex-phone-verification/?utm_source=dist_github) · [Claude 验证指南](https://getgiffgaff.com/guides/claude-phone-verification/?utm_source=dist_github) · [Grok / Muse 验证](https://getgiffgaff.com/guides/grok-bot-x-meta-muse-phone-verification-2027/?utm_source=dist_github) |
| **跨境金融、收款与数字银行**<br>*(Wise、Stripe、PayPal、Airwallex、iFast 奕丰环球银行、N26、香港钱包)* | 独享实体号码归个人长期持有，`£0` 月租按量模式（年均保号约 `60p`）适合长期接收银行 2FA 短信与风控通知，避免二手共享号撞号。 | 填表时必须**去掉英国本地前缀 `0`**（`07123456789` → `+44 7123456789`）；涉及大额资金账户严禁把单一海外漫游卡当唯一恢复手段，建议配齐 App 令牌 + 第二张备用卡。 | [Wise / PayPal / Stripe 指南](https://getgiffgaff.com/guides/giffgaff-wise-paypal-uk-stripe/?utm_source=dist_github) · [Airwallex / Mercury / Revolut](https://getgiffgaff.com/guides/cross-border-business-airwallex-mercury-revolut-sim/?utm_source=dist_github) · [iFast 与 N26 开户](https://getgiffgaff.com/blog/giffgaff-ifast-n26/?utm_source=dist_github) |
| **英国留学行前准备与落地衔接**<br>*(学校 Portal、签证/住宿联系、希思罗落地即联网)* | 出发前在国内即可拿到真实可用的 `+44` 手机号写入申请表与银行预约；落地英国后可在同一账号内直接加购英国月度流量套餐（Plan）。 | 在国内停留期间务必选 `Pay As You Go`（0 月租充 Credit），**切勿提前几个月开英国月度 Plan**；起飞当天或落地希思罗后再开启英国本地套餐。 | [英国留学行前已激活卡指南](https://getgiffgaff.com/guides/uk-study-pre-departure-giffgaff-activated-sim/?utm_source=dist_github) · [希思罗机场落地联网](https://getgiffgaff.com/guides/uk-sim-at-heathrow/?utm_source=dist_github) · [离英回国前 PAC 保号](https://getgiffgaff.com/guides/keep-uk-number-before-leaving-uk-port-to-giffgaff-pac/?utm_source=dist_github) |
| **国行 iPhone / 安卓双卡防扣费**<br>*(含国行 iPhone Air 纯 eSIM 硬件边界)* | 国行无锁实体双卡手机插卡即连中国移动/中国联通，国内收短信 `£0` 免费，无需折腾 Wi-Fi Calling。 | 插卡 30 秒内必关 **3 大隐形扣费源**：① 数据漫游与“允许切换蜂窝数据”（防 `20p/MB` 偷跑）；② iPhone 信息与 FaceTime 取消勾选 `+44`（防每次 `30p` 静默国际激活短信）；③ 境外语音信箱（防漏接来电转信箱 `£1/分钟`）。**注：国行 iPhone Air 无实体卡槽且受限于大陆 eSIM 规范，不可插实体卡或写卡器，切勿尝试违规绕过地理围栏，建议配一台无锁备用实体卡槽手机。** | [插卡后必做 4 件事](https://getgiffgaff.com/blog/giffgaff-after-activation/?utm_source=dist_github) · [iMessage 静默扣 30p 修复](https://getgiffgaff.com/guides/uk-number-imessage-activation-deduction-fix/?utm_source=dist_github) · [国行 iPhone Air 海外卡指南](https://getgiffgaff.com/guides/iphone-air-china-esim-overseas-sim-guide/?utm_source=dist_github) |

### 7.3 透明成本对比表 —— 英国 4 款 + 港美 6 款精选

> **币种与定价主体分离说明**：`getgiffgaff.com` 当前公开展示 **英国 4 款 + 港美 6 款精选**（所有在售批次与现货请付款前经企业微信 1 对 1 书面确认）。下表中的 **人民币（`¥`）价格** 均为独立第三方站点 [getgiffgaff.com/shop/](https://getgiffgaff.com/shop/?utm_source=dist_github) 的零售参考价（无自动购物车，付款前经企业微信 1 对 1 书面确认批次与现货；实体卡国内顺丰/中通运费按收货省份另行确认，**纯电子充值券 0 运费**），与英国 giffgaff 官方收取的 **英镑（`£`）** 话费充值/套餐、美国 ENC 官方收取的 **美元（`$`）** 套餐严格分离。

| 核心方案 / SKU | 人民币零售参考价 (`getgiffgaff.com`) | 是否已含运营商首充话费余额？ | 是否需要自备外币 3DS 银行卡？ | 适用人群与核心差异 | 规格与测算入口 |
| :--- | :--- | :--- | :---: | :--- | :--- |
| **G2 已开通含余额成品卡**<br>*(发前核验余额 · 需交接账户)* | **¥218** *(+ 国内快递费)* | **已含** — 已开通，发前逐卡核验实际余额（价目列约 `£10–£14`）与激活日期 | **不需要** | 希望省去新卡激活步骤的用户；下单前先核对实际余额与激活日，到手按 4 步完成账户移交 | [G2 详情页](https://getgiffgaff.com/shop/giffgaff-g2/?utm_source=dist_github) · [无外币卡算账对比](https://getgiffgaff.com/guides/buy-giffgaff-without-foreign-credit-card/?utm_source=dist_github) |
| **G0 白卡 + `£10` 官方电子券套装**<br>*(本人首封邮箱激活)* | **¥248** *(+ 国内快递费)*<br>*(`¥89` 白卡 + `¥159` 电子券)* | **含 1 张 `£10` 电子券** — 快递寄卡、企业微信另发 16 位码，两件齐后再看官方激活页付款选项 | **按激活页选项核对** | 希望本人开户且已核对激活页兑换条件的用户；若用券买套餐须确保券面额足够 | [G0+£10 套装页](https://getgiffgaff.com/shop/giffgaff-g0-voucher-combo/?utm_source=dist_github) · [3DS 拒付急救](https://getgiffgaff.com/guides/giffgaff-china-bank-3ds-activation-failed/?utm_source=dist_github) |
| **G0 未激活空白实体卡**<br>*(仅含卡费 · 运费另计)* | **¥89** *(+ 国内快递费)* | **不含** — 新号按官方页面选择套餐或充 Credit（最低 `£10`）；老号普通换卡无需重复付费（已报失进入官方补发先查原账号） | **按官方页面选择** | 希望用本人邮箱自助开户，或老号实体卡损坏/换机需做普通 **SIM Swap 换卡** 的用户 | [G0 白卡页](https://getgiffgaff.com/shop/giffgaff-g0/?utm_source=dist_github) · [白卡 vs 成品卡横评](https://getgiffgaff.com/guides/giffgaff-blank-sim-vs-activated-sim/?utm_source=dist_github) |
| **`£10` 官方 16 位电子充值券**<br>*(纯数字发码 · 0 运费)* | **¥159** *(0 运费)* | **券面 `£10`** — 已有号码在 `giffgaff.com/buy/redeem` 兑入 Credit，新卡先核对激活页是否支持用券 | **不适用于已扣款待查场景** | 已有号码需加余额，或已确认新卡付款页支持用券的用户；已有券先查原订单，勿重复购买 | [£10 充值券页](https://getgiffgaff.com/shop/giffgaff-voucher/?utm_source=dist_github) · [充值券使用教程](https://getgiffgaff.com/guides/giffgaff-topup-voucher/?utm_source=dist_github) |
| **美国 ENC Mobile 原生 `+1` 实体卡**<br>*(Apple iPhone 专项款)* | **¥149** *(+ 国内快递费)* | **分离计费** — 运营商美元月租/充值按 ENC Mobile 官方规则另计 | **按运营商规则** | 需要美国原生 `+1` 实体号（T-Mobile US 网络）开 Wi-Fi Calling 接美区银行/券商/AI 验证码；**仅限无锁 Apple iPhone + 真实合规美国 E911 地址** | [美国 ENC 页](https://getgiffgaff.com/shop/us-enc/?utm_source=dist_github) · [ENC vs Tello 成本对比](https://getgiffgaff.com/guides/enc-mobile-vs-tello-us-sim-cost/?utm_source=dist_github) |

- **后续保号运营商资费参考（giffgaff PAYG）**：`£0` 月租；每 5 个自然月发 1 条普通国际蜂窝短信（按 `£0.30`/条计算，发 2 条合计约 `£0.60`，实际以官方实时漫游资费为准）。可用 [G0 / G2 现金总成本计算器](https://getgiffgaff.com/tools/g0-g2-total-cost/?utm_source=dist_github) 自填运费与使用频率试算。

### 7.4 延伸双语教程与官方权威链接

- **12 款免登录浏览器工具总入口**：[中文工具中心 (`/tools/`)](https://getgiffgaff.com/tools/?utm_source=dist_github) · [English Tools Hub (`/en/tools/`)](https://getgiffgaff.com/en/tools/?utm_source=dist_github)
- **英 / 港 / 美 / 新海外保号卡横评中心**：[海外手机卡对比中心 (`/compare/`)](https://getgiffgaff.com/compare/?utm_source=dist_github) · [英国 4 款 + 港美 6 款精选对比矩阵](https://getgiffgaff.com/guides/sim-compare-matrix/?utm_source=dist_github)
- **中文全量教程 / QA / 透明参考目录（英国 4 款 + 港美 6 款精选）**：[教程总目录 (`/guides/`)](https://getgiffgaff.com/guides/?utm_source=dist_github) · [问答中心 (`/qa/`)](https://getgiffgaff.com/qa/?utm_source=dist_github) · [商城参考目录 (`/shop/`)](https://getgiffgaff.com/shop/?utm_source=dist_github) · [企业/团队采购说明 (`/enterprise/`)](https://getgiffgaff.com/enterprise/?utm_source=dist_github)
- **姊妹开源仓库**：[siuserxiaowei/giffgaff-keep-number-guide（保号与日常排障全书）](https://github.com/siuserxiaowei/giffgaff-keep-number-guide)
- **英国 giffgaff 官方权威页面**：[官方激活页](https://www.giffgaff.com/activate) · [官方漫游资费查询](https://www.giffgaff.com/roaming-charges) · [官方帮助中心](https://help.giffgaff.com/) · [官方服务条款 Terms](https://www.giffgaff.com/boiler-plate/terms)

## 已核验开源数据集（`datasets/`）

本仓库在 [`datasets/`](datasets/README.md) 目录公开了 5 份独立调研与横向对比数据集（附官方运营商/厂商文档溯源链接）：

- [`datasets/README.md`](datasets/README.md) — 公开研究数据集索引
- [`datasets/01-iphone-esim-regions.md`](datasets/01-iphone-esim-regions.md) — 42 个地区版本 iPhone eSIM 兼容性与卡槽规格
- [`datasets/02-uk-sim-seven-brands.md`](datasets/02-uk-sim-seven-brands.md) — 英国 7 大主流运营商 SIM 套餐与欧盟漫游对比
- [`datasets/03-giffgaff-roaming-five-destinations.md`](datasets/03-giffgaff-roaming-five-destinations.md) — giffgaff 五大海外目的地漫游资费拆解
- [`datasets/04-uk-banking-sms-app-triage.md`](datasets/04-uk-banking-sms-app-triage.md) — 英国银行（HSBC / Monzo / Chase UK）短信、App 与设备验证排障
- [`datasets/05-four-sims-360-day-cost.md`](datasets/05-four-sims-360-day-cost.md) — SoSIM / Club Sim / Ultra PayGo / giffgaff 360 天成本模型

## 开源许可

MIT License，详见 [LICENSE](LICENSE)。
