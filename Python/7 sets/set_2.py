movies=input("Enter a list of movies released in 2025:")
list = movies.split()

watched_movies=input("Enter a list of that you have watched:")
watched_list = watched_movies.split()

set_list=set(list)
set_watched_list=set(watched_list)

remaining_movies=set_list.difference(set_watched_list)
print(f"movies that are yet to be watched by user {remaining_movies}")
