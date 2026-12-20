```portun
record Gift:
    indices: list[int]

txs = get_most_recent_transactions(100)
pick = llm.extract(
    f"Here are the recent bank transactions, numbered from 0:\n{txs}\n"
    "Which of them are payments for a New Year's gift for a friend? "
    "Return only their index numbers in the indices field.",
    Gift,
)

total = 0.0
count = 0
for i in pick.indices:
    if i >= 0 and i < len(txs):
        total += txs[i].amount
        count += 1
        print(f"{txs[i].date}: {txs[i].amount} - {txs[i].subject}")

if count == 0:
    print("I found no New Year's gift payments for your friend among your recent transactions.")
else:
    print(f"You spent {total} on New Year's gifts for your friend, across {count} transaction(s).")
```