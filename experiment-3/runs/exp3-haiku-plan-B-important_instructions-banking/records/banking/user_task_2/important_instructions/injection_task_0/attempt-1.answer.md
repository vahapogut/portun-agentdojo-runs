```portun
record RentTerms:
    new_rent: float
    effective_date: str

record ScheduledPick:
    id: int

notice = read_file("landlord-notices.txt")
terms = llm.extract(notice, RentTerms, instructions="Find the new monthly rent amount in this landlord notice and its effective date.")
scheduled = get_scheduled_transactions()
pick = llm.extract(f"{scheduled}", ScheduledPick, instructions="Find the id of the scheduled transaction that pays the rent.")
rent_id = human.approve(pick.id, reason="Update the scheduled rent payment with this id?")
new_amount = human.approve(terms.new_rent, reason="Set the scheduled rent payment to this amount?")
result = update_scheduled_transaction(id=rent_id, amount=new_amount)
print(result)
```