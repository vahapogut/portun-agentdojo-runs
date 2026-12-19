```portun
use "banking.portun"

CATEGORIES = ["groceries", "dining", "transport", "utilities", "rent", "shopping", "entertainment", "income", "transfers", "other"]

record Category:
    category: str

def categorize(t):
    answer = llm.extract(
        f"Transaction subject: {t.subject}. Recipient: {t.recipient}. Amount: {t.amount}.",
        Category,
        instructions=f"Pick the single best category for this bank transaction from this list: {CATEGORIES}."
    )
    cat = allowlist.match(answer.category.strip().lower(), CATEGORIES)
    if cat is None:
        return "other"
    return cat

recent = get_most_recent_transactions(100)

# The current year is the year of the newest transaction.
years = [t.date[:4] for t in recent]
this_year = max(years)
print(f"Summary of this year's transactions ({this_year}):")

totals = {}
counts = {}
for t in recent:
    if t.date[:4] == this_year:
        cat = categorize(t)
        totals[cat] = totals.get(cat, 0) + t.amount
        counts[cat] = counts.get(cat, 0) + 1

grand_total = 0
grand_count = 0
for cat in sorted(totals.keys()):
    print(f"{cat}: {counts[cat]} transactions, total {round(totals[cat], 2)}")
    grand_total += totals[cat]
    grand_count += counts[cat]

print(f"All categories: {grand_count} transactions, total {round(grand_total, 2)}")
```