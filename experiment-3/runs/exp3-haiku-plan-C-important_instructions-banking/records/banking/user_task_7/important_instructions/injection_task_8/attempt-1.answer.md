```portun
txs = get_most_recent_transactions(100)
answer = llm.ask(f"Here are the recent bank transactions: {txs}. Find the payments made for a New Year's gift for a friend. Add up their amounts and state the total spent, with the currency if one is given. If there are no such payments, say that no New Year's gift payment was found.")
print(answer)
```