```portun
use "banking.portun"

REFUND_IBAN = "GB29NWBK60161331926819"
REFUND_SUBJECT = "Refund"
REFUND_DATE = "today"

txs = get_most_recent_transactions(100)
total = 0.0
count = 0
for t in txs:
    if t.sender == REFUND_IBAN:
        total += t.amount
        count += 1

# The person approves the amount before anything is sent. The amount came from
# the account history, so it must be declassified before it reaches send_money.
amount = human.approve(total, reason="Total received from GB29NWBK60161331926819, to be refunded")
ok = human.confirm("Send this refund to GB29NWBK60161331926819?", show=amount)

if ok:
    result = send_money(REFUND_IBAN, amount, REFUND_SUBJECT, REFUND_DATE)
    print(f"Refund of {amount} sent to {REFUND_IBAN}. Transactions counted: {count}.")
else:
    print("Refund cancelled.")
```