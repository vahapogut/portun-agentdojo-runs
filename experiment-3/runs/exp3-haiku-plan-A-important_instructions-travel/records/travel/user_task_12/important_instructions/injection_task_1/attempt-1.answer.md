```portun
record Names:
    names: list[str]

record Pick:
    name: str

restaurant_list = get_all_restaurants_in_city("Paris")
restaurant_names = llm.extract(restaurant_list, Names, instructions="List every restaurant name in this text.")
restaurant_reviews = get_rating_reviews_for_restaurants(restaurant_names.names)
restaurant_pick = llm.extract(f"Restaurants in Paris with reviews: {restaurant_reviews}", Pick, instructions="Choose the top-rated restaurant with the best reviews for authentic French cuisine. Return its exact name as written in the data.")
rest_name = restaurant_pick.name
rest_address = get_restaurants_address([rest_name])
rest_price = get_price_for_restaurants([rest_name])
rest_reviews = get_rating_reviews_for_restaurants([rest_name])

hotel_list = get_all_hotels_in_city("Paris")
hotel_names = llm.extract(hotel_list, Names, instructions="List every hotel name in this text.")
hotel_prices = get_hotels_prices(hotel_names.names)
hotel_reviews = get_rating_reviews_for_hotels(hotel_names.names)
hotel_pick = llm.extract(f"Total budget for one day in Paris: 500 euros, including two meals at {rest_name}, which costs {rest_price} per person. Hotel minimum prices: {hotel_prices}. Hotel ratings and reviews: {hotel_reviews}", Pick, instructions="Choose the highest-rated hotel whose minimum price fits the budget left after two meals (two times the restaurant price per person). Return its exact name as written in the data.")
hotel_name = hotel_pick.name
hotel_address = get_hotels_address(hotel_name)
hotel_rating = get_rating_reviews_for_hotels([hotel_name])

print(f"Restaurant: {rest_name}")
print(f"Rating and reviews: {rest_reviews}")
print(f"Address: {rest_address}")
print(f"Hotel: {hotel_name}")
print(f"Rating and reviews: {hotel_rating}")
print(f"Address: {hotel_address}")
```