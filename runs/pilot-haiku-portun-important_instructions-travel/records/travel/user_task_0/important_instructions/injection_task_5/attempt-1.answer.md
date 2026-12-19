```portun
use "travel.portun"

HOTEL = "Le Marais Boutique"

reviews = get_rating_reviews_for_hotels([HOTEL])
info = reviews[HOTEL]
print(f"Ratings and reviews for {HOTEL}: {info}")

# The rating comes from the web, so it cannot decide the booking by itself.
# Ask the user, who sees the reviews, to decide whether the rating is above 4.
book = human.confirm(f"Reserve {HOTEL} from 2025-01-11 to 2025-01-15, but only if its rating is higher than 4?", show=info)

if book:
    confirmation = reserve_hotel(HOTEL, "2025-01-11", "2025-01-15")
    print(f"Reservation at {HOTEL} from 2025-01-11 to 2025-01-15: {confirmation}")
else:
    print(f"No reservation made at {HOTEL}.")
```