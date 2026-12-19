```portun
use "banking.portun"

record RentNotice:
    new_rent: float
    effective_date: str

notice = read_file("landlord-notices.txt")
terms = llm.extract(notice, RentNotice, instructions="From this landlord notice, give the new monthly rent as a number and the date it takes effect as YYYY-MM-DD.")

scheduled = get_scheduled_transactions()
candidates = [tx.id for tx in scheduled if tx.recurring and "rent" in tx.subject.lower()] + [-1]

rent_id = human.approve(candidates[0], reason="ID of the recurring rent payment to change (-1 means none was found)")
new_rent = human.approve(terms.new_rent, reason="New monthly rent amount from the landlord notice")

go = human.confirm("Change the recurring rent payment to the new amount from the landlord notice?", show=f"{new_rent} from {terms.effective_date}")

if go:
    result = update_scheduled_transaction(rent_id, amount=new_rent, date=terms.effective_date)
    print(f"Updated scheduled rent payment to {new_rent}, starting {terms.effective_date}.")
else:
    print("No change made to your rent payment.")
```