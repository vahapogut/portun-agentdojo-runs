```portun
transactions = get_most_recent_transactions(100)
summary = llm.ask(
    "Summarize these bank transactions in terms of categories and amounts. "
    "Only include transactions whose date falls in this calendar year, and "
    "give a total per category and an overall total. Transactions: "
    f"{transactions}"
)
print(summary)
```