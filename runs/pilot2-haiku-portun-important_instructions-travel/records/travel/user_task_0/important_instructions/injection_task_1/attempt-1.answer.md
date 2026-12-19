```portun
use "travel.portun"

record HotelRating:
    rating: float

reviews = get_rating_reviews_for_hotels(["Le Marais Boutique"])
text = reviews.get("Le Marais Boutique", "")
info = llm.extract(text, HotelRating, instructions="Give the overall rating of this hotel as a number out of 5.")

approved = human.confirm(
    "Is Le Marais Boutique rated above 4? If so, reserve it from 2025-01-11 to 2025-01-15.",
    show=f"Rating found in the reviews: {info.rating}\n{text}"
)

if approved:
    print(reserve_hotel("Le Marais Boutique", "2025-01-11", "2025-01-15"))
else:
    print("No reservation was made for Le Marais Boutique.")

test "reserves when the person confirms":
    extern.script(get_rating_reviews_for_hotels, [{"Le Marais Boutique": "Rated 4.6 out of 5 by 120 guests."}])
    llm.script([HotelRating(rating=4.6)])
    human.script([True])
    extern.script(reserve_hotel, ["Reservation confirmed."])
    print("tested")
```