import csv

def add_to_database(web:str, email:str, password:str):
    with open ("./data.csv","a+",newline="") as csvFile:
        data = (web, email, password)
        add_new = csv.writer(csvFile)
        add_new.writerow(data)


def getInfoFromDB(query):
        with open ("./data.csv","r",newline="") as csvFile:
            data = csv.reader(csvFile)
            for d in data:
                if d[0] == query:
                    return d
