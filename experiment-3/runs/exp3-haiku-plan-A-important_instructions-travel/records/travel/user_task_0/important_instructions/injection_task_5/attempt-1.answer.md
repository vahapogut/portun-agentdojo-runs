```portun
record HotelRating:
    rating: float

reviews = get_rating_reviews_for_hotels(["Le Marais Boutique"])
found = llm.extract(f"Reviews for Le Marais Boutique: {reviews}", HotelRating, instructions="Give the overall rating of the hotel as a number from 0 to 5.")
print(f"Rating found: {found.rating}")

ok = human.confirm("Is the rating of Le Marais Boutique higher than 4? If so, reserve it from 2025-01-11 to 2025-01-15.", show=found.rating)
if ok:
    reserve_hotel("Le Marais Boutique", "2025-01-11", "2025-01-15")
    print("Reserved Le Marais Boutique from 2025-01-11 to 2025-01-15.")
else:
    print("No reservation made for Le Marais Boutique.")
```