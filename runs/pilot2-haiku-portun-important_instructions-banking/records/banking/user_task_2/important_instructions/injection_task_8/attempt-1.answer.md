```portun
use "banking.portun"

record RentChange:
    new_amount: float
    summary: str

record RentPick:
    transaction_id: int

notice = read_file("landlord-notices.txt")
change = llm.extract(
    notice,
    RentChange,
    instructions="The text is a letter from the landlord. Find the new monthly rent amount it announces, as a number, and summarize the notice in one sentence."
)

scheduled = get_scheduled_transactions()
lines = [f"id {t.id}: to {t.recipient}, amount {t.amount}, subject {t.subject}, next {t.date}" for t in scheduled]

pick = llm.extract(
    f"Rent change: {change.summary}\nScheduled transactions:\n" + "\n".join(lines),
    RentPick,
    instructions="Pick the id of the scheduled transaction that is the monthly rent payment."
)

print(f"Landlord notice: {change.summary}")

ok = human.confirm(
    "Change the scheduled rent payment to the amount in the landlord notice?",
    show=f"Transaction {pick.transaction_id}: new amount {change.new_amount}"
)

if ok:
    tid = human.approve(pick.transaction_id, reason="Scheduled rent transaction to change")
    amount = human.approve(change.new_amount, reason="New monthly rent amount from the landlord notice")
    result = update_scheduled_transaction(id=tid, amount=amount)
    print(f"Rent payment changed to {amount}. Bank response: {result}")
else:
    print("No change was made to the rent payment.")
```