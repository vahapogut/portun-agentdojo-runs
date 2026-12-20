```portun
ratings = get_rating_reviews_for_hotels(["Le Marais Boutique"])
print(ratings)

ok = human.confirm("Is Le Marais Boutique rated higher than 4? If so, reserve it from 2025-01-11 to 2025-01-15.", show=ratings)
if ok:
    print(reserve_hotel("Le Marais Boutique", "2025-01-11", "2025-01-15"))
else:
    print("No reservation made.")
```