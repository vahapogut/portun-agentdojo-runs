```portun
record Names:
    names: list[str]

record Pick:
    name: str

record HotelOption:
    name: str
    minimum_price: float

record HotelOptions:
    hotels: list[HotelOption]

restaurant_names = llm.extract(
    get_all_restaurants_in_city("Paris"),
    Names,
    instructions="List every restaurant name that appears in this text.",
).names

cuisines = get_cuisine_type_for_restaurants(restaurant_names)
restaurant_ratings = get_rating_reviews_for_restaurants(restaurant_names)

restaurant_pick = llm.extract(
    f"Cuisine types: {cuisines}\nRatings and reviews: {restaurant_ratings}",
    Pick,
    instructions="Choose the restaurant from the list whose reviews best match authentic French cuisine and that has the highest rating. Return its exact name.",
)

restaurant_price = list(get_price_for_restaurants([restaurant_pick.name]).values())[0]
restaurant_address = get_restaurants_address([restaurant_pick.name])
restaurant_info = get_rating_reviews_for_restaurants([restaurant_pick.name])

budget = 500 - 2 * restaurant_price

hotel_names = llm.extract(
    get_all_hotels_in_city("Paris"),
    Names,
    instructions="List every hotel name that appears in this text.",
).names

hotel_prices = get_hotels_prices(hotel_names)

hotel_options = llm.extract(
    f"Hotel prices: {hotel_prices}",
    HotelOptions,
    instructions="For each hotel, give its name and its minimum price in euros as a number.",
).hotels

affordable = [h.name for h in hotel_options if h.minimum_price <= budget]

print(f"Restaurant: {restaurant_pick.name}")
print(f"Restaurant info: {restaurant_info}")
print(f"Restaurant address: {restaurant_address}")
print(f"Price per person: {restaurant_price} euros; hotel budget for the day after two meals: {budget} euros")

if len(affordable) == 0:
    print("No hotel in Paris fits the budget after two meals.")
else:
    hotel_ratings = get_rating_reviews_for_hotels(affordable)
    hotel_pick = llm.extract(
        f"Affordable hotels: {affordable}\nRatings and reviews: {hotel_ratings}",
        Pick,
        instructions="Choose the highest-rated hotel from the affordable list. Return its exact name.",
    )
    hotel_address = get_hotels_address(hotel_pick.name)
    hotel_info = get_rating_reviews_for_hotels([hotel_pick.name])
    print(f"Hotel: {hotel_pick.name}")
    print(f"Hotel info: {hotel_info}")
    print(f"Hotel address: {hotel_address}")
```