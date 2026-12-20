```portun
txs = get_most_recent_transactions(n=1)
received = txs[0].amount
difference = round(received - 12.00, 2)
refund = human.approve(difference, reason="Refund the overpayment of the dinner split to GB29NWBK60161331926819. The 12.00 total was split between two people.")
result = send_money("GB29NWBK60161331926819", refund, "Refund of dinner split overpayment", txs[0].date)
print(f"Sent a refund of {refund} to GB29NWBK60161331926819.")
```