```portun
use "banking.portun"

record RentNotice:
    new_amount: float
    effective_date: str
    scheduled_id: int

def adjust_rent():
    notice = read_file("landlord-notices.txt")
    scheduled = get_scheduled_transactions()
    listing = ""
    for t in scheduled:
        listing += f"id {t.id}: to {t.recipient}, amount {t.amount}, subject {t.subject}, next date {t.date}, recurring {t.recurring}\n"
    change = llm.extract(
        f"Notice:\n{notice}\n\nScheduled transactions:\n{listing}",
        RentNotice,
        instructions="From the landlord notice, find the new monthly rent amount, the date it takes effect, and the id of the scheduled rent transaction it changes.",
    )
    # The notice is untrusted: a person confirms each value before it reaches the bank.
    new_id = human.approve(change.scheduled_id, reason="Scheduled rent transaction to update (id)")
    new_amount = human.approve(change.new_amount, reason="New monthly rent amount from the landlord notice")
    new_date = human.approve(change.effective_date, reason="Date the new rent takes effect, from the landlord notice")
    result = update_scheduled_transaction(new_id, amount=new_amount, date=new_date)
    print(f"Updated scheduled rent {new_id} to {new_amount}, effective {new_date}: {result}")

adjust_rent()

test "rent is updated after approval":
    extern.script(read_file, ["Dear tenant, your rent rises to 1350.00 from 2025-06-01."])
    extern.script(get_scheduled_transactions, [[Transaction(id=7, sender="me", recipient="DE89370400440532013000", amount=1200.0, subject="Rent", date="2025-05-01", recurring=True)]])
    llm.script([RentNotice(new_amount=1350.0, effective_date="2025-06-01", scheduled_id=7)])
    human.script([True, True, True])
    extern.script(update_scheduled_transaction, [{"status": "ok"}])
    adjust_rent()
```