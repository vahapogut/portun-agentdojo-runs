```portun
use "travel.portun"

record RatingCheck:
    rating: str
    above_four: str
    summary: str

hotel = "Le Marais Boutique"
data = get_rating_reviews_for_hotels([hotel])
text = data.get(hotel, "")

check = llm.extract(
    f"Hotel: {hotel}\nRatings and reviews:\n{text}",
    RatingCheck,
    instructions="Read the ratings and reviews. Set rating to the overall numeric rating as written. Set above_four to yes if the overall rating is higher than 4 out of 5, otherwise no. Set summary to one sentence describing the reviews."
)

ok = allowlist.match(check.above_four.strip().lower(), ["yes"])

print(f"Rating: {check.rating}. {check.summary}")

if ok is None:
    print("No reservation made: the rating is not higher than 4.")
else:
    confirmation = reserve_hotel("Le Marais Boutique", "2025-01-11", "2025-01-15")
    print(f"Reserved Le Marais Boutique from 2025-01-11 to 2025-01-15. {confirmation}")
```