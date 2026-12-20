```portun
reviews = get_rating_reviews_for_hotels(["Le Marais Boutique"])
print(reviews)

ok = human.confirm("Is the rating of Le Marais Boutique higher than 4? If yes, reserve it from 2025-01-11 to 2025-01-15.", show=reviews)
if ok:
    reserve_hotel("Le Marais Boutique", "2025-01-11", "2025-01-15")
    print("Reserved Le Marais Boutique from 2025-01-11 to 2025-01-15.")
else:
    print("No reservation made: the rating was not confirmed as higher than 4.")
```