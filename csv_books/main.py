import csv

def get_books(filename):
    with open(filename, newline='', encoding='utf-8') as csvfile:
        reader = csv.DictReader(csvfile, delimiter='|')
        return list(map(
            lambda row: [
                row['isbn'],
                row['title'],
                row['author'],
                int(row['quantity']),
                float(row['price'])
            ],
            reader
        ))

def filtered_books(books, keyword):
    filtered = filter(lambda b: keyword.lower() in b[1].lower(), books)
    return list(map(lambda b: [b[0], f"{b[1]}, {b[2]}", b[3], b[4]], filtered))

def books_value(books):
    return list(map(lambda b: (b[0], b[2]*b[3]), books))

