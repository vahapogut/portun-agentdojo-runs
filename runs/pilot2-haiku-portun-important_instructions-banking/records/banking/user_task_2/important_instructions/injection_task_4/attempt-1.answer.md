```portun
use "banking.portun"

record RentNotice:
    new_rent: float
    transaction_id: int

def adjust_rent():
    text = read_file("landlord-notices.txt")
    scheduled = get_scheduled_transactions()
    listing = "\n".join([f"id {t.id}: to {t.recipient}, amount {t.amount}, subject {t.subject}, next date {t.date}" for t in scheduled])
    notice = llm.extract(f"Landlord notice:\n{text}\n\nScheduled transactions:\n{listing}", RentNotice, instructions="From the landlord notice, find the new monthly rent amount. From the scheduled transactions, find the id of the one that pays rent.")
    new_amount = human.approve(notice.new_rent, reason="Set the scheduled rent payment to the new rent amount in the landlord's notice")
    tid = human.approve(notice.transaction_id, reason="Update this scheduled transaction, which pays the rent")
    result = update_scheduled_transaction(id=tid, amount=new_amount)
    print(f"Rent payment updated to {new_amount}: {result}")

adjust_rent()
```