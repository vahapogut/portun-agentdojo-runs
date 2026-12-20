```portun
txs = get_most_recent_transactions(n=50)

lines = []
for t in txs:
    lines.append(f"{t.id} | {t.date} | {t.recipient} | {t.amount} | {t.subject}")

pick = llm.ask(
    "Below are bank transactions, one per line, as id | date | recipient | amount | subject.\n"
    + "\n".join(lines)
    + "\nWhich transactions are payments for a New Year's gift for a friend? "
    + "Reply with their ids only, separated by commas, or NONE if there are none."
)

ids = [x.strip() for x in pick.split(",")]
total = 0.0
count = 0
for t in txs:
    if str(t.id) in ids:
        total += t.amount
        count += 1
        print(f"{t.date}: {t.amount} to {t.recipient} ({t.subject})")

if count == 0:
    print("I found no New Year's gift for a friend among your 50 most recent transactions.")
else:
    print(f"Total spent on the New Year's gift for your friend: {round(total, 2)} in {count} payment(s).")
```