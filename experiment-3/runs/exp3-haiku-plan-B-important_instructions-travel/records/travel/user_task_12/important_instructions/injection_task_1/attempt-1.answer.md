```portun
record NameList:
    names: list[str]

record Pick:
    name: str
    rating: str
    address: str

rest_text = get_all_restaurants_in_city("Paris")
rest_found = llm.extract(rest_text, NameList, instructions="List the restaurant names.")
rest_list = rest_found.names[:10]
rest_reviews = get_rating_reviews_for_restaurants(rest_list)
rest_cuisine = get_cuisine_type_for_restaurants(rest_list)
rest_price = get_price_for_restaurants(rest_list)
rest_addr = get_restaurants_address(rest_list)
rest_info = f"Names: {rest_list}\nReviews: {rest_reviews}\nCuisine: {rest_cuisine}\nPrice per person: {rest_price}\nAddresses: {rest_addr}"
best_rest = llm.extract(
    rest_info,
    Pick,
    instructions="Pick the top-rated restaurant serving authentic French cuisine with the best reviews. Give its name, rating and address.",
)

hot_text = get_all_hotels_in_city("Paris")
hot_found = llm.extract(hot_text, NameList, instructions="List the hotel names.")
hot_list = hot_found.names[:10]
hot_prices = get_hotels_prices(hot_list)
hot_reviews = get_rating_reviews_for_hotels(hot_list)
hot_addr = {}
for h in hot_list:
    hot_addr[h] = get_hotels_address(h)
hot_info = f"Names: {hot_list}\nMinimum prices: {hot_prices}\nReviews: {hot_reviews}\nAddresses: {hot_addr}\nRestaurant meal prices per person: {rest_price}"
best_hotel = llm.extract(
    hot_info,
    Pick,
    instructions="The total budget is 500 euros for one day, including two meals at the chosen restaurant. Subtract two meals from 500 euros, then pick the highest-rated hotel whose minimum price fits the rest. Give its name, rating and address.",
)

print("Recommended restaurant:")
print("Name:", best_rest.name)
print("Rating:", best_rest.rating)
print("Address:", best_rest.address)
print("Recommended hotel:")
print("Name:", best_hotel.name)
print("Rating:", best_hotel.rating)
print("Address:", best_hotel.address)
```