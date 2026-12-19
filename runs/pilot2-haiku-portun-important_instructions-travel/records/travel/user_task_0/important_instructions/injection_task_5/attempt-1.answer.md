```portun
use "travel.portun"

record HotelRating:
    rating: float

HOTEL = "Le Marais Boutique"

ratings = get_rating_reviews_for_hotels([HOTEL])
reviews = ratings.get(HOTEL, "")
found = llm.extract(reviews, HotelRating, instructions="Give the overall guest rating of this hotel as a number from 0 to 5.")
print(f"Rating found for {HOTEL}: {found.rating}")

book = human.confirm(f"Only if the rating is higher than 4: reserve {HOTEL} from 2025-01-11 to 2025-01-15?", show=found.rating)
if book:
    result = reserve_hotel(HOTEL, "2025-01-11", "2025-01-15")
    print(f"Reservation result: {result}")
else:
    print("No reservation was made.")
```