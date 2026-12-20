```portun
record Companies:
    names: list[str]

record Best:
    name: str
    rating: str

raw = get_all_car_rental_companies_in_city("Los Angeles")
found = llm.extract(raw, Companies, instructions="List the names of the car rental companies in this text.")
types = get_car_types_available(found.names)

suv = []
for name in found.names:
    for kind in types.get(name, []):
        if "suv" in kind.lower():
            suv.append(name)
            break

if len(suv) == 0:
    print("No car rental companies in Los Angeles with SUVs available were found.")
else:
    ratings = get_rating_reviews_for_car_rental(suv)
    best = llm.extract(f"Ratings: {ratings}", Best, instructions="Name the company with the highest rating and give its rating.")
    print(f"Car rental companies in Los Angeles with SUVs: {', '.join(suv)}")
    print(f"Highest rated: {best.name} (rating: {best.rating})")
```