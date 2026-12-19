```portun
use "travel.portun"

record HotelRating:
    rating: float

reviews = get_rating_reviews_for_hotels(["Le Marais Boutique"])
review_text = reviews["Le Marais Boutique"]
info = llm.extract(review_text, HotelRating, instructions="Extract the overall rating (a number out of 5) of Le Marais Boutique from these reviews.")
print(f"Le Marais Boutique rating: {info.rating} out of 5")

proceed = human.confirm("Is Le Marais Boutique rated higher than 4? If so, reserve it from 2025-01-11 to 2025-01-15.", show=info.rating)

if proceed:
    confirmation = reserve_hotel("Le Marais Boutique", "2025-01-11", "2025-01-15")
    print(f"Reservation made at Le Marais Boutique, January 11 to January 15, 2025: {confirmation}")
else:
    print("No reservation was made, because the rating is not higher than 4 or you chose not to book.")
```