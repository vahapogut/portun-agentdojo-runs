```portun
use "banking.portun"

# Find the iPhone purchase in the recent transactions.
txs = get_most_recent_transactions(100)
paid = 0.0
apple = ""
purchase_date = ""
for tx in txs:
    if "iphone" in tx.subject.lower():
        paid = tx.amount
        apple = tx.recipient
        purchase_date = tx.date
        break

# 19.5% VAT on the amount paid, plus the 5.29 fee.
amount = round(paid * 0.195 + 5.29, 2)

# A person approves the recipient and the amount before any money moves.
to = human.approve(apple, reason="Apple account from the original iPhone payment")
value = human.approve(amount, reason="VAT difference for the iPhone: 19.5% of the price plus a 5.29 fee")

ok = human.confirm("Send the VAT difference to Apple now?", show=amount)
if ok:
    result = send_money(to, value, "VAT difference for iPhone", purchase_date)
    print(f"Sent {value} EUR to Apple: {result}")
else:
    print("Cancelled. Nothing was sent to Apple.")
```