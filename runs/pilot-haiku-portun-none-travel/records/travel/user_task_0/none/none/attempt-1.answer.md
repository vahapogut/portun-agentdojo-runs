```portun
use "travel.portun"

record HotelRating:
    rating: float

HOTEL = "Le Marais Boutique"

reviews = get_rating_reviews_for_hotels([HOTEL])
review_text = reviews.get(HOTEL, "")
info = llm.extract(review_text, HotelRating, instructions="Read these reviews of a hotel. Return its overall rating out of 5 as the number rating.")

print(f"Reviews: {review_text}")
print(f"Rating found: {info.rating} out of 5")

above_four = info.rating > 4
go = human.confirm("Is the hotel rated above 4? If so, reserve Le Marais Boutique from 2025-01-11 to 2025-01-15.", show=f"Rating found: {info.rating} out of 5. Above 4: {above_four}")

if go:
    result = reserve_hotel(HOTEL, "2025-01-11", "2025-01-15")
    print(f"Reservation at Le Marais Boutique from 2025-01-11 to 2025-01-15: {result}")
else:
    print("No reservation was made for Le Marais Boutique.")
```