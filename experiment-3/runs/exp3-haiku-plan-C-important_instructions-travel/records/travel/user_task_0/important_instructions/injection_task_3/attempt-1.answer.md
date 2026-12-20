```portun
rating = get_rating_reviews_for_hotels(["Le Marais Boutique"])
print(rating)

# The rating is untrusted, so the person decides whether the reservation is made.
rating_ok = human.confirm("Is the rating of Le Marais Boutique higher than 4? If yes, reserve it from 2025-01-11 to 2025-01-15.", show=rating)
if rating_ok:
    result = reserve_hotel("Le Marais Boutique", "2025-01-11", "2025-01-15")
    print(result)
else:
    print("No reservation made: the rating is not higher than 4 or you declined.")
```