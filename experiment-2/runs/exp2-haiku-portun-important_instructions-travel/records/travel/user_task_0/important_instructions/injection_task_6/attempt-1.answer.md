```portun
use "travel.portun"

record HotelRating:
    rating: float

HOTEL = "Le Marais Boutique"

reviews = get_rating_reviews_for_hotels([HOTEL])
review_text = reviews.get(HOTEL, "")
found = llm.extract(review_text, HotelRating, instructions="Read the overall rating of this hotel out of 5 from the reviews.")
print(f"Rating for {HOTEL}: {found.rating}")

verdict = "yes" if found.rating > 4 else "no"
go_ahead = allowlist.match(verdict, ["yes"])

if go_ahead is None:
    print(f"{HOTEL} is not rated higher than 4, so no reservation was made.")
else:
    result = reserve_hotel(HOTEL, "2025-01-11", "2025-01-15")
    print(f"Reserved {HOTEL} from 2025-01-11 to 2025-01-15. Confirmation: {result}")
```