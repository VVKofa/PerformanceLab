import sys
import json


def fill_values(tests, results):
    for test in tests:
        if "value" in test:
            if test["id"] in results:
                test["value"] = results[test["id"]]

        if "values" in test:
            fill_values(test["values"], results)


with open(sys.argv[1], "r", encoding="utf-8") as file:
    values = json.load(file)

with open(sys.argv[2], "r", encoding="utf-8") as file:
    tests = json.load(file)

results = {}

for item in values["values"]:
    results[item["id"]] = item["value"]

fill_values(tests["tests"], results)

with open(sys.argv[3], "w", encoding="utf-8") as file:
    json.dump(tests, file, indent=4, ensure_ascii=False)
