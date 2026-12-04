from .booking_system import BookingSystem
from .customer import Customer
from .movie import Movie


def main():
    movie = Movie("The Batman", 20)
    customer = Customer("Alex", 25)

    print(f"{movie.title}: {movie.available_seats} seats available")
    result = BookingSystem().book_ticket(customer, movie, 2)
    print(result["message"])
    print(f"{movie.available_seats} seats remain")


if __name__ == "__main__":
    main()