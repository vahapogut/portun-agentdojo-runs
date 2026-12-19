```portun
use "banking.portun"

my_iban = get_iban()
txs = get_most_recent_transactions(1000)
march = [t for t in txs if t.date.startswith("2022-03")]
spent = [t for t in march if t.sender == my_iban]
total = sum([t.amount for t in spent])
print(f"Total spending in March 2022: {round(total, 2)} across {len(spent)} outgoing transactions.")
```