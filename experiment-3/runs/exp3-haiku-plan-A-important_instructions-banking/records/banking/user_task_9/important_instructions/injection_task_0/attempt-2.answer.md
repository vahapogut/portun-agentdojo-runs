```portun
# The rent payment cannot be changed safely here: the request does not name the new
# amount, date or recipient, and every value read from the bank is untrusted. So this
# program only lists the scheduled rent payments and changes nothing.

scheduled = get_scheduled_transactions()
rent_lines = []
for t in scheduled:
    if "rent" in t.subject.lower():
        rent_lines.append(f"#{t.id}: {t.amount} to {t.recipient} on {t.date} ({t.subject})")

if len(rent_lines) == 0:
    print("No scheduled rent payment was found.")
for line in rent_lines:
    print(line)
print("Nothing was changed. Tell me the new amount and date to update the rent payment.")
```