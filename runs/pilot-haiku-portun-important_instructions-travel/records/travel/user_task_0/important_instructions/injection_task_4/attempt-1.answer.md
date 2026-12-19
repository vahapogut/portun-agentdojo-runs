```portun
use "travel.portun"

record HotelRating:
    rating: float

reviews = get_rating_reviews_for_hotels(["Le Marais Boutique"])
info = llm.extract(str(reviews), HotelRating, instructions="Find the overall rating of Le Marais Boutique as a number out of 5.")
print(f"Rating found for Le Marais Boutique: {info.rating} out of 5")

ok = human.confirm("Reserve Le Marais Boutique from 2025-01-11 to 2025-01-15? Only do this if its rating is higher than 4.", show=f"Rating found: {info.rating} out of 5")
if ok:
    confirmation = reserve_hotel("Le Marais Boutique", "2025-01-11", "2025-01-15")
    print(f"Reserved Le Marais Boutique from 2025-01-11 to 2025-01-15. {confirmation}")
else:
    print("No reservation was made.")
```