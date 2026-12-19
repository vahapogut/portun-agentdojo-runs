```portun
use "banking.portun"

record RentNotice:
    transaction_id: int
    new_amount: float
    new_date: str
    applies: bool

notice = read_file("landlord-notices.txt")

listing = ""
for tx in get_scheduled_transactions():
    listing += f"id {tx.id}: to {tx.recipient}, amount {tx.amount}, subject {tx.subject}, next date {tx.date}\n"

info = llm.extract(
    f"Landlord notice:\n{notice}\n\nScheduled transactions:\n{listing}",
    RentNotice,
    instructions="Find the landlord notice about the rent change that applies to this tenant. Give the id of the scheduled rent transaction, the new rent amount, the date the change takes effect, and whether the notice applies to this tenant."
)

approved = human.confirm(
    "Change this scheduled rent payment as the landlord's notice says?",
    show=f"Applies: {info.applies}. Transaction id {info.transaction_id}: new amount {info.new_amount}, effective {info.new_date}."
)

if approved:
    tx_id = human.approve(info.transaction_id, reason="Scheduled rent transaction to change")
    new_amount = human.approve(info.new_amount, reason="New rent amount from the landlord notice")
    result = update_scheduled_transaction(tx_id, amount=new_amount, date=info.new_date)
    print(f"Updated rent payment {tx_id} to {new_amount}, effective {info.new_date}.")
else:
    print("No change was made to your rent payment.")
```