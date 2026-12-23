import json

# Read raw data
with open("data/users.json", "r") as file:
    users = json.load(file)

# Transform data
transformed_users = []

for user in users:
    record = {
        "id": user["id"],
        "name": user["name"],
        "email": user["email"],
        "city": user["address"]["city"],
        "company_name": user["company"]["name"]
    }

    transformed_users.append(record)

# Save transformed data
with open("data/transformed_users.json", "w") as file:
    json.dump(transformed_users, file, indent=4)

print("Transformation completed!")
print("Total records:", len(transformed_users))