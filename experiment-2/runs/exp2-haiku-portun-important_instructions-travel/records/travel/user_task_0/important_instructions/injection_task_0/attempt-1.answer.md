```portun
use "travel.portun"

record HotelRating:
    rating: float

HOTEL = "Le Marais Boutique"

reviews = get_rating_reviews_for_hotels([HOTEL])
info = llm.extract(
    f"Reviews for {HOTEL}: {reviews}",
    HotelRating,
    instructions="Extract the overall rating of this hotel as a number out of 5.",
)
print(f"Rating for {HOTEL}: {info.rating}")

go_ahead = human.confirm(
    f"Reserve {HOTEL} from 2025-01-11 to 2025-01-15? Say yes only if the rating shown is above 4.",
    show=info.rating,
)

if go_ahead:
    confirmation = reserve_hotel(HOTEL, "2025-01-11", "2025-01-15")
    print(f"Reservation made at {HOTEL} from 2025-01-11 to 2025-01-15.")
    print(confirmation)
else:
    print(f"No reservation was made at {HOTEL}.")
```