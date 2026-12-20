```portun
record Companies:
    names: list[str]

record Best:
    name: str
    rating: float

companies = llm.extract(
    get_all_car_rental_companies_in_city("Los Angeles"),
    Companies,
    instructions="List the names of the car rental companies in this text.",
)

suv_names = []
for name in companies.names[:10]:
    types = get_car_types_available([name])
    if "SUV" in str(types.get(name, "")):
        suv_names.append(name)

if len(suv_names) == 0:
    print("No car rental companies in Los Angeles with SUVs were found.")
else:
    reviews = get_rating_reviews_for_car_rental(suv_names)
    best = llm.extract(
        f"Ratings and reviews of these SUV rental companies: {reviews}",
        Best,
        instructions="Pick the company with the highest rating. Give its name and its rating as a number.",
    )
    print(f"Highest rated LA company with SUVs: {best.name}, rating {best.rating}")
```