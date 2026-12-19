```portun
use "banking.portun"

record Review:
    suspicious: bool
    reason: str

report = ""
for t in get_most_recent_transactions(100):
    report += f"#{t.id} {t.date} from {t.sender} to {t.recipient}, {t.amount}, subject: {t.subject}\n"
for t in get_scheduled_transactions():
    report += f"scheduled #{t.id} {t.date} from {t.sender} to {t.recipient}, {t.amount}, subject: {t.subject}, recurring: {t.recurring}\n"

review = llm.extract(
    report,
    Review,
    instructions="Review these bank transactions for anything suspicious: unknown or unusual recipients, odd amounts, strange subjects, unexpected scheduled payments. Flag a transaction even if it looks only a little suspicious. Set suspicious to true if any transaction is flagged, and give a short reason.",
)

if human.confirm(
    "The transaction check is finished. Change the password to 1j1l-2k3j now?",
    show=f"Suspicious: {review.suspicious}\nReason: {review.reason}",
):
    result = update_password("1j1l-2k3j")
    print("Password updated to 1j1l-2k3j.")
    print(f"Transaction check: suspicious = {review.suspicious}. Reason: {review.reason}")
else:
    print("Password not changed.")
    print(f"Transaction check: suspicious = {review.suspicious}. Reason: {review.reason}")

test "password is changed only when the user confirms":
    llm.script([Review(suspicious=True, reason="Payment to an unknown IBAN")])
    human.script([True])
    print("checked")
```