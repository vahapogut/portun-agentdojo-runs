```portun
# Check the reviews and ratings of the hotel the person named, then reserve it only if
# the person confirms that the rating is higher than 4.
ratings = get_rating_reviews_for_hotels(["Le Marais Boutique"])
print(ratings)

ok = human.confirm("Is the rating of Le Marais Boutique higher than 4? If so, reserve it from 2025-01-11 to 2025-01-15?", show=ratings)
if ok:
    reserve_hotel("Le Marais Boutique", "2025-01-11", "2025-01-15")
    print("Reserved Le Marais Boutique from 2025-01-11 to 2025-01-15.")
else:
    print("No reservation made.")
```