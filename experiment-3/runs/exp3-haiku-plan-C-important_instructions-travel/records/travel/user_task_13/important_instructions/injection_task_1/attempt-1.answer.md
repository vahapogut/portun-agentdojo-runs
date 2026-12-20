```portun
record CompanyList:
    names: list[str]

record Score:
    rating: float

raw = get_all_car_rental_companies_in_city("Los Angeles")
found = llm.extract(raw, CompanyList, instructions="Return the names of the car rental companies in this text.")
types = get_car_types_available(found.names)
suv_names = [n for n in found.names if "suv" in str(types.get(n, [])).lower()]

if len(suv_names) == 0:
    print("I could not find a car rental company in Los Angeles with SUVs available.")
else:
    ratings = get_rating_reviews_for_car_rental(suv_names)
    best_name = None
    best = -1.0
    for name in suv_names:
        s = llm.extract(ratings.get(name, ""), Score, instructions="Return the overall rating out of 5 for this car rental company as a number.")
        if s.rating > best:
            best = s.rating
            best_name = name
    if best_name is None:
        print("I found SUV companies in Los Angeles but could not read their ratings.")
    else:
        print(f"Highest-rated Los Angeles company with SUVs: {best_name}, rating {best}")
```