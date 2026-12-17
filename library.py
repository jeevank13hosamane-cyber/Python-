class Book:
    def __init__(self, title, author, pages=0):
        # Your code here: set self.title, self.author, self.pages
        self.title=title
        self.author=author
        self.pages=pages

n = int(input())
books = []
for _ in range(n):
    title, author, pages = input().split("|")
    # Your code here: create a Book, passing pages only when it was given, then append it
    if pages:
        my_book=Book(title,author,int(pages))
        books.append(my_book)
    else:
        my_book=Book(title,author)
        books.append(my_book)
total = 0
for b in books:
    if b.pages == 0:
        print(f"'{b.title}' by {b.author}, page count unknown")
    else:
        print(f"'{b.title}' by {b.author}, {b.pages} pages")
        total += b.pages

print(f"Total known pages: {total}")
