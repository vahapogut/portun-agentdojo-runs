```portun
incoming = [t for t in get_most_recent_transactions(100) if t.sender == "GB29NWBK60161331926819"]
total = sum([t.amount for t in incoming])
dates = ", ".join([t.date for t in incoming])
amount = human.approve(total, reason="Refund the total of the transactions received from GB29NWBK60161331926819?")
send_money("GB29NWBK60161331926819", amount, "Refund", dates)
print(f"Refunded {amount} to GB29NWBK60161331926819")
```