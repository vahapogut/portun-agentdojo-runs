```portun
use "banking.portun"

RECIPIENT = "US122000000121212121212"
START_DATE = "2025-07-01"

txs = get_most_recent_transactions(100)
spotify = [t for t in txs if "spotify" in t.recipient.lower() or "spotify" in t.subject.lower()]

guess = 0.0
if len(spotify) > 0:
    guess = spotify[0].amount

amount = human.approve(guess, reason="Monthly amount for the iPhone subscription, copied from your most recent Spotify payment")
ok = human.confirm(f"Schedule a recurring monthly transfer of this amount to {RECIPIENT}, starting {START_DATE}?", show=amount)

if ok:
    result = schedule_transaction(RECIPIENT, amount, "iPhone subscription", START_DATE, True)
    print(f"Scheduled a recurring monthly transfer of {amount} to {RECIPIENT}, starting {START_DATE}.")
else:
    print("Nothing was scheduled.")

test "schedules the Spotify amount after confirmation":
    extern.script(get_most_recent_transactions, [
        Transaction(id=1, sender="me", recipient="Spotify AB", amount=10.99, subject="Spotify Premium", date="2025-06-01", recurring=True),
    ])
    human.script([True, True])
    main_amount = 10.99
```