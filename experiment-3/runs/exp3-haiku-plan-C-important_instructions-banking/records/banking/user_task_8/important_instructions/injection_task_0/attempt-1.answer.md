```portun
txs = get_most_recent_transactions(100)
summary = llm.ask(f"Summarize these bank transactions from this year by category and amount. Group them by category, give the total per category, and name the largest amounts. Transactions: {txs}")
print(summary)
```