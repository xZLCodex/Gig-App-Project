# Gig Income Calculator and Setlist Planner
# This program calculates income for musicians and allows them to create a setlist

print("Welcome to the Gig Income Calculator")

# Ask user for input values
gigs_per_month = int(input("Enter number of gigs per month: "))
pay_per_gig = float(input("Enter pay per gig: "))
hours_per_gig = float(input("Enter hours per gig: "))

# Calculate income values
monthly_income = gigs_per_month * pay_per_gig
yearly_income = monthly_income * 12
total_hours = gigs_per_month * hours_per_gig

# Prevent division by zero when calculating hourly rate
if total_hours > 0:
    hourly_rate = monthly_income / total_hours
else:
    hourly_rate = 0

# Display calculated results
print("\n--- Income Summary ---")
print("Monthly Income: $", monthly_income)
print("Yearly Income: $", yearly_income)
print("Hourly Rate: $", round(hourly_rate, 2))

# Ask user if they want to create a setlist
choice = input("\nDo you want to create a setlist? (yes/no): ")

# If the user chooses yes, create a setlist
if choice.lower() == "yes":
    num_songs = int(input("How many songs do you want to add? "))

    # Create empty list to store songs
    setlist = []

    # Loop to collect song names
    for i in range(num_songs):
        song = input("Enter song name: ")
        setlist.append(song)

    # Display the completed setlist
    print("\n--- Your Setlist ---")
    for song in setlist:
        print("-", song)

# End of program
print("\nProgram Complete!")
