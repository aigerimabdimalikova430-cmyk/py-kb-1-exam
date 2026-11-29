def add_movie(movies):
    name = input("Enter movie name: ")
    duration = input("Enter movie duration: ")
    major_genre = input("Enter movie major genre: ")

    return {
        "id": max([movie["id"] for movie in movies]) + 1 if movies else 1,
        "title": name,
        "duration": duration,
        "genre": major_genre
    }


def show_movies(movies):
    pass


def delete_movie(movies):
    pass
