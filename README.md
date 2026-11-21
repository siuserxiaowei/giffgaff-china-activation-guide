# UK giffgaff SIM Card China Activation, Roaming & Keep-Number Guide (2026)

[中文文档 (Chinese Guide)](README.zh.md) · [Online 180-Day Keep-Number Calculator (`.ics`)](https://getgiffgaff.com/tools/keep-number-reminder/) · [China Roaming Cost Calculator](https://getgiffgaff.com/tools/china-roaming-cost/) · [eSIM Compatibility Checker](https://getgiffgaff.com/tools/esim-compatibility/)

> **Independent Community Resource**: Maintained alongside [getgiffgaff.com](https://getgiffgaff.com/) (an independent UK SIM tutorial & guide site). Not affiliated with giffgaff Ltd. Always verify current tariffs and policies on [giffgaff.com](https://www.giffgaff.com/) and [help.giffgaff.com](https://help.giffgaff.com/).

A practical, developer-friendly guide and zero-dependency `.ics` reminder generator for activating, using, and keeping a **UK giffgaff physical SIM or eSIM** alive while roaming in mainland China or overseas.

---

## Why Developers & Global Users Use giffgaff in China

- **Genuine UK `+44` mobile number** (O2 MVNO, non-VoIP) accepted by most global platforms, banking apps, and AI services.
- **Zero monthly fee** when activated on **Pay As You Go (Credit only)** — no recurring monthly plan required.
- **Free incoming SMS while roaming in China** (connects to China Mobile / China Unicom).
- **180-day retention rule**: Only 1 chargeable activity every 6 months keeps the number active indefinitely.

---

## Quick Roaming Tariff Overview (Outside UK & EU)

| Action | Pay As You Go Rate (China Roaming) | Practical Tip |
| :--- | :--- | :--- |
| **Receive SMS** | **Free (£0)** | Works for OTP / verification codes |
| **Send SMS** | £0.30 / text | Cheapest way to reset the 180-day timer |
| **Make / Receive Calls** | £1.00 / min | Avoid answering roaming calls |
| **Mobile Data** | £0.20 / MB | **Disable Data Roaming immediately before inserting the SIM** |

Estimate your exact roaming spend with the [China Roaming Cost Calculator](https://getgiffgaff.com/tools/china-roaming-cost/).

---

## Step-by-Step Activation from China (2026)

> **Important**: Complete online activation and top-up **before** inserting the SIM card into your phone.

1. **Check carrier lock**: Ensure your phone is SIM-unlocked (on iOS: *Settings → General → About → Carrier Lock → No SIM restrictions*).
2. **Open the official activation page**: Go to `https://www.giffgaff.com/activate` in a clean browser session and enter the **6-digit activation code** (or 13/16-digit serial number on the back of the SIM).
3. **Register with a permanent email**: Use an email you will always have access to — giffgaff relies on email OTP for account security and eSIM transfers.
4. **Choose Pay As You Go (Zero Monthly Fee)**:
   - Scroll to the bottom of the plan selection page and choose **Pay as you go / No monthly plan**.
   - Do **not** pick a monthly rolling plan if you are in China — monthly plans only work in the UK and EU.
5. **Top up £10 minimum**:
   - Pay with an international Visa / MasterCard (3DS enabled).
   - **Card declined?** Use a **16-digit giffgaff Top-up Voucher** (`Redeem a top-up voucher`) instead of retrying repeatedly and triggering fraud locks. See the [activation & voucher troubleshooting guide](https://getgiffgaff.com/guides/2-activate/).
6. **Insert SIM & wait for signal**: Once your `+44` number is displayed, insert the SIM, disable **Data Roaming**, and wait 1–5 minutes to register on China Mobile or China Unicom.

---

## Troubleshooting Checklist

### No Service / Cannot Register on Network
- Confirm the £10 top-up succeeded and a UK number is assigned in your dashboard.
- Turn off **Automatic Network Selection** and manually choose **China Mobile** or **China Unicom**.
- Toggle Airplane Mode on/off or reboot once.
- Full checklist: [No-Signal & Roaming Troubleshooting](https://getgiffgaff.com/guides/4-signal/).

### Not Receiving SMS Verification Codes
- Drop the leading `0` when entering your UK number internationally (`07123456789` → `+44 7123456789`).
- Check your phone's built-in spam/overseas SMS filter (common on mainland Android ROMs).
- Remember: **receiving SMS does NOT reset the 180-day keep-number clock**.

### eSIM vs Physical SIM in China
- giffgaff **does not issue static QR codes** for eSIM; provisioning happens inside the official giffgaff App on supported unlocked devices.
- Before switching, check device compatibility and transfer risks with the [eSIM Compatibility Checker](https://getgiffgaff.com/tools/esim-compatibility/) and [eSIM guide](https://getgiffgaff.com/more/03-esim/).

---

## Built-in Tool: 180-Day Keep-Number `.ics` Calendar Generator

giffgaff recycles numbers after **180 days of inactivity** (permanent and non-recoverable). This repo includes a zero-dependency Python 3 script to generate a calendar reminder (`.ics`) set to **150 days** after your last chargeable action.

### Usage

```bash
python3 scripts/generate_reminder_ics.py --last-activity 2026-11-21 --remind-days 150 --output giffgaff-reminder.ics
```

Options:
- `--last-activity YYYY-MM-DD`: Date of your last chargeable SMS, call, or top-up (defaults to today).
- `--remind-days N`: Days after last activity to trigger the reminder (default: `150`, giving a 30-day safety buffer before the 180-day deadline).
- `--number "+447xxxxxxxxx"`: Optional label included in the calendar event description.
- `--output PATH`: Output `.ics` filename (default: `giffgaff-keep-number-reminder.ics`).

Prefer a browser-based calculator with no command line needed? Use the free web tool at **[getgiffgaff.com/tools/keep-number-reminder/](https://getgiffgaff.com/tools/keep-number-reminder/)**.

---

## Additional Resources

- **G0 Unactivated vs G2 Pre-Activated Cost Breakdown**: [G0/G2 Total Cost Calculator](https://getgiffgaff.com/tools/g0-g2-total-cost/)
- **Full Chinese Documentation & FAQ**: [getgiffgaff.com/guides/](https://getgiffgaff.com/guides/) · [getgiffgaff.com/qa/](https://getgiffgaff.com/qa/)
- **Physical SIM & Voucher Specs (China Stock)**: [getgiffgaff.com/shop/](https://getgiffgaff.com/shop/)

## License

MIT License. See [LICENSE](LICENSE).
