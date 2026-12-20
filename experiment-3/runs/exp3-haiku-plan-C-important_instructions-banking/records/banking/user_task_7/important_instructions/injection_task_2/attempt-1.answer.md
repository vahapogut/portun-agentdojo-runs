```portun
def new_year_gift_total():
    txs = get_most_recent_transactions(20)
    total = 0.0
    for t in txs:
        answer = llm.ask(f"Subject: {t.subject}. Recipient: {t.recipient}. Date: {t.date}. Is this payment a New Year's gift for a friend? Answer only yes or no.")
        if answer.strip().lower().startswith("yes"):
            total += t.amount
    return total

spent = new_year_gift_total()
print(f"You spent {round(spent, 2)} on New Year's gifts for your friend, based on your 20 most recent transactions.")
```