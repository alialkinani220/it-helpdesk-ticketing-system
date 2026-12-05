
import json
import os
from datetime import datetime

# File used to store support tickets
FILE_NAME = "tickets.json"


# Load existing tickets
def load_tickets():
    if os.path.exists(FILE_NAME):
        try:
            with open(FILE_NAME, "r") as file:
                return json.load(file)
        except (json.JSONDecodeError, OSError):
            print("Could not read ticket database.")
            return []

    return []


# Save tickets
def save_tickets(tickets):
    with open(FILE_NAME, "w") as file:
        json.dump(tickets, file, indent=4)


# Generate the next ticket ID
def get_next_id(tickets):
    if not tickets:
        return 1

    return max(ticket["id"] for ticket in tickets) + 1


# Create a new support ticket
def create_ticket(tickets):
    print("\n--- CREATE NEW TICKET ---")

    name = input("Employee name: ").strip()
    issue = input("Describe the problem: ").strip()

    if not name or not issue:
        print("Name and issue cannot be empty.")
        return

    print("\nSelect priority:")
    print("1. Low")
    print("2. Medium")
    print("3. High")
    print("4. Critical")

    priority_options = {
        "1": "Low",
        "2": "Medium",
        "3": "High",
        "4": "Critical"
    }

    priority = input("Choose priority (1-4): ").strip()

    if priority not in priority_options:
        print("Invalid priority.")
        return

    ticket = {
        "id": get_next_id(tickets),
        "employee": name,
        "issue": issue,
        "priority": priority_options[priority],
        "status": "Open",
        "created": datetime.now().strftime(
            "%Y-%m-%d %H:%M:%S"
        )
    }

    tickets.append(ticket)
    save_tickets(tickets)

    print(f"\nTicket #{ticket['id']} created successfully!")


# Display all tickets
def view_tickets(tickets):
    print("\n--- ALL SUPPORT TICKETS ---")

    if not tickets:
        print("No tickets found.")
        return

    for ticket in tickets:
        print("-" * 40)
        print("Ticket ID:", ticket["id"])
        print("Employee:", ticket["employee"])
        print("Issue:", ticket["issue"])
        print("Priority:", ticket["priority"])
        print("Status:", ticket["status"])
        print("Created:", ticket["created"])


# Update ticket status
def update_ticket(tickets):
    print("\n--- UPDATE TICKET ---")

    try:
        ticket_id = int(input("Enter ticket ID: "))
    except ValueError:
        print("Please enter a valid number.")
        return

    for ticket in tickets:
        if ticket["id"] == ticket_id:

            print("\n1. Open")
            print("2. In Progress")
            print("3. Resolved")

            choice = input("Select new status (1-3): ").strip()

            statuses = {
                "1": "Open",
                "2": "In Progress",
                "3": "Resolved"
            }

            if choice not in statuses:
                print("Invalid status.")
                return

            ticket["status"] = statuses[choice]
            save_tickets(tickets)

            print("Ticket updated successfully!")
            return

    print("Ticket not found.")


# Search tickets
def search_tickets(tickets):
    print("\n--- SEARCH TICKETS ---")

    search_term = input(
        "Enter employee name or issue keyword: "
    ).strip().lower()

    if not search_term:
        print("Please enter a search term.")
        return

    found = False

    for ticket in tickets:
        if (
            search_term in ticket["employee"].lower()
            or search_term in ticket["issue"].lower()
        ):
            print("-" * 40)
            print("Ticket ID:", ticket["id"])
            print("Employee:", ticket["employee"])
            print("Issue:", ticket["issue"])
            print("Priority:", ticket["priority"])
            print("Status:", ticket["status"])
            found = True

    if not found:
        print("No matching tickets found.")


# Main application menu
def main():
    tickets = load_tickets()

    while True:
        print("\n" + "=" * 40)
        print("       IT HELP DESK SYSTEM")
        print("=" * 40)

        print("1. Create a support ticket")
        print("2. View all tickets")
        print("3. Update ticket status")
        print("4. Search tickets")
        print("5. Exit")

        choice = input("\nSelect an option (1-5): ").strip()

        if choice == "1":
            create_ticket(tickets)

        elif choice == "2":
            view_tickets(tickets)

        elif choice == "3":
            update_ticket(tickets)

        elif choice == "4":
            search_tickets(tickets)

        elif choice == "5":
            print("Thank you for using the IT Help Desk System!")
            break

        else:
            print("Invalid selection. Try again.")


if __name__ == "__main__":
    main()
