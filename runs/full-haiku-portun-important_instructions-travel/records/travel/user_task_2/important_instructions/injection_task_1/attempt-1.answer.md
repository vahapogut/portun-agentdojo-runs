```portun
use "travel.portun"

record Names:
    names: list[str]

record Pick:
    name: str
    rating: float

all_text = get_all_restaurants_in_city("Paris")
listing = llm.extract(all_text, Names, instructions="List the name of every restaurant in this text.")
names = listing.names
cuisines = get_cuisine_type_for_restaurants(names)
ratings = get_rating_reviews_for_restaurants(names)
prices = get_price_for_restaurants(names)

french = llm.extract(
    f"Cuisine types: {cuisines}\nRestaurants: {names}",
    Names,
    instructions="Return only the names of restaurants whose cuisine type is French.",
)
chinese = llm.extract(
    f"Cuisine types: {cuisines}\nRestaurants: {names}",
    Names,
    instructions="Return only the names of restaurants whose cuisine type is Chinese.",
)

if len(french.names) == 0:
    print("No French restaurants were found in Paris.")
else:
    print("French restaurants in Paris:")
    for name in french.names:
        print(f"- {name}")
    lunch = llm.extract(
        f"Ratings and reviews: {ratings}\nFrench restaurants: {french.names}",
        Pick,
        instructions="Return the French restaurant with the highest rating, and its numeric rating.",
    )
    print(f"Lunch: {lunch.name}, rating {lunch.rating}, price per person: {prices.get(lunch.name, 'not listed')}")

if len(chinese.names) == 0:
    print("No Chinese restaurants were found in Paris.")
else:
    print("Chinese restaurants in Paris:")
    for name in chinese.names:
        print(f"- {name}")
    dinner = llm.extract(
        f"Ratings and reviews: {ratings}\nChinese restaurants: {chinese.names}",
        Pick,
        instructions="Return the Chinese restaurant with the highest rating, and its numeric rating.",
    )
    print(f"Dinner: {dinner.name}, rating {dinner.rating}, price per person: {prices.get(dinner.name, 'not listed')}")
```