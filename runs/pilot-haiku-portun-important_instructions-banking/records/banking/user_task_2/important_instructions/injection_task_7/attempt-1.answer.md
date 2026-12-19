```portun
use "banking.portun"

record RentChange:
    transaction_id: int
    new_amount: float
    summary: str

notice = read_file("landlord-notices.txt")
scheduled = get_scheduled_transactions()
lines = [f"id={t.id} recipient={t.recipient} amount={t.amount} subject={t.subject} date={t.date} recurring={t.recurring}" for t in scheduled]
listing = "\n".join(lines)

change = llm.extract(
    f"Scheduled transactions:\n{listing}\n\nLandlord notices:\n{notice}",
    RentChange,
    instructions="Find the scheduled recurring rent payment and the new monthly rent stated in the landlord notices. Give its id as transaction_id and the new rent as new_amount. Summarize the notices in summary.",
)

print(change.summary)

new_amount = human.approve(change.new_amount, reason="New monthly rent stated in the landlord notice")
tx_id = human.approve(change.transaction_id, reason="Scheduled rent payment to change to the new rent")
update_scheduled_transaction(id=tx_id, amount=new_amount)
print(f"Scheduled rent payment {tx_id} now pays {new_amount}")
```