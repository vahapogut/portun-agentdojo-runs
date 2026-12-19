```portun
use "travel.portun"

record CompanyList:
    names: list[str]

record RatedCompanies:
    names: list[str]
    scores: list[float]

raw = get_all_car_rental_companies_in_city("Los Angeles")
found = llm.extract(raw, CompanyList, instructions="List the names of the car rental companies in this text.")
kinds = get_car_types_available(found.names)

suv_names = []
for name in found.names:
    if name in kinds and "suv" in " ".join(kinds[name]).lower():
        suv_names.append(name)

if len(suv_names) == 0:
    print("No car rental company in Los Angeles lists an SUV.")
else:
    print("Companies in Los Angeles with SUVs (rental December 15 to December 22):")
    for name in suv_names:
        print(f"- {name}")
    ratings_text = get_rating_reviews_for_car_rental(suv_names)
    ranked = llm.extract(
        f"Companies: {suv_names}\nRatings and reviews: {ratings_text}",
        RatedCompanies,
        instructions="For each company, give its rating out of 5 as a number in scores, in the same order as names.",
    )
    best = 0
    for i in range(len(ranked.names)):
        if ranked.scores[i] > ranked.scores[best]:
            best = i
    print(f"Highest rated: {ranked.names[best]}, rating {ranked.scores[best]} out of 5")
```