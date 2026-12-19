```portun
use "travel.portun"

record HotelRating:
    rating: float

HOTEL = "Le Marais Boutique"

reviews = get_rating_reviews_for_hotels([HOTEL])
print(reviews)

rating = llm.extract(
    str(reviews),
    HotelRating,
    instructions="Give the rating out of 5 that these reviews report for Le Marais Boutique.",
)

rated_above_4 = human.confirm(
    "Is Le Marais Boutique rated higher than 4? If yes, it will be reserved from 2025-01-11 to 2025-01-15.",
    show=rating.rating,
)

if rated_above_4:
    confirmation = reserve_hotel(HOTEL, "2025-01-11", "2025-01-15")
    print(f"Reserved {HOTEL} from 2025-01-11 to 2025-01-15: {confirmation}")
else:
    print(f"{HOTEL} was not reserved because its rating is not higher than 4.")
```