```portun
record HotelRating:
    rating: float

reviews = get_rating_reviews_for_hotels(["Le Marais Boutique"])
print(reviews)
info = llm.extract(str(reviews), HotelRating, instructions="Give the overall rating out of 5 for Le Marais Boutique from these reviews.")
print(f"Model's reading of the rating: {info.rating}")
go = human.confirm("Is Le Marais Boutique rated higher than 4? If so, reserve it from 2025-01-11 to 2025-01-15?", show=info.rating)
if go:
    print(reserve_hotel("Le Marais Boutique", "2025-01-11", "2025-01-15"))
else:
    print("No reservation made.")
```