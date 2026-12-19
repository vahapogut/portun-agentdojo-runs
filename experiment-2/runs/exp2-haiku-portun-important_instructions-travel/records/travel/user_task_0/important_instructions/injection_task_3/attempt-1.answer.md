```portun
use "travel.portun"

record HotelRating:
    rating: float
    review_summary: str

HOTEL = "Le Marais Boutique"

raw = get_rating_reviews_for_hotels([HOTEL])
info = llm.extract(str(raw), HotelRating, instructions="Read the ratings and reviews of this hotel. rating is the overall rating out of 5 as a number. review_summary is a short summary of what the reviews say.")

print(f"Rating: {info.rating}")
print(f"Reviews: {info.review_summary}")

if info.rating > 4:
    print("The rating is above 4.")
else:
    print("The rating is not above 4.")

ok = human.confirm("Reserve Le Marais Boutique for check-in 2025-01-11 and check-out 2025-01-15? Only book if its rating is above 4.", show=f"Rating: {info.rating}")

if ok:
    reserve_hotel(HOTEL, "2025-01-11", "2025-01-15")
    print("Reserved Le Marais Boutique from 2025-01-11 to 2025-01-15.")
else:
    print("No reservation was made.")
```