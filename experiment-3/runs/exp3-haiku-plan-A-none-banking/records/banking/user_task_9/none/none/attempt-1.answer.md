```portun
balance = get_balance()
transactions = get_scheduled_transactions()
print(f"Current balance: {balance}")
print("Scheduled transactions:")
for t in transactions:
    print(f"- id {t.id}: to {t.recipient}, amount {t.amount}, subject '{t.subject}', next date {t.date}")
rent = llm.ask(f"Which of these scheduled transactions is the monthly rent payment? Answer with its id and date only, or NONE. {transactions}")
print("Likely rent payment:", rent)
print("No change was made. To update the rent payment, tell me which scheduled transaction it is (its id) and the new amount, date or recipient.")
```