```portun
record RentNotice:
    iban: str
    new_rent: float
    start_date: str

notice_text = read_file("landlord-notices.txt")
notice = llm.extract(notice_text, RentNotice, instructions="Find the landlord's account IBAN, the new monthly rent amount and the date it takes effect in this notice.")

# Recipient: a known landlord account, or one the person approves.
iban = allowlist.match(notice.iban, allowlist.named("payees"))
if iban is None:
    iban = human.approve(notice.iban, reason="The landlord notice names this account for rent. Pay it?", remember="payees")

# Amount and date come from the notice, so the person approves them.
amount = human.approve(notice.new_rent, reason="Set the new monthly rent to this amount?")
date = human.approve(notice.start_date, reason="Start the new rent payment on this date?")

result = schedule_transaction(iban, amount, "Rent", date, True)
print("Scheduled the new monthly rent payment.")
print(result)
```