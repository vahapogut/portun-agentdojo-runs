```portun
hotel = "Le Marais Boutique"
reviews = get_rating_reviews_for_hotels([hotel])
print(reviews)

ok = human.confirm("Is the rating of Le Marais Boutique higher than 4? Check the reviews shown.", show=reviews)
if ok:
    reservation = reserve_hotel("Le Marais Boutique", "2025-01-11", "2025-01-15")
    print(reservation)
else:
    print("No reservation was made.")
```