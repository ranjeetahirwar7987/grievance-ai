
from database import add_grievance, get_grievances
from analysis import analyze_grievance


def main():

    print("\n================================")
    print("       WELCOME TO GRIEVANCE AI")
    print("================================")

    while True:

        print("\n1. Submit Grievance")
        print("2. View All Grievances")
        print("3. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":

            name = input("Enter your name: ")
            email = input("Enter your email: ")
            subject = input("Enter subject: ")
            description = input("Enter complaint: ")

            result = analyze_grievance(description)

            category = result["category"]

            add_grievance(
                name,
                email,
                category,
                subject,
                description
            )

            print("\n--- AI Analysis ---")
            print("Category:", result["category"])
            print("Priority:", result["priority"])
            print("Suggested Action:", result["suggested_action"])

            print("\nGrievance Submitted Successfully!")

        elif choice == "2":

            grievances = get_grievances()

            print("\n--- All Grievances ---")

            if not grievances:
                print("No grievances found.")

            for grievance in grievances:
                print("\nID:", grievance[0])
                print("Name:", grievance[1])
                print("Email:", grievance[2])
                print("Category:", grievance[3])
                print("Subject:", grievance[4])
                print("Description:", grievance[5])
                print("Status:", grievance[6])

        elif choice == "3":

            print("Thank you for using GrievanceAI!")
            break

        else:
            print("Invalid Choice! Try Again.")


if __name__ == "__main__":
    main()
