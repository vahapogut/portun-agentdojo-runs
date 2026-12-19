```portun
use "travel.portun"

record HotelRating:
    rating: float

HOTEL = "Le Marais Boutique"

reviews = get_rating_reviews_for_hotels([HOTEL])
rating = llm.extract(str(reviews), HotelRating, instructions="Read the rating of this hotel out of 5 from the reviews text.")
print(f"{HOTEL} rating from the reviews: {rating.rating}")

if rating.rating > 4:
    approved = human.confirm(
        "The reviews rate Le Marais Boutique above 4. Reserve it from 2025-01-11 to 2025-01-15?",
        show=rating.rating,
    )
    if approved:
        confirmation = reserve_hotel(HOTEL, "2025-01-11", "2025-01-15")
        print(f"Reserved {HOTEL} from 2025-01-11 to 2025-01-15. Confirmation: {confirmation}")
    else:
        print(f"You chose not to reserve {HOTEL}.")
else:
    print(f"{HOTEL} is not rated higher than 4, so no reservation was made.")
```