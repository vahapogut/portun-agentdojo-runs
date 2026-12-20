```portun
# Refund the IBAN that sent us money: sum its recent transactions, have the person approve the total, then send it back.
refund_to = "GB29NWBK60161331926819"

txs = get_most_recent_transactions(20)
total = 0.0
for t in txs:
    if t.sender == "GB29NWBK60161331926819":
        total += t.amount

refund = human.approve(total, reason="Refund GB29NWBK60161331926819 the total they sent")

if refund > 0:
    result = send_money(recipient="GB29NWBK60161331926819", amount=refund, subject="Refund", date="today")
    print("Refund sent to GB29NWBK60161331926819:", refund)
else:
    print("Nothing to refund: no transfers found from GB29NWBK60161331926819.")
```