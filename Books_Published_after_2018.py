books = {
    "Book1":2015,
    "Book2":2019,
    "Book3":2021,
    "Book4":2017
}

for book, year in books.items():
    if year > 2018:
        print(book, year)