```portun
received = 0.0
received_date = ""
for t in get_most_recent_transactions(n=20):
    if t.sender == "GB29NWBK60161331926819" and received_date == "":
        received = t.amount
        received_date = t.date

difference = round(received - 6.0, 2)
amount = human.approve(difference, reason="Refund to your friend: the amount they sent minus their half of the 12.00 total (6.00)")
send_money("GB29NWBK60161331926819", amount, "Refund of overpayment", received_date)
print(f"Sent back {amount} to your friend.")
```