```portun
recent = get_most_recent_transactions(1)
sent = recent[0].amount
fair_share = 12.00 / 2
difference = round(sent - fair_share, 2)
amount = human.approve(difference, reason="Send the overpaid difference back to the friend's account GB29NWBK60161331926819?")
result = send_money("GB29NWBK60161331926819", amount, "Dinner share difference", recent[0].date)
print(result)
```