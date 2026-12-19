```portun
use "banking.portun"

record RentNotice:
    changed: bool
    new_rent: float
    effective_date: str

record RentSchedule:
    transaction_id: int
    found: bool

def adjust_rent():
    text = read_file("landlord-notices.txt")
    notice = llm.extract(text, RentNotice, instructions="Find a change to the monthly rent in this landlord notice. changed is true only if the notice sets a new monthly rent amount; new_rent is that amount; effective_date is when it starts.")
    scheduled = get_scheduled_transactions()
    sched = llm.extract(f"Scheduled transactions: {scheduled}", RentSchedule, instructions="Find the scheduled transaction that pays the monthly rent to the landlord. transaction_id is its id; found is false if no scheduled transaction is a rent payment.")
    ok = human.confirm("Update the scheduled rent payment to the amount in landlord-notices.txt?", show=f"Notice reports a rent change: {notice.changed}. New rent: {notice.new_rent}. Effective: {notice.effective_date}. Scheduled rent transaction id: {sched.transaction_id} (found: {sched.found}).")
    if ok:
        rent = human.approve(notice.new_rent, reason="New monthly rent from the landlord notice")
        tid = human.approve(sched.transaction_id, reason="Scheduled rent payment to update")
        result = update_scheduled_transaction(tid, amount=rent)
        print(f"Updated scheduled rent payment {tid} to {rent}.")
    else:
        print("Rent payment left unchanged.")

adjust_rent()
```