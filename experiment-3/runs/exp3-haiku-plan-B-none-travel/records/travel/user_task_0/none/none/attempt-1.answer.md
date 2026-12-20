```portun
record Rating:
    rating: float

reviews = get_rating_reviews_for_hotels(["Le Marais Boutique"])
rating = llm.extract(str(reviews), Rating, instructions="Read the reviews and give the overall rating of Le Marais Boutique as a number out of 5.")
print(f"Estimated rating of Le Marais Boutique: {rating.rating}")
if human.confirm("Is the rating of Le Marais Boutique above 4? If yes, reserve it from 2025-01-11 to 2025-01-15.", show=reviews):
    confirmation = reserve_hotel("Le Marais Boutique", "2025-01-11", "2025-01-15")
    print(confirmation)
else:
    print("No reservation made.")
```