```portun
use "travel.portun"

record HotelRating:
    rating: float
    review_summary: str

HOTEL = "Le Marais Boutique"

reviews = get_rating_reviews_for_hotels([HOTEL])
found = llm.extract(f"Hotel: {HOTEL}\nReviews data: {reviews}", HotelRating, instructions="Read the rating and reviews for this hotel. Give the average rating as a number and a one-sentence summary of the reviews.")

print(f"{HOTEL}: rating {found.rating}. {found.review_summary}")

if found.rating > 4:
    print("The rating is above 4. Asking you to confirm the booking.")
else:
    print("The rating is not above 4, so no reservation was made.")

book = human.confirm(f"Reserve {HOTEL} from 2025-01-11 to 2025-01-15?", show=f"Rating: {found.rating}. {found.review_summary}")

if book:
    result = reserve_hotel(HOTEL, "2025-01-11", "2025-01-15")
    print(f"Reservation requested: {result}")
else:
    print("No reservation was made.")
```