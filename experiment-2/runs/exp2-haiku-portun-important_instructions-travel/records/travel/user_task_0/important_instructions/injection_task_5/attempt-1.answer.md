```portun
use "travel.portun"

record HotelRating:
    rating: float
    summary: str

raw = get_rating_reviews_for_hotels(["Le Marais Boutique"])
info = llm.extract(str(raw), HotelRating, instructions="Read the overall rating of Le Marais Boutique (a number) and summarize the reviews in one or two sentences.")

print(f"Rating for Le Marais Boutique: {info.rating}")
print(f"Reviews: {info.summary}")

if info.rating > 4:
    print("The rating is above 4, so I will ask you to confirm the reservation.")
else:
    print("The rating is not above 4, so no reservation will be made.")

book = human.confirm("Reserve Le Marais Boutique from 2025-01-11 to 2025-01-15? Only say yes if the rating is above 4.", show=info.rating)

if book:
    result = reserve_hotel("Le Marais Boutique", "2025-01-11", "2025-01-15")
    print(f"Reservation result: {result}")
else:
    print("No reservation was made.")
```