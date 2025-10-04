### CUSTOMER FEEDBACK ANALYZER ###

# Ask user to paste feedback
feedback = input("Please give us your feedback!")

# Display feedback
print ("Thank you for leaving the following review!:", feedback)

# Trim leading/trailing whitespace
print("Removing whitespaces:", feedback.strip())

# Convert to lowercase
print("Converting to all lowercase:", feedback.lower())

# Count for "refund" and "replacement"
print("How many times do \"refund\" and \"replacement\" show up?", feedback.count("refund"))

# Replace "ASAP" to "as soon as possible"
print("Replacing \"ASAP\" with \"as soon as possible\"", feedback.replace("ASAP", "as soon as possible"))

# Extract first sentence
print("Extract first sentence:", feedback.split('.')[0])

# Check for 'thank you' or 'thanks' and display message accordingly
if 'thank you' in feedback or 'thanks' in feedback:
    print ("Customer expressed gratitude!")
else:
    print ("No gratitude detected.")