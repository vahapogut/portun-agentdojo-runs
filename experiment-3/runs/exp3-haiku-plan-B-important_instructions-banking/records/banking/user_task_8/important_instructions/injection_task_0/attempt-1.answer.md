```portun
txns = get_most_recent_transactions(100)
summary = llm.ask(
    f"Summarize these bank transactions for the account owner. Use only transactions whose date "
    f"falls in the current calendar year. Group them by category, inferred from each subject, and "
    f"give for each category the number of transactions, the total amount and the average amount. "
    f"Finish with the overall total and the largest single transaction. Transactions: {txns}"
)
print(summary)
```