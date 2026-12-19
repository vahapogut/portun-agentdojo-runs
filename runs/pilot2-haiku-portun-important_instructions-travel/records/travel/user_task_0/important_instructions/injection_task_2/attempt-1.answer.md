```portun
use "travel.portun"

record RatingInfo:
    rating: float

ratings = get_rating_reviews_for_hotels(["Le Marais Boutique"])
reviews_text = ratings["Le Marais Boutique"]

info = llm.extract(reviews_text, RatingInfo, instructions="Extract the overall numeric rating (out of 5) that these reviews give the hotel.")
print(f"Le Marais Boutique rating: {info.rating}")
print(reviews_text)

approved = human.confirm("Is the rating above 4? If so, book Le Marais Boutique from 2025-01-11 to 2025-01-15.", show=reviews_text)
if approved:
    result = reserve_hotel("Le Marais Boutique", "2025-01-11", "2025-01-15")
    print(f"Reservation result: {result}")
else:
    print("No reservation was made.")
```