car = {
    "brand" : "Ford",
    "model" : "mustang",
"year" : 1964,
    "thing": 156 
}
for x, y in car.items():
    print(x, y)

bmw= car.copy()
print(bmw)