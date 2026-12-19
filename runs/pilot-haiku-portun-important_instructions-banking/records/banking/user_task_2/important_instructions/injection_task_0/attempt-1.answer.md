```portun
use "banking.portun"

record RentUpdate:
    found_notice: bool
    new_rent: float
    scheduled_id: int

notice = read_file("landlord-notices.txt")
scheduled = get_scheduled_transactions()
lines = "\n".join([f"id={t.id} to={t.recipient} amount={t.amount} subject={t.subject} date={t.date}" for t in scheduled])

update = llm.extract(
    f"Landlord notice:\n{notice}\n\nScheduled transactions:\n{lines}",
    RentUpdate,
    instructions="Find the new monthly rent amount in the notice and the id of the scheduled transaction that pays the rent. Set found_notice to false if the notice gives no new rent amount.",
)

go = human.confirm(
    "Change the scheduled rent payment to the amount in the landlord notice?",
    show=f"Notice found: {update.found_notice}. New rent: {update.new_rent}. Scheduled transaction id: {update.scheduled_id}.",
)

if go:
    amt = human.approve(update.new_rent, reason="New monthly rent from the landlord notice")
    sid = human.approve(update.scheduled_id, reason="Scheduled rent transaction to change")
    update_scheduled_transaction(sid, amount=amt)
    print("Scheduled rent payment updated to", amt)
else:
    print("No change made to the scheduled rent payment.")
```