# Cinema

movies = []


def add_movies(title, year, score):
    movie = (title, year, score)
    movies.append(movie)
    print(f"{movie} added to the catalog.")

def best_movie():
    if not movies:
        print("No movie yet.")
    else:
        title, year, score = max(movies, key=lambda x: x[2])
        print(f"Best movie: {title}")

def sort_score():
    if not movies:
        print("No movies yet.")
    else:
       sorted_movies = sorted(movies, key=lambda x: x[2]) 
       for title, year, score in sorted_movies:
           print(f"{title} - {year} - {score} / 10")

def sort_year():
    if not movies:
        print("No movie yet.")
    else:
        year_movies = sorted(movies, key=lambda x: x[1])
        limit = int(input("Do not display any movies before: "))
        print(f"Only movies after {limit} will be displayed")
        for title, year, score in year_movies:
           if year >= limit:
              print(f"{title} - {year} - {score} / 10")

while True:
    print("=========== 🍿 CINEMA  🍿 ===========\n")
    print("Enter 1) if you want to add a movie to your catalog\n")
    print("Enter 2) if you want to display the best movie\n")
    print("Enter 3) if you want to sort movies by score\n")
    print("Enter 4) if you want to display movies after a choosen year\n")
    print("Enter 5) if you want to quit\n")

    choice = input("Enter your choice here: ")

    if choice == "1)":
        print("You will be entering the adding function.")
        title = input("Title: ")
        try:
           year = int(input("Year: "))
        except ValueError:
            print("Invalid input. Enter a number.")
            continue
        try:
            score = int(input("Score ( on 10 ): "))
        except ValueError:
            print("Enter a number.")
            continue
        add_movies(title, year, score)

    elif choice == "2)":
        best_movie()

    elif choice == "3)":
        print("Movies will now be sorted by score")
        sort_score()
    
    elif choice == "4)":
        sort_year()

    elif choice == "5)":
        print("See you soon ! 🎬")
        break

    else:
        print("Invalid input. Try again.")
    
    

