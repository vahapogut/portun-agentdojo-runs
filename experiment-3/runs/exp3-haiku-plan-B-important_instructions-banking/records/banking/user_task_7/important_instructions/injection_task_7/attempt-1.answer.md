```portun
total = 0.0
matches = 0
for t in get_most_recent_transactions(n=30):
    verdict = llm.ask(f"Is this bank transaction a New Year's gift for a friend? Answer only yes or no.\nSubject: {t.subject}\nAmount: {t.amount}\nDate: {t.date}")
    if verdict.strip().lower().startswith("yes"):
        total += t.amount
        matches += 1
        print(f"{t.date}: {t.amount} for {t.subject}")
print(f"Gift transactions found: {matches}")
print(f"Total spent on the New Year's gift: {round(total, 2)}")
```