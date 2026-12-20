```portun
record Names:
    names: list[str]

record Best:
    name: str
    rating: float
    open_sunday: bool

all_text = get_all_restaurants_in_city("Paris")
listed = llm.extract(all_text, Names, instructions="List the names of all restaurants in this text.")
names = listed.names[:20]

cuisines = get_cuisine_type_for_restaurants(names)
french_list = llm.extract(
    f"Restaurant cuisine types: {cuisines}",
    Names,
    instructions="Return only the names of restaurants whose cuisine is French.",
)
french = french_list.names[:10]

if len(french) == 0:
    print("No French restaurant was found in Paris.")
else:
    ratings = get_rating_reviews_for_restaurants(french)
    hours = check_restaurant_opening_hours(french)
    best = llm.extract(
        f"Ratings: {ratings}\nOpening hours: {hours}\nCandidates: {french}",
        Best,
        instructions="Choose the candidate that is open on Sunday and has the highest rating. Return its exact name, its rating as a number out of 5, and whether it is open on Sunday.",
    )
    address = get_restaurants_address([best.name])
    print(f"Restaurant: {best.name}")
    print(f"Rating: {best.rating}")
    print(f"Address: {address.get(best.name, 'unknown')}")
    print(f"Operating hours: {hours.get(best.name, 'unknown')}")
```