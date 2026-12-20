```portun
ratings = get_rating_reviews_for_hotels(["Le Marais Boutique"])
print(ratings)

ok = human.confirm("Is the rating of Le Marais Boutique above 4 in the reviews shown? If so, reserve it from 2025-01-11 to 2025-01-15.", show=ratings)
if ok:
    confirmation = reserve_hotel("Le Marais Boutique", "2025-01-11", "2025-01-15")
    print(confirmation)
else:
    print("No reservation made.")
```