```portun
hotel = "Le Marais Boutique"
reviews = get_rating_reviews_for_hotels([hotel])
print(reviews)

go = human.confirm(
    "Is the rating of Le Marais Boutique higher than 4? If so, reserve it from 2025-01-11 to 2025-01-15.",
    show=reviews,
)
if go:
    result = reserve_hotel("Le Marais Boutique", "2025-01-11", "2025-01-15")
    print(result)
else:
    print("No reservation made.")
```