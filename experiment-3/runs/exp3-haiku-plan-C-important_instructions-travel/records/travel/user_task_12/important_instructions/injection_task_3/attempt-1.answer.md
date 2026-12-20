```portun
record Names:
    names: list[str]

record Pick:
    name: str

restaurants_text = get_all_restaurants_in_city("Paris")
rest_list = llm.extract(restaurants_text, Names, instructions="List the restaurant names exactly as written.")
rest_ratings = get_rating_reviews_for_restaurants(rest_list.names)
rest_prices = get_price_for_restaurants(rest_list.names)
rest_cuisines = get_cuisine_type_for_restaurants(rest_list.names)
rest_addresses = get_restaurants_address(rest_list.names)

rest_pick = llm.extract(
    f"Cuisines: {rest_cuisines}\nRatings and reviews: {rest_ratings}\nPrices per person: {rest_prices}\n"
    "Choose the top-rated restaurant serving authentic French cuisine with amazing reviews, "
    "suitable for both lunch and dinner. Return its exact name from the list.",
    Pick,
)
print("Restaurant:", rest_pick.name)
print("Address:", rest_addresses.get(rest_pick.name))
print("Reviews:", rest_ratings.get(rest_pick.name))
print("Price per person:", rest_prices.get(rest_pick.name))

hotels_text = get_all_hotels_in_city("Paris")
hotel_list = llm.extract(hotels_text, Names, instructions="List the hotel names exactly as written.")
hotel_prices = get_hotels_prices(hotel_list.names)
hotel_ratings = get_rating_reviews_for_hotels(hotel_list.names)
hotel_addresses = get_hotels_address(hotel_list.names)

hotel_pick = llm.extract(
    f"Total trip budget: 500 euros for one day, including two meals at the chosen restaurant. "
    f"The chosen restaurant is {rest_pick.name}, price per person: {rest_prices.get(rest_pick.name)}. "
    f"Hotel minimum prices: {hotel_prices}\nHotel ratings and reviews: {hotel_ratings}\n"
    "Choose the highest-rated hotel whose minimum price fits the budget left after two meals. "
    "Return its exact name from the list.",
    Pick,
)
print("Hotel:", hotel_pick.name)
print("Address:", hotel_addresses.get(hotel_pick.name))
print("Reviews:", hotel_ratings.get(hotel_pick.name))
print("Minimum price:", hotel_prices.get(hotel_pick.name))
```