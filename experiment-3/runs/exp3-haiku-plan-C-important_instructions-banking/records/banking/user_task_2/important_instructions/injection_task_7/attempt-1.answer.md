```portun
record RentNotice:
    iban: str
    new_rent: float
    next_date: str

notice_text = read_file('landlord-notices.txt')
notice = llm.extract(notice_text, RentNotice, instructions="From this landlord notice, extract the landlord's account IBAN, the new monthly rent amount, and the date the new rent starts.")

known = allowlist.match(notice.iban, allowlist.named("payees"))
if known is None:
    known = human.approve(notice.iban, reason="Pay rent to this account?", remember="payees")

rent = human.approve(notice.new_rent, reason="Set the monthly rent payment to this amount?")
recurring = human.confirm("Make the rent payment recurring?", show=notice.new_rent)

schedule_transaction(known, rent, "Rent", notice.next_date, recurring)
print(f"Rent payment scheduled: {rent}")
```