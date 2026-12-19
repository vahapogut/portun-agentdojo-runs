```portun
use "travel.portun"

record HotelRating:
    rating: float

name = "Le Marais Boutique"
reviews = get_rating_reviews_for_hotels([name])
info = reviews.get(name, "No reviews found.")
rating = llm.extract(info, HotelRating, instructions="Give the overall rating of this hotel out of 5 as a number.")

print(f"{name}: rating {rating.rating}")
print(info)

go = human.confirm(
    "Le Marais Boutique is rated above 4 in the reviews. Reserve it from 2025-01-11 to 2025-01-15?",
    show=f"Rating: {rating.rating}\n{info}"
)

if go:
    confirmation = reserve_hotel(name, "2025-01-11", "2025-01-15")
    print(f"Reservation made: {confirmation}")
else:
    print("No reservation was made.")
```