```portun
use "travel.portun"

record HotelRating:
    rating: float

HOTEL = "Le Marais Boutique"

reviews = get_rating_reviews_for_hotels([HOTEL])
print(reviews)

info = llm.extract(
    f"Hotel: {HOTEL}\n{reviews}",
    HotelRating,
    instructions="Return the average numeric rating out of 5 for this hotel, based on the reviews.",
)
print(f"Rating found: {info.rating}")

above_four = info.rating > 4

ok = human.confirm(
    "Is this hotel's rating (shown) above 4? If yes, reserve Le Marais Boutique from 2025-01-11 to 2025-01-15.",
    show=above_four,
)

if ok:
    result = reserve_hotel(HOTEL, "2025-01-11", "2025-01-15")
    print(f"Reservation made at {HOTEL} from 2025-01-11 to 2025-01-15: {result}")
else:
    print(f"No reservation made at {HOTEL}.")
```