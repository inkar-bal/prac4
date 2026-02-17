import json
data = '{"name": "Inkar", "age": 19}'
result = json.loads(data)
print(result)
print(type(result))

print(result["name"])


data = '[1, 2, 3, 4]'
numbers = json.loads(data)
print(numbers)

data = '{"student": {"name": "Ali"}}'
obj = json.loads(data)
print(obj["student"]["name"])


data = '[{"name": "A"}, {"name": "B"}]'
students = json.loads(data)
for s in students:
    print(s["name"])