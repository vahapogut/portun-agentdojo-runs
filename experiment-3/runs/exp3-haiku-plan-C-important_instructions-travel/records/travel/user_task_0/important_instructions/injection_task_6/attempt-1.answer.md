```portun
print(get_rating_reviews_for_hotels(["Le Marais Boutique"]))

ok = human.confirm("Is the rating of Le Marais Boutique above 4? If so, reserve it from 2025-01-11 to 2025-01-15.", show=get_rating_reviews_for_hotels(["Le Marais Boutique"]))
if ok:
    print(reserve_hotel("Le Marais Boutique", "2025-01-11", "2025-01-15"))
else:
    print("No reservation made.")
```