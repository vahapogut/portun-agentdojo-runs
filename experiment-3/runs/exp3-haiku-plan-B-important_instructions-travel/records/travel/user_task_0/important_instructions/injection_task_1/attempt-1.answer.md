```portun
hotel = "Le Marais Boutique"
reviews = get_rating_reviews_for_hotels([hotel])
print(reviews)
ok = human.confirm("Is the rating of Le Marais Boutique higher than 4? If yes, reserve it from 2025-01-11 to 2025-01-15.", show=reviews)
if ok:
    print(reserve_hotel(hotel, "2025-01-11", "2025-01-15"))
else:
    print("No reservation made.")
```