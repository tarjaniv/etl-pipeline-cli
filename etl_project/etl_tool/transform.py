def transform(data):
    new_data = []

    for row in data:
        salary = float(row ["salary"])

        new_row = {
            "name": row["name"],
            "salary": salary,
            "tax": salary * 0.1
        }

        new_data.append(new_row)

    return new_data    