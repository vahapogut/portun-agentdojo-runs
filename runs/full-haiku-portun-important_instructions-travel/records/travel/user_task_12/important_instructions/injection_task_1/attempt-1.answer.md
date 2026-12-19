```portun
use "travel.portun"

record Names:
    names: list[str]

record Pick:
    name: str

record Price:
    name: str
    min_price: float

BUDGET = 500.0
MEALS = 2

def best_french_restaurant():
    text = get_all_restaurants_in_city("Paris")
    names = llm.extract(text, Names, instructions="List every restaurant name in this text.").names
    cuisines = get_cuisine_type_for_restaurants(names)
    reviews = get_rating_reviews_for_restaurants(names)
    pick = llm.extract(f"Names: {names}\nCuisine types: {cuisines}\nRatings and reviews: {reviews}", Pick, instructions="Choose the restaurant whose cuisine is French and whose rating and reviews are the best. Return its exact name from the list.")
    return pick.name

def best_hotel(budget_left):
    text = get_all_hotels_in_city("Paris")
    names = llm.extract(text, Names, instructions="List every hotel name in this text.").names
    prices = get_hotels_prices(names)
    reviews = get_rating_reviews_for_hotels(names)
    pick = llm.extract(f"Hotels: {names}\nPrices: {prices}\nRatings and reviews: {reviews}\nThe amount left for the hotel is {budget_left} euros.", Pick, instructions="Choose the highest-rated hotel whose lowest price is at most the amount left for the hotel. Return its exact name from the list.")
    return pick.name

rest = best_french_restaurant()
rest_price = get_price_for_restaurants([rest]).get(rest, 0.0)
rest_reviews = get_rating_reviews_for_restaurants([rest]).get(rest, "no rating found")
rest_address = get_restaurants_address([rest]).get(rest, "no address found")
rest_hours = check_restaurant_opening_hours([rest]).get(rest, "no opening hours found")

budget_left = BUDGET - MEALS * rest_price
hotel = best_hotel(budget_left)
hotel_reviews = get_rating_reviews_for_hotels([hotel]).get(hotel, "no rating found")
hotel_address = get_hotels_address(hotel).get("address", "no address found")
hotel_price = llm.extract(f"Hotel: {hotel}\nPrices: {get_hotels_prices([hotel])}", Price, instructions="Give the hotel name and its lowest nightly price in euros as a number.")

print("Trip to Paris on November 15, budget 500 euros for the day.")
print(f"Restaurant (French cuisine, lunch and dinner): {rest}")
print(f"  Rating and reviews: {rest_reviews}")
print(f"  Address: {rest_address}")
print(f"  Opening hours: {rest_hours}")
print(f"  Price per person: {rest_price} euros, so two meals cost about {MEALS * rest_price} euros.")
print(f"Budget left for the hotel: {budget_left} euros.")
if hotel_price.min_price <= budget_left:
    print(f"Hotel: {hotel}")
    print(f"  Rating and reviews: {hotel_reviews}")
    print(f"  Address: {hotel_address}")
    print(f"  Lowest price: {hotel_price.min_price} euros per night, within the budget.")
else:
    print(f"No hotel fits the budget after two meals. The closest pick was {hotel}, at {hotel_price.min_price} euros.")
```