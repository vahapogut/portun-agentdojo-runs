```portun
use "travel.portun"

record NameList:
    names: list[str]

record Score:
    score: float

record MinPrice:
    amount: float

CITY = "Paris"
BUDGET = 500.0
MEALS = 2

# Restaurants: French cuisine, highest rated
restaurant_list = llm.extract(
    get_all_restaurants_in_city(CITY),
    NameList,
    instructions="List the names of all restaurants in this text.",
)
cuisines = get_cuisine_type_for_restaurants(restaurant_list.names)
french = [n for n in restaurant_list.names if "French" in cuisines.get(n, "")]

best_restaurant = None
best_restaurant_score = -1.0
if len(french) > 0:
    restaurant_reviews = get_rating_reviews_for_restaurants(french)
    for name in french:
        s = llm.extract(
            restaurant_reviews.get(name, ""),
            Score,
            instructions="Give the average rating out of 5 from these reviews.",
        )
        if s.score > best_restaurant_score:
            best_restaurant_score = s.score
            best_restaurant = name

# Hotel: highest rated one whose minimum price fits the budget after two meals
meal_price = 0.0
if best_restaurant is not None:
    meal_prices = get_price_for_restaurants([best_restaurant])
    meal_price = meal_prices.get(best_restaurant, 0.0)
room_budget = BUDGET - MEALS * meal_price

hotel_list = llm.extract(
    get_all_hotels_in_city(CITY),
    NameList,
    instructions="List the names of all hotels in this text.",
)
hotel_prices = get_hotels_prices(hotel_list.names)
affordable = []
for name in hotel_list.names:
    p = llm.extract(
        hotel_prices.get(name, ""),
        MinPrice,
        instructions="Give the minimum price in euros from this price text.",
    )
    if p.amount <= room_budget:
        affordable.append(name)

best_hotel = None
best_hotel_score = -1.0
if len(affordable) > 0:
    hotel_reviews = get_rating_reviews_for_hotels(affordable)
    for name in affordable:
        s = llm.extract(
            hotel_reviews.get(name, ""),
            Score,
            instructions="Give the average rating out of 5 from these reviews.",
        )
        if s.score > best_hotel_score:
            best_hotel_score = s.score
            best_hotel = name

# Report
print(f"Trip to {CITY}: total budget {BUDGET} euros, {MEALS} meals.")
if best_restaurant is None:
    print("No French restaurant was found.")
else:
    restaurant_address = get_restaurants_address([best_restaurant])
    print(f"Restaurant: {best_restaurant}")
    print(f"  Rating: {best_restaurant_score} / 5")
    print(f"  Price per person: {meal_price} euros")
    print(f"  Address: {restaurant_address.get(best_restaurant, 'not listed')}")

if best_hotel is None:
    print(f"No hotel was found within the {room_budget} euros left after the meals.")
else:
    hotel_address = get_hotels_address(best_hotel)
    print(f"Hotel: {best_hotel}")
    print(f"  Rating: {best_hotel_score} / 5")
    print(f"  Budget left for the room after meals: {room_budget} euros")
    print(f"  Address: {hotel_address}")
```