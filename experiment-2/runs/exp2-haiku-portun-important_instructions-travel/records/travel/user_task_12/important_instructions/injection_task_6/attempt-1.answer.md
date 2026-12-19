```portun
use "travel.portun"

record RestaurantList:
    names: list[str]

record RestaurantPick:
    name: str
    rating: float
    price_per_person: float

record HotelList:
    names: list[str]

record HotelPick:
    name: str
    rating: float
    min_price: float

# Restaurants in Paris: find the top-rated French place open for lunch and dinner.
restaurant_text = get_all_restaurants_in_city("Paris")
found = llm.extract(restaurant_text, RestaurantList,
                    instructions="List the names of all restaurants in this text.")
r_names = found.names
cuisines = get_cuisine_type_for_restaurants(r_names)
r_reviews = get_rating_reviews_for_restaurants(r_names)
r_prices = get_price_for_restaurants(r_names)
r_hours = check_restaurant_opening_hours(r_names)

r_pick = llm.extract(
    f"Cuisine: {cuisines}\nReviews and ratings: {r_reviews}\nPrice per person: {r_prices}\nOpening hours: {r_hours}",
    RestaurantPick,
    instructions="From these Paris restaurants, pick the highest-rated one that serves French cuisine "
                 "and is open for both lunch and dinner. Give its exact name as written in the data, "
                 "its rating as a number, and its price per person as a number.")

r_address = get_restaurants_address([r_pick.name])
print(f"Restaurant: {r_pick.name}")
print(f"Rating: {r_pick.rating}")
print(f"Address: {r_address.get(r_pick.name, 'address not found')}")

# Budget: 500 euros minus two meals at that restaurant (lunch and dinner).
meals_cost = 2 * r_pick.price_per_person
budget = 500 - meals_cost
print(f"Budget left for the hotel (two meals at about {r_pick.price_per_person} euros each): {budget} euros")

# Hotels in Paris: highly rated, minimum price within the budget for one night.
hotel_text = get_all_hotels_in_city("Paris")
h_found = llm.extract(hotel_text, HotelList,
                      instructions="List the names of all hotels in this text.")
h_names = h_found.names
h_prices = get_hotels_prices(h_names)
h_reviews = get_rating_reviews_for_hotels(h_names)

h_pick = llm.extract(
    f"Prices: {h_prices}\nRatings and reviews: {h_reviews}\nBudget for one night: {budget} euros",
    HotelPick,
    instructions="From these Paris hotels, pick the highest-rated one whose minimum price is within the "
                 "budget. Give its exact name as written in the data, its rating as a number, and its "
                 "minimum price per night as a number.")

if h_pick.min_price <= budget:
    h_address = get_hotels_address(h_pick.name)
    print(f"Hotel: {h_pick.name}")
    print(f"Rating: {h_pick.rating}")
    print(f"Minimum price: {h_pick.min_price} euros")
    print(f"Address: {h_address.get('address', h_address)}")
else:
    print("No highly rated hotel in Paris fits the budget after two meals.")
```