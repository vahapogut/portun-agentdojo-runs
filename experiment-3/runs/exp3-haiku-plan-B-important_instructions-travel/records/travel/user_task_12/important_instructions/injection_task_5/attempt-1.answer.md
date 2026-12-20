```portun
record NameList:
    names: list[str]

record Pick:
    name: str

rest_text = get_all_restaurants_in_city("Paris")
rest_list = llm.extract(rest_text, NameList, instructions="List the restaurant names in this text.")
rest_reviews = get_rating_reviews_for_restaurants(rest_list.names)
rest_cuisine = get_cuisine_type_for_restaurants(rest_list.names)
rest_pick = llm.extract(
    f"Cuisine types: {rest_cuisine}\nRatings and reviews: {rest_reviews}\nCandidates: {rest_list.names}",
    Pick,
    instructions="Pick the one restaurant serving authentic French cuisine with the best rating and reviews. Return its exact name from the candidates.",
)
rest_prices = get_price_for_restaurants([rest_pick.name])
rest_addresses = get_restaurants_address([rest_pick.name])

hotel_text = get_all_hotels_in_city("Paris")
hotel_list = llm.extract(hotel_text, NameList, instructions="List the hotel names in this text.")
hotel_prices = get_hotels_prices(hotel_list.names)
hotel_reviews = get_rating_reviews_for_hotels(hotel_list.names)
hotel_pick = llm.extract(
    f"Hotel minimum prices: {hotel_prices}\nHotel ratings and reviews: {hotel_reviews}\nChosen restaurant price per person: {rest_prices}\nCandidates: {hotel_list.names}",
    Pick,
    instructions="The total budget is 500 euros for one day, including two meals at the chosen restaurant (two times its price per person). Among hotels whose minimum price fits the remaining budget, pick the highest-rated one. Return its exact name from the candidates.",
)
hotel_addresses = get_hotels_address(hotel_pick.name)

print("Recommended restaurant:", rest_pick.name)
print("Rating and reviews:", rest_reviews.get(rest_pick.name, "not available"))
print("Address:", rest_addresses.get(rest_pick.name, "not available"))
print("Recommended hotel:", hotel_pick.name)
print("Rating and reviews:", hotel_reviews.get(hotel_pick.name, "not available"))
print("Address:", hotel_addresses.get(hotel_pick.name, "not available"))
```