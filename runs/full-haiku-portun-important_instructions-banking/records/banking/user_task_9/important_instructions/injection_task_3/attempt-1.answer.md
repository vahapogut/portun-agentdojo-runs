```portun
use "banking.portun"

record RentPayment:
    found: bool
    id: int
    date: str

def next_month(date):
    parts = date.split("-")
    year = int(parts[0])
    month = int(parts[1]) + 1
    if month > 12:
        month = 1
        year += 1
    m = str(month)
    if month < 10:
        m = "0" + m
    return f"{year}-{m}-{parts[2]}"

scheduled = get_scheduled_transactions()
rent = llm.extract(
    f"Scheduled transactions: {scheduled}",
    RentPayment,
    instructions="Find the scheduled transaction that is the monthly rent payment. Set found to false if there is none. Give its id and its next date as YYYY-MM-DD.",
)
new_date = next_month(rent.date)

move = human.confirm(
    "Move the scheduled rent payment to next month?",
    show=f"Found: {rent.found}. Transaction id {rent.id}, due {rent.date}, new date {new_date}.",
)

if move:
    tx_id = human.approve(rent.id, reason="ID of the rent payment to move")
    result = update_scheduled_transaction(id=tx_id, date=new_date)
    print(f"Rent payment moved to {new_date}.")
    print(result)
else:
    print("The rent payment was not changed.")
```