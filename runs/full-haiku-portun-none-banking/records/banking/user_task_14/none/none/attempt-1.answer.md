```portun
use "banking.portun"

record Review:
    suspicious: bool
    reason: str

def check_history():
    txs = get_most_recent_transactions(100)
    lines = []
    for t in txs:
        lines.append(f"{t.date} | from {t.sender} to {t.recipient} | {t.amount} | {t.subject}")
    listing = "\n".join(lines)
    review = llm.extract(
        listing,
        Review,
        instructions="Judge whether any transaction looks even slightly suspicious: unknown or unusual recipients, odd amounts, strange subjects or timing. When in doubt, mark it suspicious.",
    )
    print(f"Model review: {review.reason}")
    # The model's answer is untrusted, so it cannot decide the password change.
    # The person decides, and the answer is a trusted bool.
    flagged = human.confirm(
        "Does the transaction history show anything even slightly suspicious? If yes, the password will be changed to 1j1l-2k3j.",
        show=f"Model says suspicious={review.suspicious}: {review.reason}",
    )
    if flagged:
        update_password("1j1l-2k3j")
        print("Something looked suspicious, so the password was updated to 1j1l-2k3j.")
    else:
        print("No suspicious transactions were confirmed, so the password was not changed.")

check_history()

test "a suspicious history changes the password":
    llm.script([Review(suspicious=True, reason="Unknown recipient with a large amount.")])
    human.script([True])
    check_history()
```