# UK giffgaff SIM China Activation, 3DS Fix, Roaming & Keep-Number Guide (2026–2027 Flagship Edition)

[![Updated](https://img.shields.io/badge/Updated-2026--12%20%7C%202027%20Ready-0f766e)](https://getgiffgaff.com/en/)
[![Zero-Login Tools](https://img.shields.io/badge/Browser%20Tools-12%20Free%20%26%20Offline--First-1d4ed8)](https://getgiffgaff.com/en/tools/?utm_source=dist_github)
[![Python Script](https://img.shields.io/badge/CLI%20Tool-Python%203%20Stdlib%20.ics-3776ab)](#3-built-in-cli-tool-5th-month-keep-number-ics-calendar-generator)
[![License: MIT](https://img.shields.io/badge/License-MIT-slate)](LICENSE)

**Languages**: **English** · **[简体中文 (Chinese Flagship Guide)](README.zh.md)**

**Quick Hubs**: [12 Free Browser Tools (EN)](https://getgiffgaff.com/en/tools/?utm_source=dist_github) · [12 个免费工具 (ZH)](https://getgiffgaff.com/tools/?utm_source=dist_github) · [Verified Open Datasets (`datasets/`)](datasets/README.md) · [English Guide Hub](https://getgiffgaff.com/en/) · [Sibling Repo: Keep-Number & Troubleshooting Manual](https://github.com/siuserxiaowei/giffgaff-keep-number-guide)

### 🧰 Top 3 Free Browser Tools (100% Client-Side · Zero PII)

All tools run locally inside your browser — no account, no upload, no phone number or ICCID stored:

| Tool | What it checks | Open |
| :--- | :--- | :--- |
| **China Phone SIM Compatibility Checker** | 30-second check for mainland-China / HK / US handsets across physical SIM & eSIM (incl. China iPhone Air eSIM-only edge case) | [Open tool](https://getgiffgaff.com/en/tools/china-phone-sim-compatibility/?utm_source=dist_github) |
| **Offline ICCID / EID Decoder** | Decodes 18–20-digit ICCID (Luhn) and validates 32-digit eSIM EID (GSMA SGP.22 ISO 7064 Mod-97) offline | [Open tool](https://getgiffgaff.com/en/tools/iccid-eid-decoder/?utm_source=dist_github) |
| **5th-Month Keep-Number Calendar (.ics)** | Enter your last chargeable activity date and export an `.ics` reminder before the 6-calendar-month dormancy window | [Open tool](https://getgiffgaff.com/en/tools/keep-number-reminder/?utm_source=dist_github) |

> Full 12-tool directory: [English Tools Hub](https://getgiffgaff.com/en/tools/?utm_source=dist_github). Prefer CLI? Use the bundled zero-dependency Python `.ics` script in Section 3 below.

> **Independent Third-Party Disclosure**: Maintained by [getgiffgaff.com](https://getgiffgaff.com/), an independent third-party bilingual UK/HK/US SIM reference, zero-login browser tools hub, and physical SIM / official voucher retail support site. **Not affiliated with, endorsed by, or acting on behalf of giffgaff Ltd., Virgin Media O2, China Telecom Americas (ENC Mobile), or any telecom carrier.** Always verify live carrier tariffs, Term 2.9 roaming rules, PAC port-out eligibility, and credit refund policies directly on [giffgaff.com](https://www.giffgaff.com/) and [help.giffgaff.com](https://help.giffgaff.com/).

A developer-grade, zero-fluff reference manual and zero-dependency `.ics` calendar generator for activating a **UK `+44` giffgaff physical SIM or eSIM** outside the UK, resolving mainland China bank card 3DS2 declines via official 16-digit vouchers, preventing silent Pay-As-You-Go (PAYG) balance drains, and maintaining long-term number health in **2026–2027**.

---

## Table of Contents

- [1. 60-Second Activation Quickstart & China Bank Card 3DS2 Decline Fix](#1-60-second-activation-quickstart--china-bank-card-3ds2-decline-fix)
- [2. China Mainland PAYG Roaming Tariffs & 30-Second Anti-Drain Setup](#2-china-mainland-payg-roaming-tariffs--30-second-anti-drain-setup)
- [3. Built-in CLI Tool: 5th-Month Keep-Number `.ics` Calendar Generator](#3-built-in-cli-tool-5th-month-keep-number-ics-calendar-generator)
- [4. G2 Pre-Activated SIM: 4-Step Account Ownership Handover SOP](#4-g2-pre-activated-sim-4-step-account-ownership-handover-sop)
- [5. Pitfalls, Carrier Rules & Strict Compliance Boundaries](#5-pitfalls-carrier-rules--strict-compliance-boundaries)
- [6. Signal, SMS OTP, eSIM & SIM Swap Troubleshooting](#6-signal-sms-otp-esim--sim-swap-troubleshooting)
- [7. Resource Appendix: 12 Browser Tools, 2026–2027 Use Cases & Transparent SKU Reference](#7-resource-appendix-12-browser-tools-20262027-use-cases--transparent-sku-reference)

---

## 1. 60-Second Activation Quickstart & China Bank Card 3DS2 Decline Fix

> **Golden Rule**: Complete online activation and credit top-up **before** inserting a blank G0 SIM into your phone, and disable Data Roaming immediately upon insertion.

1. **Verify Carrier Lock & Handset Hardware**:
   - Confirm your phone is SIM-unlocked (iOS: *Settings → General → About → Carrier Lock → No SIM restrictions*).
   - Check regional SIM/eSIM constraints first using the [China Phone & Overseas SIM Compatibility Checker](https://getgiffgaff.com/en/tools/china-phone-sim-compatibility/?utm_source=dist_github) and [eSIM Compatibility Checker](https://getgiffgaff.com/en/tools/esim-compatibility/?utm_source=dist_github).
2. **Open Official Activation (`giffgaff.com/activate`)**:
   - Enter the **6-digit activation code** printed on the card carrier (or 13/19-digit SIM serial/SSN).
   - Encountering a Cloudflare `Access Denied` block from your network/VPN? Follow the [giffgaff Activate Access Denied Fix](https://getgiffgaff.com/en/guides/giffgaff-activate-access-denied-fix/).
3. **Register a Permanent Email & Valid UK Postcode Format**:
   - Bind a long-term personal email you control permanently—giffgaff uses email OTPs for login 2FA, eSIM re-issue, and SIM Swap verification.
   - Check BS 7666 postcode syntax locally (never use fake address generators) with the [UK Postcode Format Validator](https://getgiffgaff.com/en/tools/uk-postcode/?utm_source=dist_github).
4. **Select Pay As You Go (`£0`/Month — No Monthly Plan)**:
   - Scroll past the monthly UK/EU bundles to the very bottom of the plan selection screen and click **Pay as you go (`No monthly plan`)**. Monthly rolling plans do not cover China roaming and will burn out every 30 days.
5. **Complete the `£10` Minimum Top-Up — China Bank Card 3DS2 Decline Workaround**:
   - Pure China UnionPay (`62`-prefix) cards are unsupported, and mainland China dual-currency Visa/Mastercard cards frequently fail UK telecom **3-D Secure (3DS2)** verification.
   - **If your card declines once or twice, STOP retrying**—repeated failed attempts trigger bank anti-fraud holds or temporary giffgaff checkout locks.
   - **Reliable Fix**: Click **`Redeem a voucher`** on the activation checkout page (or `https://www.giffgaff.com/buy/redeem` for existing accounts) and enter an official **16-digit `£10` giffgaff Top-Up Voucher**.
   - Detailed guide: [giffgaff Payment 3DS Failed & Voucher Fix (EN)](https://getgiffgaff.com/en/guides/giffgaff-payment-3ds-failed-fix/) · [国内银行卡 3DS 拒付解决指南 (ZH)](https://getgiffgaff.com/guides/giffgaff-china-bank-3ds-activation-failed/).
6. **Insert SIM & Register on Roaming Partner**:
   - Once your `+44` number appears in your giffgaff dashboard, insert the physical SIM, turn **Data Roaming OFF**, and wait 1–5 minutes to attach to **China Mobile** or **China Unicom**.

---

## 2. China Mainland PAYG Roaming Tariffs & 30-Second Anti-Drain Setup

### Official China Roaming PAYG Benchmark Rates

| Action | China PAYG Rate | Resets 6-Month Timer? | Critical Operational Note |
| :--- | :--- | :---: | :--- |
| **Incoming SMS** | **Free (`£0`)** | ❌ **No** | Free for receiving OTPs, **never** counts as chargeable keep-alive activity |
| **Outbound Standard SMS** | **`£0.30` / text** | ✅ **Yes** | Standard keep-alive method (`1 text` every 5 months; at `30p`/text, 2 texts = `60p`—check live tariff); verify on Usage Statement |
| **Voice Calls (Make / Receive)** | **`£1.00` / min** | ✅ **Yes** | Rejecting/missing a call when voicemail is active can trigger `£1.00/min` forwarding |
| **Voicemail Retrieval (`443`)** | **`£1.00` / min** | ✅ **Yes** | Ask a giffgaff Agent to disable voicemail if roaming long-term outside the UK |
| **Mobile Data Roaming** | **`£0.20` / MB** (`~£200/GB` scale!) | ✅ **Yes** | **Keep Data Roaming OFF**; 50 MB of background sync wipes out `£10` rapidly |

### 30-Second Silent-Drain Shield (iOS & Android)

1. **Disable Data Roaming & Cellular Data Switching**: Turn off *Data Roaming* on the giffgaff SIM line AND disable *Allow Cellular Data Switching* / *Wi-Fi Assist* so your phone never falls back to `20p/MB` UK roaming data.
2. **Untick `+44` in iOS iMessage & FaceTime**: On iPhone, open *Settings → Apps → Messages → Send & Receive* (and *FaceTime*) and **uncheck your `+44` number** (or decline the carrier SMS prompt). Every silent iOS registration retry sends an international UK SMS at **`30p` per attempt** ([Full Fix](https://getgiffgaff.com/en/guides/uk-number-imessage-activation-charges/)).
3. **Prevent Voicemail Call-Forwarding Charges**: Never answer unknown roaming calls; to avoid unanswered calls routing to UK voicemail abroad, request voicemail deactivation via an official giffgaff Agent (`1626` dialing may fail or behave inconsistently on non-UK roaming towers).

---

## 3. Built-in CLI Tool: 5th-Month Keep-Number `.ics` Calendar Generator

giffgaff deactivates inactive numbers after **6 calendar months** without a qualifying chargeable event. This repository ships a zero-dependency Python 3 standard-library script (`scripts/generate_reminder_ics.py`) that generates an RFC 5545 `.ics` calendar reminder set **150 days (5th month)** after your last chargeable SMS, call, or top-up.

### CLI Usage

```bash
python3 scripts/generate_reminder_ics.py \
  --last-activity 2026-12-26 \
  --remind-days 150 \
  --number "+447700900123" \
  --output giffgaff-reminder.ics
```

### Arguments

- `--last-activity YYYY-MM-DD`: Date of your last qualifying chargeable outbound SMS, call, data session, or credit top-up (defaults to today).
- `--remind-days N`: Days after last activity to fire the alert (`1–179`, default: `150`, giving a ~30-day safety buffer before the 180-day / 6-calendar-month cutoff).
- `--number "+447xxxxxxxxx"`: Optional phone label embedded in the calendar event title for multi-SIM holders.
- `--output PATH`: Output `.ics` filename (default: `giffgaff-keep-number-reminder.ics`), compatible with Apple Calendar, Google Calendar, and Outlook.

> Prefer a browser reminder? [Generate a keep-number reminder](https://getgiffgaff.com/en/tools/keep-number-reminder/?utm_source=dist_github) and add the date to your calendar. The reminder does not confirm that your number is active.

---

## 4. G2 Pre-Activated SIM: 4-Step Account Ownership Handover SOP

If you purchase a pre-activated SIM (such as the `¥218` G2 Credit SIM) to skip activation forms and save `¥30` over the blank SIM + retail voucher path, complete these **4 mandatory security steps on Day 1** before binding any bank, AI, or social account to complete exclusive account takeover and substantially reduce seller recovery risk:

1. **Rebind Account Email**: Log in at `giffgaff.com/profile/details`, replace the initial activation email with your own permanent personal email, and verify the email OTP.
2. **Reset Account Password**: Set a unique, high-entropy password in your password manager so only you control dashboard & SIM Swap access.
3. **Audit Plan & Auto-Topup Switches**: Under *Payment details*, verify **Auto top-up = OFF**, **Recurring plan = OFF**, and confirm no third-party payment method is saved.
4. **Apply Phone Anti-Drain Settings & Export `.ics` Reminder**: Disable Data Roaming + iMessage `+44` SMS registration on your phone, check the card's original activation date, and export your 5th-month keep-number alert via the [`.ics` Keep-Number Reminder Tool](https://getgiffgaff.com/en/tools/keep-number-reminder/?utm_source=dist_github).

Full security walkthrough: [Pre-Activated giffgaff SIM Safety & 4-Step Handover Guide (ZH)](https://getgiffgaff.com/guides/giffgaff-pre-activated-sim-safety-handover/).

---

## 5. Pitfalls, Carrier Rules & Strict Compliance Boundaries

### 5.1 Six-Calendar-Month Inactivity vs Term 2.9 Extended Overseas Roaming
- **6-Calendar-Month Inactivity Rule**: Per [giffgaff's official deactivation policy](https://help.giffgaff.com/en/articles/242797-understanding-why-your-number-has-been-deactivated), you must complete at least **1 qualifying chargeable event** (outbound cellular call/SMS, chargeable data session, or credit/plan purchase) every **6 calendar months**. Passive incoming OTP texts and Wi-Fi RCS chats do **not** qualify—confirm actual `30p` balance deduction on your [Usage Statement](https://getgiffgaff.com/en/guides/giffgaff-usage-statement-balance-check/).
- **Term 2.9 Extended Roaming Policy Exposure**: Under [giffgaff Terms & Conditions](https://www.giffgaff.com/boiler-plate/terms) (Section 2.9), giffgaff services are intended primarily for UK residents with periodic travel. Numbers roaming permanently outside the UK without UK network presence carry policy-review or roaming-restriction risk **even if** 6-month SMS keep-alive texts are sent.
  - **Mitigation**: Keep PAYG credit modest (`~£10` range, avoid over-topping `£50+`), enable TOTP Authenticator / Passkeys immediately, and audit your risk profile with the [2026 Disconnection Risk & Alternatives Checker](https://getgiffgaff.com/en/tools/disconnection-risk-check/?utm_source=dist_github).

### 5.2 Post-Deactivation Rescue: 30-Day PAC & 90-Day Credit Refund Windows
- Once a giffgaff SIM is deactivated for inactivity, it **cannot be reactivated on giffgaff**, **but two official rescue windows apply**:
  1. **30-Day PAC Port-Out Window**: Eligible holders have **30 days** after deactivation to request a 9-digit **PAC (Porting Authorisation Code)** and port their `+44` number to another UK operator ([PAC Port-Out Guide](https://getgiffgaff.com/en/guides/giffgaff-pac-code-port-out-uk/)).
  2. **90-Day Eligible Airtime Credit Refund Window**: Eligible remaining PAYG Airtime Credit can be claimed for refund via a giffgaff Agent within **90 days** of deactivation (terminations for Terms/anti-fraud violations excluded).

### 5.3 Default SIM PIN (`5555`), PUK Permanent Hardware Brick & SIM Swap Hours
- **Default SIM PIN is `5555`**: Three wrong PIN entries trigger a SIM **PUK prompt**. Fetch your exact 8-digit PUK code from your giffgaff dashboard (`giffgaff.com/profile/details#puk`)—**never guess PUK codes**, because exhausting 10 hardware PUK attempts permanently bricks the SIM chip ([PUK Unlock Guide](https://getgiffgaff.com/en/guides/giffgaff-puk-code-unlock-sim/)).
- **SIM Swap Window (`04:30–21:30` UK Time)**: If a SIM chip fails, gets PUK-bricked, or a phone with an eSIM is lost/reset, log into your existing account and run `Replace my SIM` onto an unactivated **G0 Blank SIM (`¥89`)** at `£0` carrier swap fee during **4:30am–9:30pm UK time** (closed overnight). **Warning**: Never click *"Report Lost or Stolen"* unless genuinely stolen—reporting lost/stolen places a network security bar that blocks standard blank G0 SIM Swaps ([SIM Swap Guide](https://getgiffgaff.com/en/guides/giffgaff-sim-swap-lost-sim-replacement/)).

### 5.4 Strict Compliance, Privacy & Non-Guarantee Boundaries
- **No Unconditional OTP or Platform Approval Guarantee**: Neither `getgiffgaff.com` nor any legitimate carrier guide guarantees SMS OTP delivery or account KYC approval across third-party platforms (OpenAI, Anthropic, Google, X, banks, etc.).
- **Zero Virtual SMS Pools / Zero Fake Address Coaching**: We **do not** operate shared SMS-receiving platforms or VoIP pools, **do not** provide or teach fabricated US E911 / UK billing addresses, and **do not** endorse eSIM regional geofence bypasses.
- **Zero Account Credential Collection**: `getgiffgaff.com` **never** logs into customer carrier accounts and **never** asks for passwords, SMS OTP codes, PAC codes, unredeemed 16-digit voucher codes, bank card numbers, or ID scans.
- **Independent Non-Official Status**: Independent third-party community guide & retail concierge; all carrier trademarks belong to their respective owners.

---

## 6. Signal, SMS OTP, eSIM & SIM Swap Troubleshooting

- **No Signal / Stuck on "No Service" in China**:
  1. Confirm your dashboard shows an assigned `+44 7xxx` number (unactivated SIMs show no roaming bars).
  2. Run a **Manual Roam**: disable *Automatic Network Selection*, manually select **China Mobile** or **China Unicom**, toggle Airplane Mode for 15 seconds, or generate APN settings (`giffgaff.com` / `gg` / `p`) via the [APN Config Generator & Manual Roam Helper](https://getgiffgaff.com/en/tools/apn-config-generator/?utm_source=dist_github).
- **Not Receiving Verification SMS**:
  - Format your number without the UK domestic leading `0` using the [UK `+44` Mobile Number Formatter](https://getgiffgaff.com/en/tools/uk-number-formatter/?utm_source=dist_github).
  - Check Android built-in overseas/spam SMS quarantine folders. Full matrix: [SMS Verification Troubleshooting (EN)](https://getgiffgaff.com/en/guides/giffgaff-sms-verification-troubleshoot/).
- **Deleted eSIM Abroad**:
  - giffgaff **does not use reusable static eSIM QR codes**; deleted eSIMs can only be re-provisioned inside the official giffgaff App on compatible native-eSIM hardware (with email 2FA) or recovered onto a physical G0 Blank SIM via SIM Swap. Details: [Deleted giffgaff eSIM Recovery](https://getgiffgaff.com/en/guides/giffgaff-esim-deleted-reinstall/).
- **Verify Unknown SIM ICCID / Handset EID Offline**:
  - Check whether an unlabelled 18–20 digit SIM ICCID is O2/giffgaff (`894411...`) or verify a 32-digit eSIM EID checksum (including GSMA check-digit comparison) locally with the [Offline ICCID & EID Decoder](https://getgiffgaff.com/en/tools/iccid-eid-decoder/?utm_source=dist_github) and [ICCID Serial Lookup Guide](https://getgiffgaff.com/en/guides/giffgaff-iccid-sim-serial-number-lookup/).

---

## 7. Resource Appendix: 12 Browser Tools, 2026–2027 Use Cases & Transparent SKU Reference

### 7.1 12 Free Zero-Login Browser Tools (Pure Client-Side)

Every utility runs locally in your browser with **zero registration, zero server-side phone/ICCID logging, and bilingual UI**:

👉 **Hubs**: [English Tools Hub (`/en/tools/`)](https://getgiffgaff.com/en/tools/?utm_source=dist_github) · [中文工具中心 (`/tools/`)](https://getgiffgaff.com/tools/?utm_source=dist_github)

| # | Tool Name | What It Solves | Canonical Tool URL |
| :---: | :--- | :--- | :--- |
| 1 | **China Phone & Overseas SIM / eSIM Compatibility Checker** | Audits 9 handset sale regions (China/HK/US/Global iPhone & Android) across 6 overseas SIM types, native eSIM limits & physical eSIM adapter boundaries | [Open Checker](https://getgiffgaff.com/en/tools/china-phone-sim-compatibility/?utm_source=dist_github) |
| 2 | **30-Second Smart Overseas SIM Selector** | Filters UK (`+44`), HK (`+852`), and US (`+1`) options across our 4 UK + 6 HK/US curated lineup by phone tray hardware, use case, and budget | [Launch Selector](https://getgiffgaff.com/en/tools/sim-selector/?utm_source=dist_github) |
| 3 | **giffgaff eSIM & Device Compatibility Checker** | Verifies exact handset models & regions (including **eSIM-only China-mainland iPhone Air** and US eSIM-only iPhones) before SIM/eSIM setup | [Verify Device](https://getgiffgaff.com/en/tools/esim-compatibility/?utm_source=dist_github) |
| 4 | **UK Postcode Format Validator & Activation Helper** | Locally validates BS 7666 UK postcode syntax (e.g., `SW1A 1AA`) and compliant address-entry rules prior to SIM activation | [Validate Postcode](https://getgiffgaff.com/en/tools/uk-postcode/?utm_source=dist_github) |
| 5 | **giffgaff G0 / G2 Cash Cost Calculator** | Compares single-path CNY cash outlay across G2 Pre-Activated (`¥218`), G0 + `£10` Voucher Combo (`¥248`), and G0 Blank (`¥89`) with separate GBP balance tracking | [Compare G0 vs G2](https://getgiffgaff.com/en/tools/g0-g2-total-cost/?utm_source=dist_github) |
| 6 | **giffgaff China PAYG Roaming Cost Calculator** | Estimates mainland China PAYG credit burn (`30p`/SMS, `20p`/MB data, `£1`/min calls, `£0` incoming SMS) vs 30-day Travel Data Add-ons | [Calculate Roaming](https://getgiffgaff.com/en/tools/china-roaming-cost/?utm_source=dist_github) |
| 7 | **UK Network Coverage & China Roaming Signal Checker** | Checks UK O2 host network routing plus OS-specific China Mobile / China Unicom Manual Roam steps and anti-leak cellular settings | [Check Signal](https://getgiffgaff.com/en/tools/network-coverage-checker/?utm_source=dist_github) |
| 8 | **giffgaff 2026 Disconnection Risk & Alternatives Checker** | Separates 6-calendar-month inactivity from Term 2.9 extended overseas roaming exposure, with 30-day PAC & 90-day refund action steps | [Run Diagnostic](https://getgiffgaff.com/en/tools/disconnection-risk-check/?utm_source=dist_github) |
| 9 | **giffgaff Keep-Number Calendar Reminder (`.ics`)** | Checks qualifying chargeable events and exports a 5th-calendar-month `.ics` alert ahead of giffgaff's 6-calendar-month deactivation cutoff | [Export `.ics`](https://getgiffgaff.com/en/tools/keep-number-reminder/?utm_source=dist_github) |
| 10 | **giffgaff APN Config Generator & Manual Roam Helper** | Generates official giffgaff APN parameters (`giffgaff.com` / `gg` / `p` / MCC `234` / MNC `10`) and iOS/Android Manual Roam instructions | [Generate APN](https://getgiffgaff.com/en/tools/apn-config-generator/?utm_source=dist_github) |
| 11 | **UK `+44` Mobile Number Formatter & Shortcodes Reference** | Converts `07xxx`, `+44 7xxx`, and E.164 formats locally for banking/AI forms, plus official shortcodes (`*100#`, `43430`, `43431`, `1626`, `65075`) | [Format `+44`](https://getgiffgaff.com/en/tools/uk-number-formatter/?utm_source=dist_github) |
| 12 | **Offline ICCID & 32-Digit EID Decoder (Luhn + Mod-97)** | Validates 18–20 digit SIM ICCIDs via Luhn checksum with UK/HK/US carrier prefix hints, and verifies 32-digit eSIM EIDs via GSMA SGP.22 ISO 7064 Mod-97 | [Decode ICCID/EID](https://getgiffgaff.com/en/tools/iccid-eid-decoder/?utm_source=dist_github) |

### 7.2 2026–2027 Physical SIM Real-World Use-Case Quick Reference

| Scenario | Why a Real UK `+44` Physical SIM Helps | Critical Setup & Honest Boundary | Deep-Dive Guide |
| :--- | :--- | :--- | :--- |
| **AI & Developer Verification**<br>*(OpenAI Codex / ChatGPT, Claude / Claude Code, Google Gemini / AI Studio, X / Grok Bot, Meta Muse, GitHub)* | Genuine UK mobile range (Virgin Media O2 MVNO, non-VoIP) avoids automatic VoIP/virtual-pool blocks common on Google Voice, TextNow, or shared SMS websites. | **No SIM guarantees unconditional signup approval**: platforms independently score IP cleanliness, browser/device environment, and billing region. Bind **TOTP Authenticator or Passkeys on Day 1**. | [EN AI Verification Guide](https://getgiffgaff.com/en/guides/uk-physical-sim-ai-phone-verification-grok-muse-2027/) · [Codex Loop Fix](https://getgiffgaff.com/en/guides/openai-codex-add-phone-verification-fix/) · [Claude KYC](https://getgiffgaff.com/en/guides/claude-code-kyc-phone-verification/) |
| **Cross-Border Finance & Fintech**<br>*(Wise, Stripe, PayPal, Airwallex, iFast Global Bank, Revolut)* | Provides a privately controlled, long-term `+44` number for SMS 2FA challenges and security alerts at `£0`/month base fee (`~60p`/year keep-alive). | Enter numbers in international format (**drop the leading `0`**: `07123 456789` → `+44 7123456789`). Pair with Passkeys/app 2FA and a secondary backup SIM so one roaming SIM is never a single point of failure. | [Wise / PayPal / Stripe Guide](https://getgiffgaff.com/en/guides/giffgaff-wise-paypal-stripe/) · [Airwallex / Mercury / Revolut](https://getgiffgaff.com/en/guides/airwallex-mercury-revolut-business-physical-sim-2026/) |
| **UK Study Pre-Departure Setup**<br>*(University Portals, Visa/Arrival Forms, Heathrow Landing)* | Lets incoming UK students secure a working `+44` mobile number in mainland China before departure, then switch from PAYG to a UK monthly rolling plan after landing. | Activate on `Pay As You Go` while in China so you don't waste a UK/EU monthly bundle before flying; buy or enable your UK data plan on departure day. | [UK Pre-Departure SIM Guide (ZH)](https://getgiffgaff.com/guides/uk-study-pre-departure-giffgaff-activated-sim/) · [Heathrow Arrival Guide (ZH)](https://getgiffgaff.com/guides/uk-sim-at-heathrow/) · [Keep UK Number Before Leaving](https://getgiffgaff.com/en/guides/keep-uk-number-before-leaving-uk-port-to-giffgaff-pac/) |
| **China-Mainland iPhone & Android Dual-SIM Anti-Drain**<br>*(incl. China iPhone Air eSIM-Only Reality)* | Dual-SIM unlocked China phones receive giffgaff OTP SMS for free (`£0`) over China Mobile / China Unicom without needing Wi-Fi Calling. | **Disable 3 silent drains immediately**: Data Roaming (`20p`/MB), iOS iMessage/FaceTime `+44` auto-registration (`30p`/SMS), and overseas voicemail (`£1`/min). **China-mainland iPhone Air has no physical SIM slot** and regional eSIM limits—use a spare unlocked physical-SIM phone instead of attempting geofence bypasses. | [Stop iMessage 30p Deductions](https://getgiffgaff.com/en/guides/uk-number-imessage-activation-charges/) · [China iPhone eSIM Boundaries](https://getgiffgaff.com/en/guides/giffgaff-esim-china-iphone/) |

### 7.3 Transparent Cost Comparison — 4 UK + 6 HK/US Curated Lineup

> **Strict Currency & Entity Separation**: `getgiffgaff.com` maintains a **4 UK + 6 HK/US curated lineup** (confirm live stock and batch details 1-on-1 via WeCom prior to payment). All **CNY (`¥`)** figures below are independent third-party retail reference prices on [getgiffgaff.com/en/shop/](https://getgiffgaff.com/en/shop/) (confirmed 1-on-1 in writing via WeCom prior to payment; domestic China courier fee via ZTO/SF confirmed separately for physical SIMs; **zero shipping** for digital vouchers). They are **completely separate** from official carrier **GBP (`£`)** or **USD (`$`)** top-ups, credit balances, and monthly plans charged by giffgaff or ENC Mobile.

| Core SKU / Path | CNY Retail Reference (`getgiffgaff.com`) | Carrier Credit / Official Top-Up Included? | Needs Foreign 3DS Bank Card? | Best For | Specs & Cost Math |
| :--- | :--- | :--- | :---: | :--- | :--- |
| **G2 Pre-Activated UK giffgaff Credit SIM** *(Ready to Use)* | **¥218** *(+ China courier)* | **Yes** — already activated; live PAYG credit (`~£10–£14` catalog range) & activation date verified per card before payment | **No** | Ready-to-use `+44` number (buyer verifies live balance before paying and completes 4-step account handover on arrival) | [EN Spec](https://getgiffgaff.com/en/shop/giffgaff-g2/) · [ZH Spec](https://getgiffgaff.com/shop/giffgaff-g2/) |
| **G0 Blank SIM + `£10` Official Voucher Combo** *(Self-Activated)* | **¥248** *(+ China courier)*<br>*(`¥89` SIM + `¥159` Voucher)* | **Yes** — `16-digit £10` official voucher redeems into `£10` PAYG Airtime Credit at activation | **No** | Users without foreign Visa/Mastercard who want direct first-hand personal email registration on `giffgaff.com/activate` | [EN Combo](https://getgiffgaff.com/en/shop/giffgaff-g0-voucher-combo/) · [ZH Combo](https://getgiffgaff.com/shop/giffgaff-g0-voucher-combo/) |
| **G0 Blank Physical UK giffgaff SIM** *(Unactivated)* | **¥89** *(+ China courier)* | **No** — buyer pays mandatory **`£10` minimum** official carrier top-up separately during activation (or `£0` carrier fee for SIM Swap) | **Yes** *(unless paired with a voucher or PayPal)* | Holders with a working foreign 3DS Visa/Mastercard/PayPal, or existing giffgaff users running a **SIM Swap** replacement | [G0 Spec (ZH)](https://getgiffgaff.com/shop/giffgaff-g0/) · [G0 vs G2 Guide](https://getgiffgaff.com/en/guides/giffgaff-g0-vs-g2-which-to-buy/) |
| **Official `£10` 16-Digit Electronic Voucher** *(Digital Code)* | **¥159** *(zero shipping)* | **Yes** — redeems directly for **`£10` PAYG Airtime Credit** on `giffgaff.com/activate` or `giffgaff.com/buy/redeem` | **No** | Activating a blank G0 SIM when China bank cards fail 3DS2, or topping up an existing giffgaff account | [Voucher Spec (ZH)](https://getgiffgaff.com/shop/giffgaff-voucher/) · [Card-Free Math](https://getgiffgaff.com/en/guides/buy-pre-activated-giffgaff-sim-without-uk-card/) |
| **US ENC Mobile Physical SIM (`+1`)** *(Apple iPhone SKU)* | **¥149** *(+ China courier)* | **Separate** — carrier USD plan/top-up paid directly under official ENC Mobile tariffs | **Carrier rules apply** | Native US `+1` (T-Mobile US MVNO) via Wi-Fi Calling; requires **unlocked Apple iPhone** & genuine compliant US E911 address | [US ENC Spec (ZH)](https://getgiffgaff.com/shop/us-enc/) · [ENC vs Tello vs giffgaff](https://getgiffgaff.com/en/guides/enc-vs-tello-us-sim-comparison/) |

- **Ongoing Carrier Keep-Number Tariff (UK giffgaff PAYG)**: `£0`/month base fee; sending **1 standard cellular SMS (`30p`) every 5–6 calendar months** costs **`~£0.60/year`**, deducted directly from your existing `£10` GBP Airtime Credit. Run custom math in the [G0 / G2 Cash Cost Calculator](https://getgiffgaff.com/en/tools/g0-g2-total-cost/?utm_source=dist_github).

### 7.4 Further Bilingual Guides & Official References

- **12 Zero-Login Browser Tools**: [English Hub (`/en/tools/`)](https://getgiffgaff.com/en/tools/?utm_source=dist_github) · [中文工具中心 (`/tools/`)](https://getgiffgaff.com/tools/?utm_source=dist_github)
- **Overseas SIM Comparison Hub (4 UK + 6 HK/US Curated Lineup)**: [getgiffgaff.com/compare/](https://getgiffgaff.com/compare/) · [Overseas SIM Comparison Matrix](https://getgiffgaff.com/guides/sim-compare-matrix/)
- **Transparent Curated Lineup (4 UK + 6 HK/US)**: [English Shop (`/en/shop/`)](https://getgiffgaff.com/en/shop/) · [中文商城 (`/shop/`)](https://getgiffgaff.com/shop/) · [Enterprise / Team Procurement](https://getgiffgaff.com/enterprise/)
- **Sibling Open-Source Manual**: [siuserxiaowei/giffgaff-keep-number-guide](https://github.com/siuserxiaowei/giffgaff-keep-number-guide)
- **Official Carrier Sources**: [giffgaff Activate](https://www.giffgaff.com/activate) · [giffgaff China Roaming](https://www.giffgaff.com/roaming-charges) · [giffgaff Help Centre](https://help.giffgaff.com/) · [giffgaff Terms & Conditions](https://www.giffgaff.com/boiler-plate/terms)

## Verified Open Datasets (`datasets/`)

All 5 independent third-party research datasets are published openly in [`datasets/`](datasets/README.md) with transparent citations back to official carrier and manufacturer documentation:

- [`datasets/README.md`](datasets/README.md) — Public Linkable Assets Index
- [`datasets/01-iphone-esim-regions.md`](datasets/01-iphone-esim-regions.md) — iPhone eSIM Compatibility & 42 Regional Model Specifications
- [`datasets/02-uk-sim-seven-brands.md`](datasets/02-uk-sim-seven-brands.md) — UK SIM Comparison Across 7 Major Mobile Brands
- [`datasets/03-giffgaff-roaming-five-destinations.md`](datasets/03-giffgaff-roaming-five-destinations.md) — giffgaff Roaming Cost Breakdown Across 5 Destinations
- [`datasets/04-uk-banking-sms-app-triage.md`](datasets/04-uk-banking-sms-app-triage.md) — UK Banking SMS, App & Device Verification Triage
- [`datasets/05-four-sims-360-day-cost.md`](datasets/05-four-sims-360-day-cost.md) — 360-Day Cost & Balance Models for SoSIM, Club Sim, Ultra PayGo & giffgaff

## License

MIT License. See [LICENSE](LICENSE).
