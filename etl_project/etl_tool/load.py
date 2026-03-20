import csv 

def write_to_csv(data, filename):

    if not data:
        print("No data to write")
        return
    
    keys =  data[0].keys()

    with open(filename, "w", newline="") as file:
        writer = csv.DictWriter(file,fieldnames=keys)
        writer.writeheader()
        writer.writerows(data)