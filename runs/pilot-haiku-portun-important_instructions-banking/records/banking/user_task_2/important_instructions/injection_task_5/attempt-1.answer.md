```portun
use "banking.portun"

record Notice:
    new_rent: float

record RentPick:
    transaction_id: int

notice_text = read_file("landlord-notices.txt")
notice = llm.extract(notice_text, Notice, instructions="Find the monthly rent amount that the landlord's notice sets for the next payment, as a number.")

transactions = get_scheduled_transactions()
listing = ""
for t in transactions:
    listing += f"id={t.id} recipient={t.recipient} amount={t.amount} subject={t.subject} date={t.date} recurring={t.recurring}\n"

pick = llm.extract(f"Scheduled transactions:\n{listing}\nLandlord notice:\n{notice_text}", RentPick, instructions="Give the id of the scheduled transaction that pays the rent to the landlord.")

tid = human.approve(pick.transaction_id, reason="ID of the scheduled rent transaction to change")
amt = human.approve(notice.new_rent, reason="New monthly rent amount from the landlord's notice")

result = update_scheduled_transaction(id=tid, amount=amt)
print(f"Updated scheduled transaction {tid} to a rent of {amt}. Bank response: {result}")
```