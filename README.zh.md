# 2026 英国 giffgaff 实体 SIM 卡国内激活、漫游与 180 天保号指南

[English Version](README.md) · [在线 180 天保号提醒器 (`.ics`)](https://getgiffgaff.com/tools/keep-number-reminder/) · [中国漫游资费试算](https://getgiffgaff.com/tools/china-roaming-cost/) · [eSIM 兼容性检测](https://getgiffgaff.com/tools/esim-compatibility/)

> **独立声明**：本项目由独立第三方中文指南站 [getgiffgaff.com](https://getgiffgaff.com/) 维护，非英国 giffgaff 官方组织。最新资费与政策请以 [giffgaff.com](https://www.giffgaff.com/) 官方公告为准。

---

## 一、国内激活核心步骤（防踩坑）

> ⚠️ **先激活充值，拿到 `+44` 号码后再插卡。**

1. 确认手机无运营商网络锁；
2. 打开官方激活页 `https://www.giffgaff.com/activate`，输入 6 位激活码（或背面 13/16 位串码）；
3. 绑定长期可用的邮箱（后续登录/换卡都需要邮箱验证码）；
4. **选套餐页面拉到底部**，选择 `Pay as you go`（0 月租按量计费，不要选月度套餐）；
5. 首次激活最低充值 **£10**（可用实体 Visa/MasterCard，若遇到 3DS 拒付可改用 16 位官方充值券 `Voucher`）；
6. 拿到号码后再插卡，并**立即关闭该卡的数据漫游**。

- 详细图文激活教程：[getgiffgaff.com/guides/2-activate/](https://getgiffgaff.com/guides/2-activate/)
- 充值券与代充说明：[getgiffgaff.com/guides/4-recharge-service/](https://getgiffgaff.com/guides/4-recharge-service/)
- 无信号/收不到短信排查：[getgiffgaff.com/guides/4-signal/](https://getgiffgaff.com/guides/4-signal/)
- 新卡 G0 与成品卡 G2 总成本试算：[getgiffgaff.com/tools/g0-g2-total-cost/](https://getgiffgaff.com/tools/g0-g2-total-cost/)

---

## 二、内置命令行工具：生成 180 天保号 `.ics` 日历提醒

giffgaff 要求每 **180 天** 至少有一次计费行为（发短信、通话或充值），**仅免费收短信不重置计时**。

```bash
python3 scripts/generate_reminder_ics.py --last-activity 2026-11-21 --remind-days 150 --output giffgaff-reminder.ics
```

将生成的 `.ics` 文件导入 Apple 日历 / Google 日历 / Outlook 即可自动提前提醒。也可以直接使用免安装的网页版工具：[getgiffgaff.com/tools/keep-number-reminder/](https://getgiffgaff.com/tools/keep-number-reminder/)。

---

## 三、更多文档与常见问题

- [完整中文教程目录](https://getgiffgaff.com/guides/)
- [常见问题 QA 中心](https://getgiffgaff.com/qa/)
- [国内现货实体卡与充值券说明](https://getgiffgaff.com/shop/)
