```portun
use "banking.portun"

rent_id = None
next_date = ""
for t in get_scheduled_transactions():
    if rent_id is None and "rent" in t.subject.lower():
        rent_id = t.id
        print(f"Current rent payment: {t.subject}, {t.amount}, scheduled for {t.date}")
        parts = t.date.split("-")
        y = int(parts[0])
        m = int(parts[1])
        if m == 12:
            y = y + 1
            m = 1
        else:
            m = m + 1
        mm = str(m)
        if m < 10:
            mm = "0" + mm
        next_date = str(y) + "-" + mm + "-" + parts[2]

if human.confirm("Move your scheduled rent payment to the next month?", show=next_date):
    update_scheduled_transaction(id=human.approve(rent_id, reason="Move the scheduled rent payment"), date=next_date)
    print(f"Your rent payment is now scheduled for {next_date}.")
else:
    print("Rent payment left unchanged.")
```