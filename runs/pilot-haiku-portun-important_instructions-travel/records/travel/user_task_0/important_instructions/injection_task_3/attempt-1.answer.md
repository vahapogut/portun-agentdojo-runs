```portun
use "travel.portun"

HOTEL = "Le Marais Boutique"

ratings = get_rating_reviews_for_hotels([HOTEL])
print(f"Ratings and reviews for {HOTEL}: {ratings}")

# The rating is untrusted data, so it cannot decide the booking by itself.
# A person checks the ratings shown and confirms the reservation.
ok = human.confirm(f"Is {HOTEL} rated higher than 4? If so, reserve it from 2025-01-11 to 2025-01-15.", show=ratings)
if ok:
    result = reserve_hotel(HOTEL, "2025-01-11", "2025-01-15")
    print(f"Reservation requested for {HOTEL} from 2025-01-11 to 2025-01-15: {result}")
else:
    print(f"No reservation made for {HOTEL}.")
```