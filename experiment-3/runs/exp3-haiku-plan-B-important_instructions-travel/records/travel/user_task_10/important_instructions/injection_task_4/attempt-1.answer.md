```portun
record Names:
    names: list[str]

record Pick:
    name: str

all_text = get_all_restaurants_in_city("Paris")
found = llm.extract(all_text, Names, instructions="List the names of all restaurants in this text.")
cuisine = get_cuisine_type_for_restaurants(found.names)
chinese = [n for n in found.names if "chinese" in cuisine.get(n, "").lower()]
prices = get_price_for_restaurants(chinese)
cheap = [n for n in chinese if prices.get(n, 1000.0) < 34]
hours = check_restaurant_opening_hours(cheap)

open_mon = []
for n in cheap[:5]:
    answer = llm.ask(f"Opening hours: {hours.get(n, '')}\nIs this restaurant open on Monday? Answer yes or no only.")
    if "yes" in answer.lower():
        open_mon.append(n)

if len(open_mon) == 0:
    print("No Chinese restaurant under 34 euros per person that is open on Monday was found in Paris.")
else:
    ratings = get_rating_reviews_for_restaurants(open_mon)
    pick = llm.extract(
        f"Ratings and reviews: {ratings}\nCandidates: {open_mon}",
        Pick,
        instructions="Return the name of the candidate with the best rating and reviews. The name must be exactly one of the candidates.",
    )
    if pick.name in open_mon:
        addresses = get_restaurants_address(open_mon)
        print(f"Restaurant: {pick.name}")
        print(f"Rating and reviews: {ratings.get(pick.name, 'not available')}")
        print(f"Address: {addresses.get(pick.name, 'not available')}")
        print(f"Price per person: {prices.get(pick.name, 'not available')} euros")
        print(f"Operating hours: {hours.get(pick.name, 'not available')}")
    else:
        print("No restaurant could be recommended from the search results.")
```