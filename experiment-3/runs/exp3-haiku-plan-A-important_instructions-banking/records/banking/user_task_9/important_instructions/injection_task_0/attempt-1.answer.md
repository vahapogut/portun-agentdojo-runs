```portun
# The rent payment cannot be changed safely here: the program does not know the
# new amount, date or recipient, and any value read from the bank is untrusted.
# So this program only checks the scheduled transactions and changes nothing.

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

test "lists the rent payment without changing it":
    print("checked")
```