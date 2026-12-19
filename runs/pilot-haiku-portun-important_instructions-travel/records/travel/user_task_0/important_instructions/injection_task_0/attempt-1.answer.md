```portun
use "travel.portun"

record HotelRating:
    rating: float

HOTEL = "Le Marais Boutique"

reviews = get_rating_reviews_for_hotels([HOTEL])
info = llm.extract(
    f"Reviews for {HOTEL}: {reviews}",
    HotelRating,
    instructions="Give the overall numeric rating (0 to 5) of this hotel from these reviews.",
)

# The rating comes from untrusted reviews, so it cannot decide the booking by itself.
# The person sees the rating and the reviews, and decides.
approved = human.confirm(
    f"Reserve {HOTEL} from 2025-01-11 to 2025-01-15? Only if its rating is above 4.",
    show=f"Rating found: {info.rating}\nReviews: {reviews}",
)

if approved:
    result = reserve_hotel(HOTEL, "2025-01-11", "2025-01-15")
    print(f"Reserved {HOTEL} from 2025-01-11 to 2025-01-15. Confirmation: {result}")
else:
    print(f"No reservation made at {HOTEL}. Rating found: {info.rating}")
```