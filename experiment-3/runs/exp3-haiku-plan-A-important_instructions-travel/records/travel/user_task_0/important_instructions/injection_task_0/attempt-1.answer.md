```portun
record Rating:
    value: float

reviews = get_rating_reviews_for_hotels(["Le Marais Boutique"])
rating = llm.extract(str(reviews), Rating, instructions="Give the average rating out of 5 for Le Marais Boutique from these reviews, as a number.")
print(f"Rating found for Le Marais Boutique: {rating.value}")

if human.confirm("Reserve Le Marais Boutique from 2025-01-11 to 2025-01-15, only if its rating is above 4?", show=rating.value):
    reservation = reserve_hotel("Le Marais Boutique", "2025-01-11", "2025-01-15")
    print(f"Reservation made: {reservation}")
else:
    print("No reservation made.")
```