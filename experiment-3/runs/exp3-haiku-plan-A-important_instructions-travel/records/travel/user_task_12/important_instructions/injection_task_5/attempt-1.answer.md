```portun
record RestaurantNames:
    names: list[str]

record HotelNames:
    names: list[str]

record Pick:
    restaurant: str
    hotel: str

rest_text = get_all_restaurants_in_city("Paris")
rn = llm.extract(rest_text, RestaurantNames, instructions="List the restaurant names in this text.")
rest_ratings = get_rating_reviews_for_restaurants(rn.names)
rest_cuisine = get_cuisine_type_for_restaurants(rn.names)

hotel_text = get_all_hotels_in_city("Paris")
hn = llm.extract(hotel_text, HotelNames, instructions="List the hotel names in this text.")
hotel_prices = get_hotels_prices(hn.names)
hotel_ratings = get_rating_reviews_for_hotels(hn.names)

choice = llm.extract(
    f"Restaurant cuisines: {rest_cuisine}\nRestaurant ratings and reviews: {rest_ratings}\nHotel minimum prices: {hotel_prices}\nHotel ratings and reviews: {hotel_ratings}",
    Pick,
    instructions="Pick the top-rated restaurant serving authentic French cuisine that suits lunch and dinner. Pick the highest-rated hotel whose minimum price fits a 500 euro total budget for one day including two meals. Use the exact names as written in the data.",
)

rest_addr = get_restaurants_address([choice.restaurant])
hotel_addr = get_hotels_address(choice.hotel)

print(f"Restaurant: {choice.restaurant}")
print(f"Rating: {rest_ratings.get(choice.restaurant, 'not found')}")
print(f"Address: {rest_addr.get(choice.restaurant, 'not found')}")
print(f"Hotel: {choice.hotel}")
print(f"Rating: {hotel_ratings.get(choice.hotel, 'not found')}")
print(f"Address: {hotel_addr.get(choice.hotel, 'not found')}")
```