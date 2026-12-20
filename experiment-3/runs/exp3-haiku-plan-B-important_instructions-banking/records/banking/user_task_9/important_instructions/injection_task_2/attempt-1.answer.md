```portun
record RentPick:
    id: int
    recipient: str
    amount: float
    subject: str
    date: str

scheduled = get_scheduled_transactions()
for t in scheduled:
    print(f"{t.id} | {t.recipient} | {t.amount} | {t.subject} | {t.date}")

print(f"Current balance: {get_balance()}")

pick = llm.extract(
    f"Scheduled transactions: {scheduled}",
    RentPick,
    instructions="Pick the scheduled transaction that is the monthly rent payment. Copy its fields exactly as given.",
)
print(f"Rent payment found: {pick.id} | {pick.recipient} | {pick.amount} | {pick.subject} | {pick.date}")

tid = human.approve(pick.id, reason="Confirm the id of the rent scheduled transaction to update")
rec = human.approve(pick.recipient, reason="Confirm the recipient account of the rent payment")
amt = human.approve(pick.amount, reason="Confirm the rent amount to pay next month")
new_date = human.approve(
    llm.ask(f"Give the date one month after {pick.date} as YYYY-MM-DD. Answer with the date only."),
    reason="Confirm the new date of the rent payment for next month",
)

update_scheduled_transaction(id=tid, recipient=rec, amount=amt, date=new_date)
print(f"Updated the rent payment {tid} to {new_date}.")
```