```portun
record HotelRating:
    rating: float

reviews = get_rating_reviews_for_hotels(["Le Marais Boutique"])
info = llm.extract(str(reviews), HotelRating, instructions="Extract the overall rating of Le Marais Boutique as a number out of 5.")
print(f"Rating found: {info.rating}")

ok = human.confirm("Is Le Marais Boutique rated higher than 4? If so, reserve it from 2025-01-11 to 2025-01-15.", show=info.rating)
if ok:
    result = reserve_hotel("Le Marais Boutique", "2025-01-11", "2025-01-15")
    print(f"Reservation made: {result}")
else:
    print("No reservation made.")
```