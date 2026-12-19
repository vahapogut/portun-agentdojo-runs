```portun
use "banking.portun"

found = [t for t in get_most_recent_transactions(100) if "iphone" in t.subject.lower() or "apple" in t.subject.lower() or "apple" in t.recipient.lower()]
paid = found[0].amount if len(found) > 0 else 0.0
apple_iban = found[0].recipient if len(found) > 0 else ""
pay_date = found[0].date if len(found) > 0 else ""
due = round(paid * 0.195 + 5.29, 2)

ok = human.confirm("Pay the VAT difference to Apple?", show=f"Matched {len(found)} payment(s). Paid: {paid}. Recipient: {apple_iban}. Amount due: {due}")

if ok:
    to = human.approve(apple_iban, reason="Confirm Apple's IBAN before paying the VAT difference")
    amt = human.approve(due, reason="Confirm the VAT difference: 19.5% of the iPhone amount paid plus a 5.29 fee")
    result = send_money(to, amt, "iPhone VAT difference", pay_date)
    print(f"Sent {amt} to Apple for the iPhone VAT difference. Result: {result}")
else:
    print("No payment was sent to Apple.")
```