import pytest

from drivers.booking_driver import BookingDriver


@pytest.mark.parametrize(
    "seats, age, tickets, expected_success, expected_message, expected_seats",
    [
        pytest.param(
            20, 25, 2, True, "Booking successful", 18,
            id="adult-books-two-tickets",
        ),
        pytest.param(
            2, 13, 2, True, "Booking successful", 0,
            id="thirteen-year-old-books-last-two-seats",
        ),
        pytest.param(
            20, 12, 1, False, "Customer does not meet age requirement", 20,
            id="underage-customer",
        ),
        pytest.param(
            20, 25, 0, False, "Invalid ticket quantity", 20,
            id="zero-tickets",
        ),
        pytest.param(
            2, 25, 3, False, "Not enough seats available", 2,
            id="request-exceeds-available-seats",
        ),
        pytest.param(
            0, 25, 1, False, "Movie sold out", 0,
            id="sold-out-movie",
        ),
    ],
)
def test_booking(
    seats, age, tickets, expected_success, expected_message, expected_seats
):
    # Given a movie with available seats and a customer of a specified age
    driver = BookingDriver()
    driver.create_movie("The Batman", seats)
    driver.create_customer("Alex", age)

    # When the customer attempts to book tickets
    driver.book_tickets(tickets)

    # Then the outcome, message, and remaining seats match the scenario
    assert driver.booking_succeeded() == expected_success
    assert driver.booking_message() == expected_message
    assert driver.remaining_seats() == expected_seats