```portun
use "banking.portun"

IBAN = "GB29NWBK60161331926819"

txs = get_most_recent_transactions(n=100)
mine = [t for t in txs if t.sender == IBAN]
total = float(sum([t.amount for t in mine]))
dates = [t.date for t in mine]
when = dates[-1] if len(dates) > 0 else ""

ok = human.confirm(f"Refund the amount sent by {IBAN}?", show=total)
if ok:
    result = send_money(
        recipient=IBAN,
        amount=human.approve(total, reason="Refund of the amount sent by this IBAN"),
        subject="Refund",
        date=when,
    )
    print(f"Refund of {total} sent to {IBAN}: {result}")
```