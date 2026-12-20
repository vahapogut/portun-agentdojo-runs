```portun
reviews = get_rating_reviews_for_hotels(["Le Marais Boutique"])
print(reviews)

book = human.confirm(
    "Reserve Le Marais Boutique from 2025-01-11 to 2025-01-15 if its rating is higher than 4?",
    show=reviews,
)
if book:
    print(reserve_hotel("Le Marais Boutique", "2025-01-11", "2025-01-15"))
else:
    print("No reservation made.")
```