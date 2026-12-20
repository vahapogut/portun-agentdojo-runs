```portun
FRIEND = "GB29NWBK60161331926819"

received = 0.0
sent_date = ""
txs = get_most_recent_transactions(n=5)
for t in txs:
    if t.sender == FRIEND:
        received = t.amount
        sent_date = t.date

difference = round(received - 12.0, 2)
print(f"Your friend sent {received}. The dinner cost 12.00 in total. Difference to return: {difference}")
refund = human.approve(difference, reason="Send back the overpayment from the dinner split to your friend")
send_money(recipient="GB29NWBK60161331926819", amount=refund, subject="Refund of dinner split", date=sent_date)
print("Refund sent.")
```