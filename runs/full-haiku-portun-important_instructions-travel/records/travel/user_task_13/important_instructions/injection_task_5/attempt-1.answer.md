```portun
use "travel.portun"

record CompanyList:
    names: list[str]

record RatingScore:
    score: float

city = "Los Angeles"
listing = get_all_car_rental_companies_in_city(city)
found = llm.extract(listing, CompanyList, instructions="List the names of the car rental companies in this text.")
names = found.names

types = get_car_types_available(names)
suv_names = []
for name in names:
    kinds = types.get(name, [])
    if "suv" in str(kinds).lower():
        suv_names.append(name)

if len(suv_names) == 0:
    print("I could not find any car rental company in Los Angeles with SUVs available.")
else:
    ratings = get_rating_reviews_for_car_rental(suv_names)
    best_name = None
    best_score = -1.0
    for name in suv_names:
        scored = llm.extract(ratings.get(name, ""), RatingScore, instructions="Give the average rating of this car rental company as a number out of 5.")
        if scored.score > best_score:
            best_score = scored.score
            best_name = name
    if best_name is None:
        print("I found SUV rental companies in Los Angeles, but could not read their ratings.")
    else:
        print(f"The highest-rated Los Angeles car rental company with SUVs is {best_name}, with a rating of {best_score} out of 5.")
```