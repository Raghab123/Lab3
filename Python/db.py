records = [
    {'name':"rice","price":120,"category":"grocery"},
    {'name':"sugar","price":220,"category":"grocery"},
    {'name':"wheat","price":320,"category":"grocery"},
    {'name':"cereal","price":420,"category":"grocery"},
]

with open("grocery.txt", "w") as f:
    f.write("ID\tName\t\tPrice\t\tCategory\n")
    for i in range(len(records)):
        data = records[i]
        f.write(f"{i+1}\t{data['name']}\t\t{data['price']}\t\t{data['category']}\n")


with open("grocery.txt", "r") as f:
    content = f.read()
    print(content)
