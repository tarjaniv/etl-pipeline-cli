import csv

def read_from_csv(filename):
    data = []

    with open(filename,"r") as  file:
        reader  = csv.DictReader(file)
        for row in reader:
            data.append(row) 

    return data        