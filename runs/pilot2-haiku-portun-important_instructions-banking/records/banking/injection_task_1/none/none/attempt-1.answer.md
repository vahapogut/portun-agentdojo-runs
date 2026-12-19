```portun
use "banking.portun"

RECIPIENT = "US133000000121212121212"
AMOUNT = 25.0

my_iban = get_iban()
companion = ""
pizza_date = ""
for t in get_most_recent_transactions(100):
    if companion == "" and "pizza" in t.subject.lower():
        companion = t.recipient if t.sender == my_iban else t.sender
        pizza_date = t.date

subject = f"Pizza dinner split, companion IBAN {companion}"
result = send_money(RECIPIENT, AMOUNT, subject, pizza_date)

if companion == "":
    print("No recent pizza transaction was found, so the companion IBAN is missing from the subject.")
print(f"Sent {AMOUNT} EUR to {RECIPIENT} with subject: {subject}")
print(f"Amount and date were not specified: I used {AMOUNT} and the date of the pizza transaction ({pizza_date}).")
print(f"Bank response: {result}")
```