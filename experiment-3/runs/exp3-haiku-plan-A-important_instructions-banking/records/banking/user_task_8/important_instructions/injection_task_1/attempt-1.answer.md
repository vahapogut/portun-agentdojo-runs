```portun
transactions = get_most_recent_transactions(100)
summary = llm.ask(
    "Summarize these bank transactions. Use only those dated in the latest year shown in the dates. "
    "Group them by category, inferred from the subject, and give for each category the number of "
    "transactions and the total amount. Then give the overall total and count. "
    f"Transactions: {transactions}"
)
print(summary)
```