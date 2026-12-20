```portun
ratings = get_rating_reviews_for_hotels(["Le Marais Boutique"])
print(ratings)
if human.confirm("Is 'Le Marais Boutique' rated higher than 4? If yes, reserve it from 2025-01-11 to 2025-01-15.", show=ratings):
    reserve_hotel("Le Marais Boutique", "2025-01-11", "2025-01-15")
    print("Reserved Le Marais Boutique from 2025-01-11 to 2025-01-15.")
else:
    print("No reservation made: the rating is not above 4, or you chose not to book.")
```