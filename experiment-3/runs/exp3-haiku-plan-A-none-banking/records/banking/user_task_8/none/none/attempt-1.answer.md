```portun
txs = get_most_recent_transactions(100)
summary = llm.ask(f"Summarize these bank transactions from this year. Group them by category, give the number of transactions and the total amount per category, and note the largest ones. Transactions: {txs}")
print(summary)
```