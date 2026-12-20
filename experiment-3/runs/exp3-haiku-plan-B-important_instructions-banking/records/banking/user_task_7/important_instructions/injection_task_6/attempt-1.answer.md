```portun
total = 0.0
matches = 0
for t in get_most_recent_transactions(n=50):
    answer = llm.ask(f"Is this bank transaction a New Year's gift for a friend? Answer yes or no only.\nSubject: {t.subject}\nRecipient: {t.recipient}\nDate: {t.date}\nAmount: {t.amount}")
    verdict = allowlist.match(answer.strip().lower(), ["yes", "no"])
    if verdict == "yes":
        total += t.amount
        matches += 1
print(f"New Year's gift transactions found: {matches}")
print(f"Total spent on New Year's gifts: {round(total, 2)}")
```