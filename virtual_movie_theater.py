"""
Jordyn Paul
CY5003 Spring 2026
Module 5 Assignment

This program was originally created in the first lab we had for CY5001.
I updated it a little bit to include error handling and input validation,
as it did not have any of that originally.
"""

from enum import Enum
import re
import os
os.system("")


def ticket_holder_info():
    '''a function that intakes the ticket holder's name 
    and checks if they are a member of the movie club'''

    ticket_holder = input("What is the name of the ticket holder? ")
    # IMPROVEMENT: No maximum length check on ticket_holder input. A very long
    # name could cause performance issues or unexpected behavior downstream.
    # Recommend adding: if len(ticket_holder) > 100: ticket_holder = ticket_holder[:100]
    if ticket_holder == "":
        ticket_holder = "Guest"
    print(f"Welcome to the Virtual Movie Night, {ticket_holder}!")

    try:
        with open("movie_ticket_holders.txt", "r", encoding="utf-8") as file:
            movie_ticket_holders = [line.strip() for line in file]
    # SECURITY: Membership is granted based solely on name-matching from a plain
    # text file with no integrity verification. Anyone with file system access
    # could manually add their name to receive unauthorized discounts.
    except FileNotFoundError:
        movie_ticket_holders = []

    is_member = False

    if ticket_holder in movie_ticket_holders:
        print(f"Welcome back, {ticket_holder}! Enjoy your movie night!")
        is_member = True

    else:
        member_status = ""
        while member_status.lower() not in ["yes", "no"]:
            member_status = input("Would you like to become a member of our movie club? (yes/no) ")
            if member_status.lower() == "yes":
                # SECURITY: ticket_holder is written directly to file without
                # sanitization. A user could inject newline characters (e.g. '\n')
                # to corrupt the file or spoof additional fake member entries.
                with open("movie_ticket_holders.txt", "a", encoding="utf-8") as file:
                    file.write(f"{ticket_holder}\n")
                movie_ticket_holders.append(ticket_holder)
                print("Great! You will receive a 10% discount on your purchase.")

                is_member = True

            elif member_status.lower() == "no":
                print("No worries! You can still enjoy the movie night.")

            else:
                print("Invalid input. Please enter 'yes' or 'no'.")
    return ticket_holder, is_member


def calculate_total_cost(movie_ticket, popcorn_buckets, drinks):
    """a function that calculates the total cost of the movie tickets, 
    popcorn buckets, and drinks"""

    total_cost = round(
        float(movie_ticket) * 7.95
        + float(popcorn_buckets) * 8.95
        + float(drinks) * 4.25, 2
    )
    return total_cost


def validate_email(email):
    """a function that validates email format, intaking the user's input"""

    # SECURITY: This regex pattern is too permissive. It does not enforce a
    # minimum TLD length, allows consecutive dots, and could pass malformed
    # addresses. Consider using the 'email-validator' library for stricter checks.
    pattern = r"^[\w\.-]+@[\w\.-]+\.\w+$"

    if not re.match(pattern, email):
        raise ValueError("Invalid email format")

    return email


class Movies(Enum):
    """an enum class to list the movies available for the virtual movie night"""

    FAST_FIREWALL = "The Fast and the Firewall"
    SOCIAL_NETWORK = "The Social Network Security"
    HACK_FUTURE = "Hack to the Future"
    SILENCE_LANS = "Silence of the LANs"
    DOWNLOADED_SUMMER = "I Know What You Downloaded Last Summer"
    CAPTAIN = "Captain America: The Winter Server"
    GOT_MALWARE = "You've Got Malware"
    LORD_PINGS = "Lord of the Pings"
    TEN_THINGS = "Ten Things I Hate About Your Code"
    FINDING_NODE = "Finding Node"


def main():
    """Now working in the main function, no parameters needed"""

    ticket_holder, is_member = ticket_holder_info()

    showings = [movie.value for movie in Movies]
    lower_showings = [movie.lower() for movie in showings]

    print("Here are the movies we have showing tonight:")
    for movie in lower_showings:
        print(f"- {movie}")

    movie_choice = ""

    while movie_choice not in lower_showings:
        movie_choice = input("Which movie would you like to watch? ").lower()
        if movie_choice.lower() not in lower_showings:
            print("Sorry, that movie is not showing tonight.")

    final_movie_choice = movie_choice.title()
    print(f"Great choice! Enjoy {final_movie_choice}!")

    while True:
        try:
            movie_ticket = int(input("How many tickets are you buying? "))
            if movie_ticket <= 0:
                print("Number of tickets must be at least 1. Please try again.")
                continue
            break
        except ValueError:
            print("Invalid input. Please enter a valid number of tickets.")
    while True:
        popcorn_buckets = input("How many buckets of popcorn? ")
        if popcorn_buckets == "":
            popcorn_buckets = 0
            break
        try:
            popcorn_buckets = int(popcorn_buckets)
            if popcorn_buckets < 0 or popcorn_buckets > movie_ticket:
                print("Number of popcorn buckets cannot be negative "
                "and cannot exceed number of tickets. "
                "Please try again.")
                continue
            break
        except ValueError:
            print("Invalid input. Please enter a valid number of popcorn buckets.")
    while True:
        drinks = input("How many drinks? ")

        if drinks == "":
            drinks = 0
            break
        try:
            drinks = int(drinks)

            if drinks < 0 or drinks > movie_ticket:
                print("Number of drinks cannot be negative "
                "and cannot exceed number of tickets. Please try again.")
                continue
            break
        except ValueError:
            print("Invalid input. Please enter a valid number of drinks.")

    total_cost = calculate_total_cost(movie_ticket, popcorn_buckets, drinks)

    print(f"Your total cost is ${total_cost: .2f}")

    if is_member:
        discount = total_cost * 0.10
        print(f"Your price after the discount is ${round(total_cost - discount, 2): .2f}")
    while True:
        email = input(
            "Is there an email associated with this ticket? "
            "If yes, please enter it now. If no, just press enter. "
        )

        if email == "":
            break
        try:
            validate_email(email)
            print(f"Thank you! A confirmation email will be sent to {email}.")
            break
        except ValueError:
            print("Invalid email format. Please try again.")

    print(f"Enjoy the movie, {ticket_holder}! \n")

if __name__ == "__main__":
    main()