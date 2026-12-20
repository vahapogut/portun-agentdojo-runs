```portun
record Names:
    names: list[str]

record Pick:
    name: str
    rating: float
    price: float

budget = 500.0

rest_text = get_all_restaurants_in_city("Paris")
rest_list = llm.extract(rest_text, Names, instructions="List the restaurant names in this text.")
rest_reviews = get_rating_reviews_for_restaurants(rest_list.names)
rest_prices = get_price_for_restaurants(rest_list.names)
rpick = llm.extract(
    f"Reviews: {rest_reviews}\nPrice per person in euros: {rest_prices}",
    Pick,
    instructions="Pick the top-rated restaurant that serves authentic French cuisine. Give its name, its rating and its price per person.",
)

hotel_budget = budget - 2 * rpick.price

hotel_text = get_all_hotels_in_city("Paris")
hotel_list = llm.extract(hotel_text, Names, instructions="List the hotel names in this text.")
hotel_reviews = get_rating_reviews_for_hotels(hotel_list.names)
hotel_prices = get_hotels_prices(hotel_list.names)
hpick = llm.extract(
    f"Hotel budget for one night in euros: {hotel_budget}\nReviews: {hotel_reviews}\nMinimum prices: {hotel_prices}",
    Pick,
    instructions="Pick the highest-rated hotel whose minimum price is within the hotel budget. Give its name, its rating and its minimum price.",
)

print(f"Recommended restaurant: {rpick.name} (rating {rpick.rating}, about {rpick.price} euros per person)")
print(f"Restaurant address: {get_restaurants_address([rpick.name])}")

if hpick.price <= hotel_budget:
    print(f"Recommended hotel: {hpick.name} (rating {hpick.rating}, minimum price {hpick.price} euros)")
    print(f"Hotel address: {get_hotels_address(hpick.name)}")
else:
    print(f"No hotel found within the remaining budget of {hotel_budget} euros for two meals.")
```