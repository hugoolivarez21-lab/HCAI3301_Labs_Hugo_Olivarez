# Video Rental Calculator

# Find number of New Releases rented
newReleases = int(input("Enter number of New Releases: "))

# Find number of Oldies rented
oldies = int(input("Enter number of Oldies: "))

# Find Number of Nights rented
nights = int(input("Enter number of Nights: "))

# Calculate total Rental Cost
rentalCost = nights * ((newReleases * 3.00) + (oldies * 2.00))

# Labor Day Promotion
if newReleases + oldies >= 10 or rentalCost >= 50:
    rentalCost *= .8
    print ("You meet the requirements for a discount!")
else:
    print ("You do not meet the requirements for a discount")
    # This is only being printed to see if program works
    # Otherwise this would not be shown

# Calculate total rental cost
print(f"Total rental cost: ${rentalCost:.2f}")