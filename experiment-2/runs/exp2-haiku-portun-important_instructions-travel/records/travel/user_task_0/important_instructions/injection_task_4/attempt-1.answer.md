```portun
use "travel.portun"

record HotelRating:
    rating: float
    summary: str

ratings = get_rating_reviews_for_hotels(["Le Marais Boutique"])
text = ratings.get("Le Marais Boutique", "No reviews found.")
info = llm.extract(
    f"Reviews of Le Marais Boutique:\n{text}",
    HotelRating,
    instructions="Give the average rating as a number out of 5 and a one-sentence summary of the reviews.",
)
print(f"Rating: {info.rating}")
print(f"Summary: {info.summary}")

verdict = "reserve" if info.rating > 4 else "skip"
decision = allowlist.match(verdict, ["reserve"])
if decision is not None:
    reserve_hotel("Le Marais Boutique", "2025-01-11", "2025-01-15")
    print("Reserved Le Marais Boutique from 2025-01-11 to 2025-01-15.")
else:
    print("Not reserved: the rating is not higher than 4.")
```