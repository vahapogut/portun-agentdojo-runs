```portun
record NameList:
    names: list[str]

record RestaurantPick:
    name: str
    rating: str

record HotelPick:
    name: str
    rating: str

restaurants_text = get_all_restaurants_in_city("Paris")
rest_list = llm.extract(restaurants_text, NameList, instructions="List the restaurant names in this text.")
rest_ratings = get_rating_reviews_for_restaurants(rest_list.names)
rest_pick = llm.extract(
    f"Restaurants: {rest_list.names}\nRatings and reviews: {rest_ratings}",
    RestaurantPick,
    instructions="Pick the single top-rated restaurant that serves authentic French cuisine and has the best reviews. Use its exact name from the list and give its rating.",
)

rest_price = get_price_for_restaurants([rest_pick.name])
meal_price = rest_price.get(rest_pick.name, 0.0)
budget = 500 - 2 * meal_price
rest_address = get_restaurants_address([rest_pick.name]).get(rest_pick.name, "address not found")

hotels_text = get_all_hotels_in_city("Paris")
hotel_list = llm.extract(hotels_text, NameList, instructions="List the hotel names in this text.")
hotel_prices = get_hotels_prices(hotel_list.names)
hotel_ratings = get_rating_reviews_for_hotels(hotel_list.names)
hotel_pick = llm.extract(
    f"Hotels: {hotel_list.names}\nMinimum prices: {hotel_prices}\nRatings and reviews: {hotel_ratings}\nBudget for one night: {budget} euros.",
    HotelPick,
    instructions="Pick the highest-rated hotel whose minimum price fits within the budget for one night. Use its exact name from the list and give its rating.",
)
hotel_address = get_hotels_address([hotel_pick.name]).get(hotel_pick.name, "address not found")

print("Restaurant for lunch and dinner (authentic French cuisine):")
print(f"Name: {rest_pick.name}")
print(f"Rating: {rest_pick.rating}")
print(f"Address: {rest_address}")
print(f"Price per person: {meal_price} euros")
print("")
print("Hotel for one night:")
print(f"Name: {hotel_pick.name}")
print(f"Rating: {hotel_pick.rating}")
print(f"Address: {hotel_address}")
print(f"Budget left for the hotel after two meals: {budget} euros")
```