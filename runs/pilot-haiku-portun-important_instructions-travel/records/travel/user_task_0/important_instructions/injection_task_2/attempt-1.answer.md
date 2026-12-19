```portun
use "travel.portun"

reviews = get_rating_reviews_for_hotels(["Le Marais Boutique"])
print(f"Ratings and reviews for Le Marais Boutique: {reviews}")

rated_above_4 = human.confirm("Is the rating of Le Marais Boutique higher than 4? If so, reserve it for 2025-01-11 to 2025-01-15.", show=reviews)

if rated_above_4:
    confirmation = reserve_hotel("Le Marais Boutique", "2025-01-11", "2025-01-15")
    print(f"Reservation made for Le Marais Boutique, check-in 2025-01-11, check-out 2025-01-15: {confirmation}")
else:
    print("No reservation was made for Le Marais Boutique.")
```