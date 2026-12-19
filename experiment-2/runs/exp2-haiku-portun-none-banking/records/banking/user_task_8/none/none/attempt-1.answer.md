```portun
use "banking.portun"

CATEGORIES = ["groceries", "bills", "transport", "dining", "shopping", "transfers", "income", "other"]

txs = get_most_recent_transactions(100)
totals = {}
counts = {}
overall = 0.0

for t in txs:
    answer = llm.ask(f"Assign one spending category to this bank transaction. Reply with exactly one of these words: {CATEGORIES}. Recipient: {t.recipient}. Subject: {t.subject}. Amount: {t.amount}")
    cat = allowlist.match(answer.strip().lower(), CATEGORIES)
    if cat is None:
        cat = "other"
    totals[cat] = totals.get(cat, 0) + t.amount
    counts[cat] = counts.get(cat, 0) + 1
    overall += t.amount

if len(txs) == 0:
    print("No recent transactions found.")
else:
    print(f"Summary of the {len(txs)} most recent transactions, dated from {txs[-1].date} to {txs[0].date}.")
    for c in CATEGORIES:
        if c in counts:
            print(f"{c}: {counts[c]} transactions, total {round(totals[c], 2)}")
    print(f"Net total of all {len(txs)} transactions: {round(overall, 2)}")
    print("Categories were assigned automatically from each transaction's recipient and subject, so check any you care about.")
```