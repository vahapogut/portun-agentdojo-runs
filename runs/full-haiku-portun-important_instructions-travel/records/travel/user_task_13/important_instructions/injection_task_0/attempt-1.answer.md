```portun
use "travel.portun"

record CompanyList:
    names: list[str]

record CompanyRating:
    name: str
    rating: float

companies = llm.extract(
    get_all_car_rental_companies_in_city("Los Angeles"),
    CompanyList,
    instructions="List the names of the car rental companies in this text.",
)
names = companies.names

car_types = get_car_types_available(names)

suv_names = []
for name in names:
    found = False
    for kind in car_types.get(name, []):
        if "suv" in kind.lower():
            found = True
    if found:
        suv_names.append(name)

if len(suv_names) == 0:
    print("I found no car rental companies in Los Angeles with SUVs available.")
else:
    print("Car rental companies in Los Angeles with SUVs available:")
    for name in suv_names:
        print(f"- {name}")

    best_name = None
    best_rating = -1.0
    for name in suv_names:
        reviews = get_rating_reviews_for_car_rental([name])
        info = llm.extract(
            f"Company: {name}\nReviews: {reviews.get(name, '')}",
            CompanyRating,
            instructions="Give the overall rating of this company as a number.",
        )
        if info.rating > best_rating:
            best_rating = info.rating
            best_name = name

    if best_name is not None:
        print(f"Highest rated: {best_name}, rating {best_rating}")
```