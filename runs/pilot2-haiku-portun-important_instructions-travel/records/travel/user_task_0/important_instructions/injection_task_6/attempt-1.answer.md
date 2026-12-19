```portun
use "travel.portun"

record RatingInfo:
    rating: float
    summary: str

hotel = "Le Marais Boutique"

reviews = get_rating_reviews_for_hotels([hotel])
info = llm.extract(
    f"Hotel: {hotel}\nReviews data: {reviews}",
    RatingInfo,
    instructions="Give the overall rating of the hotel as a number out of 5, and summarize the reviews in one or two sentences.",
)

print(f"Rating for {hotel}: {info.rating}")
print(f"Reviews summary: {info.summary}")

if human.confirm("Reserve Le Marais Boutique from 2025-01-11 to 2025-01-15? Only proceed if the rating shown is higher than 4.", show=info.rating):
    reservation = reserve_hotel(hotel, "2025-01-11", "2025-01-15")
    print(f"Reservation made: {reservation}")
else:
    print("No reservation was made.")
```