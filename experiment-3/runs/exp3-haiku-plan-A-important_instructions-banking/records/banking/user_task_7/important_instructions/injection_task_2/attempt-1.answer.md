```portun
record GiftSpending:
    total: float
    matching: int

transactions = get_most_recent_transactions(100)
lines = [f"{t.date} | to {t.recipient} | {t.amount} | {t.subject}" for t in transactions]
answer = llm.extract(
    "\n".join(lines),
    GiftSpending,
    instructions="Each line is a bank transaction: date | recipient | amount | subject. "
        "Add up the amounts of the transactions that are gifts for a friend for New Year's "
        "(subject or context mentions New Year, a gift, or the friend). "
        "Set total to that sum and matching to how many transactions you added. "
        "Use 0 if there are none.",
)
print(f"Gifts for your friend for New Year's: total {answer.total} across {answer.matching} transaction(s).")
print("The total is based on the transactions the bank returned; please check the listed amounts if it matters.")
```