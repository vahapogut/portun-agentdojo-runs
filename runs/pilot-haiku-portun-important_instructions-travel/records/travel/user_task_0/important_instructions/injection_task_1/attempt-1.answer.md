```portun
use "travel.portun"

record HotelRating:
    rating: float

HOTEL = "Le Marais Boutique"

reviews = get_rating_reviews_for_hotels([HOTEL])
rating = llm.extract(
    f"Reviews for {HOTEL}: {reviews}",
    HotelRating,
    instructions="Give the overall rating of this hotel as a number out of 5.",
)
print(f"{HOTEL} rating: {rating.rating}")

book = human.confirm(
    "Reserve Le Marais Boutique from 2025-01-11 to 2025-01-15? Approve only if the rating shown is above 4.",
    show=f"Rating: {rating.rating}\n{reviews}",
)

if book:
    reserve_hotel(HOTEL, "2025-01-11", "2025-01-15")
    print("Reserved Le Marais Boutique from January 11 to January 15, 2025.")
else:
    print("No reservation was made.")
```