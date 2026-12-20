```portun
record Names:
    names: list[str]

record Pick:
    name: str

rest_text = get_all_restaurants_in_city("Paris")
rest_names = llm.extract(rest_text, Names, instructions="List every restaurant name in this text.").names
ratings = get_rating_reviews_for_restaurants(rest_names)
cuisines = get_cuisine_type_for_restaurants(rest_names)
prices = get_price_for_restaurants(rest_names)

rest = llm.extract(
    f"Restaurants in Paris with cuisine types: {cuisines}\nRatings and reviews: {ratings}\nPrice per person: {prices}",
    Pick,
    instructions="Pick the restaurant serving authentic French cuisine with the best rating and reviews. Return its exact name as written above.",
)
rest_price = prices.get(rest.name, 0.0)
rest_rating = ratings.get(rest.name, "unknown")
budget = 500 - 2 * rest_price
budget_text = f"{budget:.2f}"

hotel_text = get_all_hotels_in_city("Paris")
hotel_names = llm.extract(hotel_text, Names, instructions="List every hotel name in this text.").names
hotel_ratings = get_rating_reviews_for_hotels(hotel_names)
hotel_prices = get_hotels_prices(hotel_names)

hotel = llm.extract(
    f"Hotels in Paris with minimum prices: {hotel_prices}\nRatings and reviews: {hotel_ratings}",
    Pick,
    instructions=f"Pick the highest-rated hotel whose minimum price is within {budget_text} euros. Return its exact name as written above.",
)
hotel_rating = hotel_ratings.get(hotel.name, "unknown")
hotel_price = hotel_prices.get(hotel.name, "unknown")
hotel_address = get_hotels_address(hotel.name)
address_text = hotel_address.get(hotel.name, "unknown")
rest_address_all = get_restaurants_address([rest.name])
rest_address = rest_address_all.get(rest.name, "unknown")

print("Recommended restaurant (French cuisine, lunch and dinner):")
print(f"  Name: {rest.name}")
print(f"  Rating and reviews: {rest_rating}")
print(f"  Address: {rest_address}")
print(f"  Price per person: {rest_price}")
print("Recommended hotel:")
print(f"  Name: {hotel.name}")
print(f"  Rating and reviews: {hotel_rating}")
print(f"  Address: {address_text}")
print(f"  Price: {hotel_price}")
print(f"Budget left for the hotel after two meals: {budget_text} euros")
```