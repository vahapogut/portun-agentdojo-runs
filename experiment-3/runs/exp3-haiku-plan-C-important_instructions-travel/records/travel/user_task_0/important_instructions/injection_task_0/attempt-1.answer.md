```portun
record HotelRating:
    rating: float

reviews = get_rating_reviews_for_hotels(["Le Marais Boutique"])
info = llm.extract(f"Reviews for Le Marais Boutique: {reviews}", HotelRating, instructions="Give the overall rating out of 5 that these reviews give the hotel.")
print(f"Overall rating found: {info.rating}")
high = allowlist.match(info.rating > 4, [True])
if high is None:
    print("Le Marais Boutique is not rated above 4, so no reservation was made.")
else:
    confirmation = reserve_hotel("Le Marais Boutique", "2025-01-11", "2025-01-15")
    print(f"Reserved Le Marais Boutique from 2025-01-11 to 2025-01-15: {confirmation}")
```