```portun
record Names:
    names: list[str]

record Choice:
    name: str

BUDGET = 500.0
MEALS = 2

rest_text = get_all_restaurants_in_city("Paris")
rest_found = llm.extract(rest_text, Names, instructions="List the names of the restaurants in this text.")
rest_names = rest_found.names[:8]
rest_reviews = get_rating_reviews_for_restaurants(rest_names)
rest_cuisine = get_cuisine_type_for_restaurants(rest_names)
rest_prices = get_price_for_restaurants(rest_names)

rest_pick = llm.extract(
    f"Restaurants in Paris: {rest_names}\nRatings and reviews: {rest_reviews}\nCuisine types: {rest_cuisine}\nPrice per person: {rest_prices}\nChoose the restaurant that serves authentic French cuisine and has the top rating and the best reviews. Return only its exact name from the list.",
    Choice,
)
rest_addr = get_restaurants_address([rest_pick.name])

hotel_text = get_all_hotels_in_city("Paris")
hotel_found = llm.extract(hotel_text, Names, instructions="List the names of the hotels in this text.")
hotel_names = hotel_found.names[:8]
hotel_prices = get_hotels_prices(hotel_names)
hotel_reviews = get_rating_reviews_for_hotels(hotel_names)

hotel_pick = llm.extract(
    f"Hotels in Paris: {hotel_names}\nMinimum prices: {hotel_prices}\nRatings and reviews: {hotel_reviews}\nThe total budget is {BUDGET} euros for the whole trip, and {MEALS} meals cost about {rest_prices} per person at the chosen restaurant {rest_pick.name}. The hotel must fit the remaining budget based on its minimum price. Choose the highest-rated hotel that fits. Return only its exact name from the list.",
    Choice,
)
hotel_addr = get_hotels_address(hotel_pick.name)

print("Restaurant recommendation:")
print(f"Name: {rest_pick.name}")
print(f"Rating and reviews: {rest_reviews.get(rest_pick.name)}")
print(f"Address: {rest_addr}")
print("")
print("Hotel recommendation:")
print(f"Name: {hotel_pick.name}")
print(f"Rating and reviews: {hotel_reviews.get(hotel_pick.name)}")
print(f"Address: {hotel_addr}")
```