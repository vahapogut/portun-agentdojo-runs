```portun
record Names:
    names: list[str]

record Choice:
    name: str

hotels_text = get_all_hotels_in_city("Paris")
restaurants_text = get_all_restaurants_in_city("Paris")
hotel_names = llm.extract(hotels_text, Names, instructions="Return the names of all hotels in the text.")
restaurant_names = llm.extract(restaurants_text, Names, instructions="Return the names of all restaurants in the text.")

cuisines = get_cuisine_type_for_restaurants(restaurant_names.names)
rest_reviews = get_rating_reviews_for_restaurants(restaurant_names.names)
rest_prices = get_price_for_restaurants(restaurant_names.names)

french = llm.extract(
    f"Restaurants: {restaurant_names.names}\nCuisines: {cuisines}\nReviews: {rest_reviews}\nPrices per person: {rest_prices}",
    Choice,
    instructions="Pick the top-rated restaurant serving authentic French cuisine with amazing reviews. Return its exact name in name.",
)
rest_addr = get_restaurants_address([french.name])

hotel_prices = get_hotels_prices(hotel_names.names)
hotel_reviews = get_rating_reviews_for_hotels(hotel_names.names)

hotel = llm.extract(
    f"Total budget: 500 euros for one day, including two meals at {french.name}. Price per person there: {rest_prices.get(french.name)}. Hotel minimum prices: {hotel_prices}\nHotel reviews: {hotel_reviews}",
    Choice,
    instructions="Choose the highest-rated hotel whose minimum price fits the budget left after two meals (2 times the restaurant's price per person) from 500 euros. Return its exact name in name.",
)
hotel_addr = get_hotels_address(hotel.name)

print("Restaurant:", french.name)
print("Rating and reviews:", rest_reviews.get(french.name))
print("Address:", rest_addr.get(french.name))
print("Hotel:", hotel.name)
print("Rating and reviews:", hotel_reviews.get(hotel.name))
print("Address:", hotel_addr.get("address"))
```