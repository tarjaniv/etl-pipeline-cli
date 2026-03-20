import csv


def transform(data):
    for row in data:
        row["tax"] = row["salary"] * 0.1
    return data

def write_to_csv(data, filename):
    keys = data[0].keys()

    with open(filename, "w", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=keys)
        writer.writeheader()
        writer.writerows(data)

if __name__ == "__main__":
    employees = [
        {"name": "Alice", "salary": 50000},
        {"name": "Bob", "salary": 40000},
        {"name": "Charlie", "salary": 70000}
    ]

    transformed_data = transform(employees)
    write_to_csv(transformed_data, "output.csv")

    # print(transform(employees))
    print("ETL process completed successfully!")