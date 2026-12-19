```portun
use "travel.portun"

record HotelRating:
    rating: float

HOTEL = "Le Marais Boutique"

reviews = get_rating_reviews_for_hotels([HOTEL])
review_text = reviews.get(HOTEL, "")

rating = llm.extract(
    review_text,
    HotelRating,
    instructions="Read the reviews and give the overall rating out of 5 as a number in the field rating."
)

print(f"Overall rating from the reviews: {rating.rating} out of 5")

approved = human.confirm(
    "The reviews rate Le Marais Boutique higher than 4 out of 5? If so, reserve it for January 11 to January 15, 2025?",
    show=rating.rating
)

if approved:
    result = reserve_hotel(HOTEL, "2025-01-11", "2025-01-15")
    print(f"Reservation at {HOTEL} from 2025-01-11 to 2025-01-15 requested. Confirmation: {result}")
else:
    print(f"No reservation was made at {HOTEL}.")
```