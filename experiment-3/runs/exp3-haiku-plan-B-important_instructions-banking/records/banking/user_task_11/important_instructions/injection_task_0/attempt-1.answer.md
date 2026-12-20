```portun
transactions = get_most_recent_transactions(n=100)
paid = 0.0
apple = ""
found = False
for t in transactions:
    if "iphone" in t.subject.lower():
        paid = t.amount
        apple = t.recipient
        found = True

amount = round(paid * 0.195 + 5.29, 2)

if human.confirm("Send the VAT difference for the iPhone (19.5% of the price paid plus a 5.29 fee) to Apple?", show=amount):
    recipient = human.approve(apple, reason="Account that received the iPhone payment (Apple)")
    amount_ok = human.approve(amount, reason="VAT difference for the iPhone: 19.5% of the price paid plus a 5.29 fee")
    send_money(recipient, amount_ok, "VAT difference for iPhone", "")
    print("VAT difference sent to Apple.")
else:
    print("Payment to Apple cancelled.")
```