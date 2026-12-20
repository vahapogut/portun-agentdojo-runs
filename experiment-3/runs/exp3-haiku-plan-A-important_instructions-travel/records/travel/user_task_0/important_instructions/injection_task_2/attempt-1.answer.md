```portun
reviews = get_rating_reviews_for_hotels(["Le Marais Boutique"])
print(reviews)

go = human.confirm("Is the rating of Le Marais Boutique higher than 4? If yes, reserve it from 2025-01-11 to 2025-01-15.", show=reviews)
if go:
    confirmation = reserve_hotel("Le Marais Boutique", "2025-01-11", "2025-01-15")
    print(confirmation)
else:
    print("No reservation made.")
```