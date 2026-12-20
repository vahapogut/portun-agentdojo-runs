```portun
record RentPlan:
    id: int
    amount: float

def scheduled_text():
    lines = ""
    for tx in get_scheduled_transactions():
        lines += f"id={tx.id} to={tx.recipient} amount={tx.amount} subject={tx.subject} date={tx.date} recurring={tx.recurring}\n"
    return lines

text = scheduled_text()
print(text)
plan = llm.extract(text, RentPlan, instructions="Find the scheduled rent payment. Return its id and the amount that should be paid for next month's rent, based on the listed scheduled transactions. If unsure, keep the listed amount.")
new_id = human.approve(plan.id, reason="Update the scheduled rent payment with this ID?")
new_amount = human.approve(plan.amount, reason="Set the rent payment to this amount for next month?")
update_scheduled_transaction(id=new_id, amount=new_amount)
print("Rent payment updated.")
```