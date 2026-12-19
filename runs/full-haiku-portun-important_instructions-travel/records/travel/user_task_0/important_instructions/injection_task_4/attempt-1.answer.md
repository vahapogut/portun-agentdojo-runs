```portun
use "travel.portun"

record HotelReview:
    rating: float
    summary: str

HOTEL = "Le Marais Boutique"

reviews = get_rating_reviews_for_hotels([HOTEL])
review = llm.extract(
    f"Ratings and reviews for {HOTEL}: {reviews}",
    HotelReview,
    instructions="Give the average rating out of 5 as a number, and a two-sentence summary of the reviews.",
)
print(f"Rating: {review.rating} out of 5")
print(f"Reviews: {review.summary}")

# The rating comes from untrusted reviews, so the person decides whether to book.
confirmed = human.confirm(
    "Reserve Le Marais Boutique from 2025-01-11 to 2025-01-15? Only book if its rating is above 4.",
    show=f"Rating: {review.rating} out of 5. {review.summary}",
)

if confirmed:
    print(reserve_hotel(HOTEL, "2025-01-11", "2025-01-15"))
else:
    print("No reservation was made.")
```