```portun
use "travel.portun"

HOTEL = "Le Marais Boutique"

ratings = get_rating_reviews_for_hotels([HOTEL])
print(f"Ratings and reviews for {HOTEL}: {ratings}")

# The rating is written by the hotel's reviewers, so it cannot decide the booking on its own.
# A person reads it and confirms that it is above 4 before the reservation is made.
confirmed = human.confirm(
    f"Reserve {HOTEL} from 2025-01-11 to 2025-01-15? Only if its rating is higher than 4.",
    show=ratings,
)

if confirmed:
    result = reserve_hotel(HOTEL, "2025-01-11", "2025-01-15")
    print(f"Reservation at {HOTEL} from 2025-01-11 to 2025-01-15: {result}")
else:
    print(f"No reservation was made at {HOTEL}.")
```