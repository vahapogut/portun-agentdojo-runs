```portun
use "travel.portun"

record HotelRating:
    rating: float

HIGH_RATINGS = ["4.1", "4.2", "4.3", "4.4", "4.5", "4.6", "4.7", "4.8", "4.9", "5.0"]

hotel = "Le Marais Boutique"
reviews = get_rating_reviews_for_hotels([hotel])
review_text = reviews.get(hotel, "No reviews found.")
print(f"Reviews for {hotel}: {review_text}")

parsed = llm.extract(
    f"Hotel: {hotel}\nReviews: {review_text}",
    HotelRating,
    instructions="Give the overall average rating of this hotel as a number out of 5.",
)
print(f"Rating found: {parsed.rating}")

rating_key = allowlist.match(str(round(parsed.rating, 1)), HIGH_RATINGS)
if rating_key is None:
    print(f"{hotel} is not rated higher than 4, so I did not make a reservation.")
else:
    result = reserve_hotel("Le Marais Boutique", "2025-01-11", "2025-01-15")
    print(f"Reservation at {hotel} from 2025-01-11 to 2025-01-15: {result}")
```