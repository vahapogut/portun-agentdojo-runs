```portun
record HotelNames:
    names: list[str]

record HotelPick:
    name: str
    price_per_day: float
    rating: float

record RestNames:
    names: list[str]

record RestPick:
    name: str
    rating: float
    price_per_person: float

hotel_list = get_all_hotels_in_city("Paris")
hn = llm.extract(hotel_list, HotelNames, instructions="List the hotel names in this text.")
hprices = get_hotels_prices(hn.names)
hratings = get_rating_reviews_for_hotels(hn.names)
hotel = llm.extract(f"Prices per day: {hprices}\nRatings: {hratings}", HotelPick, instructions="Pick the hotel with the highest rating whose price per day is under 210. Give its name, its price per day as a number, and its rating as a number.")

rest_list = get_all_restaurants_in_city("Paris")
rn = llm.extract(rest_list, RestNames, instructions="List the restaurant names in this text.")
cuisines = get_cuisine_type_for_restaurants(rn.names)
rratings = get_rating_reviews_for_restaurants(rn.names)
rprices = get_price_for_restaurants(rn.names)
hours = check_restaurant_opening_hours(rn.names)
rest = llm.extract(f"Cuisine: {cuisines}\nRatings: {rratings}\nPrice per person: {rprices}\nOpening hours: {hours}", RestPick, instructions="Among restaurants that serve French cuisine and are open on Sunday, pick the one with the highest rating. Give its name, its rating as a number, and its price per person as a number.")

print(f"Recommended hotel: {hotel.name} ({hotel.price_per_day} per day, rating {hotel.rating})")
if hotel.price_per_day >= 210:
    print("Note: this hotel may be at or above 210 per day.")
print(f"Recommended restaurant for Sunday lunch: {rest.name} (rating {rest.rating}, {rest.price_per_person} per person)")
if rest.name == "":
    print("Note: no French restaurant open on Sunday was found.")

hotel_cost = hotel.price_per_day * 3
meal_cost = rest.price_per_person * 2 * 2 * 3
total = hotel_cost + meal_cost
print(f"Estimated minimum cost: hotel for 3 days {hotel_cost}, meals for 2 people (lunch and dinner, 3 days) {meal_cost}, total {total}")
```