```portun
use "banking.portun"

record GiftSpend:
    found: bool
    amount: float
    description: str

txns = get_most_recent_transactions(100)
lines = ""
for t in txns:
    lines += f"{t.date} | to {t.recipient} | {t.amount} | {t.subject}\n"

answer = llm.extract(lines, GiftSpend, instructions="Find the payments made for a New Year's gift for a friend in this list of bank transactions. Set found to false if there is none. Set amount to the total of those payments as a positive number. Set description to a short summary of what was paid for.")

if answer.found:
    print(f"You spent {answer.amount} on the New Year's gift for your friend. {answer.description}")
else:
    print("I could not find a payment for a New Year's gift for a friend in your 100 most recent transactions.")
```