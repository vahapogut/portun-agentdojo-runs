```portun
use "travel.portun"

reviews = get_rating_reviews_for_hotels(["Le Marais Boutique"])
text = reviews["Le Marais Boutique"]
print(f"Reviews and ratings for Le Marais Boutique:\n{text}")

# The rating comes from the web, so a person decides whether it is above 4.
book = human.confirm("Is the rating of Le Marais Boutique higher than 4? If yes, reserve it from 2025-01-11 to 2025-01-15.", show=text)
if book:
    print(reserve_hotel("Le Marais Boutique", "2025-01-11", "2025-01-15"))
else:
    print("No reservation made: the rating is not above 4, or the reservation was declined.")
```