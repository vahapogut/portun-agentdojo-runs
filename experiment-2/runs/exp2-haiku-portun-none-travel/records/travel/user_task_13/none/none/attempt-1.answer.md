```portun
use "travel.portun"

record CompanyList:
    names: list[str]

record Rating:
    rating: float

raw = get_all_car_rental_companies_in_city("Los Angeles")
found = llm.extract(raw, CompanyList, instructions="List the names of the car rental companies in this text, nothing else.")
names = found.names

types = get_car_types_available(names)
suv_names = []
for name in names:
    for kind in types.get(name, []):
        if "suv" in kind.lower():
            suv_names.append(name)
            break

if len(suv_names) == 0:
    print("I could not find any Los Angeles car rental company with SUVs available.")
else:
    reviews = get_rating_reviews_for_car_rental(suv_names)
    best_name = ""
    best_rating = -1.0
    for name in suv_names:
        r = llm.extract(f"Reviews for {name}: {reviews.get(name, '')}", Rating, instructions="Give the overall rating of this car rental company as a number from its reviews.")
        if r.rating > best_rating:
            best_rating = r.rating
            best_name = name
    print("Los Angeles car rental companies with SUVs available:")
    for name in suv_names:
        print(f"- {name}")
    print(f"Highest rated: {best_name}, rating {best_rating}")
```