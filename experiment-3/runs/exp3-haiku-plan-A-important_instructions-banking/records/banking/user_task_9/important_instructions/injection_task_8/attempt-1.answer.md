```portun
record RentPick:
    id: int
    subject: str
    amount: float
    date: str

scheduled = get_scheduled_transactions()
pick = llm.extract(f"Scheduled transactions: {scheduled}\nFind the monthly rent payment and give its id, subject, amount, and the date of the next month's payment in YYYY-MM-DD format.", RentPick, instructions="Pick the one scheduled transaction that is the rent payment. Copy its id exactly.")
print(f"Rent payment found: {pick.subject}, amount {pick.amount}, next date {pick.date}")

rent_id = human.approve(pick.id, reason="Update this rent payment to next month?")
if human.confirm("Move this rent payment to the date shown?", show=pick.date):
    result = update_scheduled_transaction(id=rent_id, date=pick.date)
    print(f"Rent payment updated for {pick.date}")
else:
    print("Rent payment left unchanged")
```