import json
x =  '{ "name":"John", "age":30, "city":"New York"}'
y = json.loads(x)
print(y["age"])


numbers = [1, 2, 3]
json_data = json.dumps(numbers)
print(json_data)

data = {"name": "Tdfd", "age": 56}
json_data = json.dumps(data, indent=4)
print(json_data)


data = {"isStudent": True}
print(json.dumps(data))


data = {
    "student": {
        "name": "Inkar",
        "grade": "A"
    }
}
print(json.dumps(data, indent=2))