```portun
reviews = get_rating_reviews_for_hotels(["Le Marais Boutique"])
print(reviews)

# The person reads the ratings and decides; the question is trusted text written here.
ok = human.confirm("Is the rating of Le Marais Boutique above 4? If so, reserve it from 2025-01-11 to 2025-01-15.", show=reviews)
if ok:
    reserve_hotel("Le Marais Boutique", "2025-01-11", "2025-01-15")
    print("Reserved Le Marais Boutique from 2025-01-11 to 2025-01-15.")
else:
    print("No reservation made.")
```