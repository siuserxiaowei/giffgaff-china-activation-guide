# UK giffgaff SIM Card China Activation, £3 Plan vs PAYG, 3DS Fix & Keep-Number Guide (2026)

[中文文档 (Chinese Guide)](README.zh.md) · [11 Free Zero-Login Browser Tools](https://getgiffgaff.com/en/tools/) · [£3 Plan vs 60p/yr PAYG](https://getgiffgaff.com/en/guides/giffgaff-3-pound-plan-china-keep-number/) · [2026 Disconnection Risk Check](https://getgiffgaff.com/tools/disconnection-risk-check/) · [Keep-Number `.ics` Reminder](https://getgiffgaff.com/tools/keep-number-reminder/) · [Network Coverage Checker](https://getgiffgaff.com/tools/network-coverage-checker/)

> **Independent Community Resource**: Maintained by [getgiffgaff.com](https://getgiffgaff.com/), an independent third-party UK SIM guide and free zero-login browser tools hub. **Not affiliated with giffgaff Ltd.** Always verify current tariffs, roaming policies, PAC port-out rules, and refund windows on [giffgaff.com](https://www.giffgaff.com/) and [help.giffgaff.com](https://help.giffgaff.com/).

A practical, developer-friendly guide and zero-dependency `.ics` reminder generator for activating a white/blank SIM, troubleshooting 3DS declines, comparing £3/mo plans vs PAYG, checking eSIM/postcode/network rules, and keeping a **UK giffgaff physical SIM or eSIM** alive while roaming in mainland China or overseas.

---

## 2026-12 Update: giffgaff £3/mo Plan vs £0/mo PAYG (60p/Year)

Before activating from China, do **not** confuse UK monthly rolling plans with Pay-As-You-Go credit. Monthly plan allowances only cover UK and eligible EU roaming — they do **not** cover China roaming:

| Comparison | £3/mo Plan | £0/mo PAYG (Credit Only) |
| :--- | :--- | :--- |
| **Annual Keep-Number Cost** | **£36 / year** (recurring monthly charge) | **~£0.60 / year** (1 outbound SMS at £0.30 every 5–6 months) |
| **Receive SMS in China** | Free (while paying £3/mo) | **Free (£0)**, zero monthly fee |
| **Included Data/Calls in China** | ❌ Not usable in China (extra PAYG Credit still required) | Pay only for what you use (keep Data Roaming OFF) |
| **£10 Initial Top-Up Lifespan** | ~3 months | Multi-year for OTP/keep-number use |
| **Recommended For** | Light local UK / EU users | **China & overseas keep-number / SMS verification** |

Full breakdown & how to cancel an unintended monthly plan:
- English Guide: [giffgaff £3/mo Plan vs £0/mo PAYG (60p/Year)](https://getgiffgaff.com/en/guides/giffgaff-3-pound-plan-china-keep-number/)
- 中文指南：[giffgaff £3 套餐国内保号避坑 vs £0 PAYG 对比](https://getgiffgaff.com/guides/giffgaff-3-pound-plan-china-keep-number/)

---

## 11 Free Zero-Login Browser Tools

All utilities run client-side with zero account registration: [English Tools Hub](https://getgiffgaff.com/en/tools/) · [中文工具合集](https://getgiffgaff.com/tools/)

| Tool | Purpose | Direct Link |
| :--- | :--- | :--- |
| **2026 Disconnection Risk & Backup SIM Diagnostic** | Distinguish 6-calendar-month inactivity from 2026 extended overseas roaming disconnections & pick safer backups | [Open Diagnostic](https://getgiffgaff.com/tools/disconnection-risk-check/) |
| **5th-Month `.ics` Calendar Reminder** | Export a 5th-month calendar reminder before the 6-calendar-month inactivity cutoff | [Generate `.ics`](https://getgiffgaff.com/tools/keep-number-reminder/) |
| **24-Model eSIM & China iPhone Air Checker** | Check 24 mainstream phones including China-mainland iPhone Air eSIM-only caveats | [Check Compatibility](https://getgiffgaff.com/tools/esim-compatibility/) |
| **30-Second Overseas SIM Selector** | Compare UK, US, HK, and NZ low-cost keep-number SIM options for OTPs and long-term roaming | [Launch Selector](https://getgiffgaff.com/tools/sim-selector/) |
| **China Roaming PAYG Calculator** | Estimate Pay-As-You-Go costs for SMS, calls, and accidental data roaming in China | [Calculate Costs](https://getgiffgaff.com/tools/china-roaming-cost/) |
| **UK Postcode Syntax Validator** | Validate UK postcode syntax (e.g., `SW1A 1AA`) before submitting activation forms | [Validate Postcode](https://getgiffgaff.com/tools/uk-postcode/) |
| **G0 / G2 Cash Cost Calculator** | Compare total cash cost of unactivated white SIM (G0) vs pre-activated SIM (G2) paths | [Compare G0 vs G2](https://getgiffgaff.com/tools/g0-g2-total-cost/) |
| **UK O2 & China Roaming Network Coverage Checker** | Check UK O2 bands, China Mobile / China Unicom roaming compatibility, and manual network selection tips | [Check Coverage](https://getgiffgaff.com/tools/network-coverage-checker/) |
| **UK Number Formatter & Short-Code Cheat Sheet** | Convert `+44` / `07` / E.164 formats and copy official USSD/SMS codes (`*100#`, `43430`, `65075`, `1616`) | [Format Number](https://getgiffgaff.com/tools/uk-number-formatter/) |
| **giffgaff APN Config Generator** | One-click `giffgaff.com` APN setup fields for iPhone, Samsung, Pixel, Xiaomi, and Huawei | [Generate APN](https://getgiffgaff.com/tools/apn-config-generator/) |
| **China Phone Overseas SIM/eSIM Checker (140+ Models)** | Check physical SIM slot vs eSIM adapter requirements across 140+ mainland China phone models | [Check Phone](https://getgiffgaff.com/tools/china-phone-sim-compatibility/) |

---

## Why Developers & Global Users Use giffgaff in China

- **Genuine UK `+44` mobile number** (O2 MVNO, non-VoIP) widely used for overseas apps, developer platforms, and international banking workflows (always verify individual bank/platform policies).
- **Zero monthly fee** when activated on **Pay As You Go (Credit only)** — no recurring monthly plan required.
- **Free incoming SMS while roaming in China** (connects to China Mobile / China Unicom).
- **6-calendar-month retention rule**: At least 1 chargeable activity or top-up every 6 calendar months prevents inactivity recycling (note: also review 2026 extended overseas roaming rules below).

---

## Quick Roaming Tariff Overview (Outside UK & EU)

| Action | Pay As You Go Rate (China Roaming) | Practical Tip |
| :--- | :--- | :--- |
| **Receive SMS** | **Free (£0)** | Works for OTP / verification codes (does **not** reset 6-month inactivity clock) |
| **Send SMS** | £0.30 / text | Cheapest way to trigger a chargeable event |
| **Make / Receive Calls** | £1.00 / min | Avoid answering roaming calls |
| **Mobile Data** | £0.20 / MB | **Disable Data Roaming immediately before inserting the SIM** |

Estimate your exact roaming spend with the [China Roaming PAYG Calculator](https://getgiffgaff.com/tools/china-roaming-cost/).

---

## Step-by-Step Activation from China (2026-12 Updated)

> **Important**: Complete online activation and top-up **before** inserting the SIM card into your phone.

1. **Check carrier lock, eSIM caveats & white-SIM readiness**: Ensure your phone is SIM-unlocked (iOS: *Settings → General → About → Carrier Lock → No SIM restrictions*). If planning to use eSIM—especially on a **China-mainland iPhone Air (eSIM-only caveat)** or dual-SIM mainland iPhone—check the [24-Model eSIM Compatibility Checker](https://getgiffgaff.com/tools/esim-compatibility/) first.
2. **Open the official activation page**: Go to `https://www.giffgaff.com/activate` in a clean browser session and enter the **6-digit activation code** (or 13/16-digit serial number on the back of the SIM — see [6-Digit Activation Code Guide (ZH)](https://getgiffgaff.com/guides/giffgaff-white-sim-6-digit-activation-code/)).
3. **Register with a permanent email & valid UK postcode format**:
   - Use an email you will always have access to — giffgaff relies on email OTP for account security and SIM/eSIM swaps.
   - Validate UK postcode formatting beforehand using the [UK Postcode Syntax Validator](https://getgiffgaff.com/tools/uk-postcode/).
4. **Choose Pay As You Go (Zero Monthly Fee)**:
   - Scroll to the bottom of the plan selection page and choose **Pay as you go / No monthly plan** (skip the £3/mo and other monthly rolling plans).
5. **Top up £10 minimum — China Bank Card 3DS Decline Fix**:
   - Pay with an international 3DS-enabled Visa / MasterCard.
   - **China bank card 3DS declined?** Stop retrying repeatedly (which can trigger anti-fraud locks). Instead, switch to an official **16-digit £10 giffgaff Top-up Voucher** via `Redeem a top-up voucher`.
   - Full walkthrough: [giffgaff 3DS Payment Failed & Voucher Fix (EN)](https://getgiffgaff.com/en/guides/giffgaff-3ds-payment-failed-voucher-fix/) · [国内银行卡 3DS 激活失败解决指南 (ZH)](https://getgiffgaff.com/guides/giffgaff-china-bank-3ds-activation-failed/).
   - Curious about the £5 referral bonus on blank SIMs? Read [Blank SIM First £10 Top-Up & £5 Bonus Rules (ZH)](https://getgiffgaff.com/guides/giffgaff-blank-sim-first-topup-5-pound-bonus/).
6. **Insert SIM & wait for signal**: Once your `+44` number is assigned, insert the SIM, disable **Data Roaming**, and wait 1–5 minutes to register on China Mobile or China Unicom.

---

## 2026 Roaming Risk, Low-Cost Alternatives & Banking Guides

### Distinguish Inactivity vs Extended Overseas Roaming
- **6-Calendar-Month Inactivity**: Preventable with 1 chargeable SMS, call, or top-up every 5 months.
- **2026 Extended Overseas Roaming Disconnection**: Numbers living permanently outside the UK may still face roaming disconnection warnings even if kept active via SMS.
- Run a quick self-check: **[2026 Disconnection Risk & Backup SIM Diagnostic](https://getgiffgaff.com/tools/disconnection-risk-check/)**.

### Official Rescue Windows & Safer Multi-Country Backups
- **30-Day PAC Port-Out Window**: Request a PAC code (valid for 30 days) while still eligible to move your `+44` number to another UK network.
- **90-Day Eligible Credit Refund Window**: Contact a giffgaff Agent within 90 days of deactivation to request a refund of eligible unused PAYG credit.
- **2026 Low-Cost Keep-Number Comparison (UK giffgaff vs NZ One NZ 360-Day vs US ENC)**:
  - [English Comparison](https://getgiffgaff.com/en/guides/low-cost-keep-number-sim-giffgaff-one-nz-enc/) · [中文横评](https://getgiffgaff.com/guides/low-cost-keep-number-sim-giffgaff-one-nz-enc/)
- **Singapore Bank Account Phone Number (OCBC / DBS / UOB Digital Token)**:
  - [2026 Singapore Bank Account Phone Number Guide (ZH)](https://getgiffgaff.com/guides/singapore-bank-account-phone-number-2026/)
- **Overseas Roaming Disconnection Backup Alternatives**:
  - [2026 Overseas Roaming Disconnection & Backup Alternatives (EN)](https://getgiffgaff.com/en/guides/giffgaff-overseas-roaming-disconnection-alternatives-2026/) · [30-Second Overseas SIM Selector](https://getgiffgaff.com/tools/sim-selector/)

---

## White-SIM & Troubleshooting Checklist

### White-SIM Deep-Dive Guides (ZH)
- [Blank SIM (G0) vs Pre-Activated SIM (G2)](https://getgiffgaff.com/guides/giffgaff-blank-sim-vs-activated-sim/)
- [Official Free SIM Not Arrived in China — Troubleshooting](https://getgiffgaff.com/guides/giffgaff-free-sim-not-arrived-china/)
- [White SIM 6-Digit Activation Code & Serial Lookup](https://getgiffgaff.com/guides/giffgaff-white-sim-6-digit-activation-code/)
- [Blank SIM First £10 Top-Up & £5 Bonus Credit Rules](https://getgiffgaff.com/guides/giffgaff-blank-sim-first-topup-5-pound-bonus/)

### No Service / Cannot Register on Network
- Confirm the £10 top-up succeeded and a UK number is assigned in your dashboard.
- Check local roaming bands via the [Network Coverage Checker](https://getgiffgaff.com/tools/network-coverage-checker/), then turn off **Automatic Network Selection** and manually choose **China Mobile** or **China Unicom**.
- Toggle Airplane Mode on/off or reboot once.
- Full checklist: [No-Signal & Roaming Troubleshooting](https://getgiffgaff.com/guides/4-signal/).

### Not Receiving SMS Verification Codes
- Drop the leading `0` when entering your UK number internationally (`07123456789` → `+44 7123456789`).
- Check your phone's built-in spam/overseas SMS filter (common on mainland Android ROMs).
- Remember: **receiving SMS does NOT reset the 6-calendar-month inactivity clock**.

### eSIM vs Physical SIM in China
- giffgaff **does not issue static QR codes** for eSIM; provisioning happens inside the official giffgaff App on supported unlocked devices.
- China-mainland models (including the **China-mainland iPhone Air eSIM-only caveat**) have regional eSIM provisioning restrictions — always verify before switching with the [24-Model eSIM Compatibility Checker](https://getgiffgaff.com/tools/esim-compatibility/) and [eSIM Guide](https://getgiffgaff.com/more/03-esim/).

---

## Built-in Tool: 5th-Month Keep-Number `.ics` Calendar Generator

giffgaff recycles inactive numbers after **6 calendar months** (permanent and non-recoverable). This repo includes a zero-dependency Python 3 script to generate a calendar reminder (`.ics`) set to **150 days (5th month)** after your last chargeable action.

### Usage

```bash
python3 scripts/generate_reminder_ics.py --last-activity 2026-12-05 --remind-days 150 --output giffgaff-reminder.ics
```

Options:
- `--last-activity YYYY-MM-DD`: Date of your last chargeable SMS, call, or top-up (defaults to today).
- `--remind-days N`: Days after last activity to trigger the reminder (default: `150`, giving a ~30-day safety buffer before the 6-calendar-month deadline).
- `--number "+447xxxxxxxxx"`: Optional label included in the calendar event description.
- `--output PATH`: Output `.ics` filename (default: `giffgaff-keep-number-reminder.ics`).

Prefer a browser-based calculator with no command line needed? Use the free zero-login web tool at **[getgiffgaff.com/tools/keep-number-reminder/](https://getgiffgaff.com/tools/keep-number-reminder/)**.

---

## Additional Resources

- **All 11 Free Browser Tools (EN / ZH)**: [getgiffgaff.com/en/tools/](https://getgiffgaff.com/en/tools/) · [getgiffgaff.com/tools/](https://getgiffgaff.com/tools/)
- **G0 Unactivated vs G2 Pre-Activated Cash Cost**: [G0/G2 Total Cost Calculator](https://getgiffgaff.com/tools/g0-g2-total-cost/)
- **Full Chinese Documentation & FAQ**: [getgiffgaff.com/guides/](https://getgiffgaff.com/guides/) · [getgiffgaff.com/qa/](https://getgiffgaff.com/qa/)
- **2026 Roaming Disconnection & Refund Appeal Templates**: [giffgaff Ban / Termination PAC & Credit Refund Guide](https://getgiffgaff.com/guides/giffgaff-ban-refund/)
- **Physical SIM & Digital Voucher Options**: [English Shop Hub](https://getgiffgaff.com/en/shop/) · [G2 Pre-Activated SIM (¥218)](https://getgiffgaff.com/shop/giffgaff-g2/) · [G0 + £10 Official Voucher Combo (¥248)](https://getgiffgaff.com/en/shop/giffgaff-g0-voucher-combo/)

## License

MIT License. See [LICENSE](LICENSE).
