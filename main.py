# AI Chatbot for Intern Support

print("=================================")
print("   INTERNEE.PK AI CHATBOT")
print("=================================")

while True:

    question = input("\nAsk your question: ").lower()

    if "internship" in question:
        print("Bot: Our internships provide practical learning experience.")

    elif "certificate" in question:
        print("Bot: Certificates are provided after successful completion.")

    elif "duration" in question:
        print("Bot: Most internships are 4 to 8 weeks long.")

    elif "course" in question:
        print("Bot: We offer AI, Python, Web Development, Cyber Security and many more courses.")

    elif "contact" in question:
        print("Bot: Please contact the support team through the Internee.pk website.")

    elif "bye" in question or "exit" in question:
        print("Bot: Thank you! Have a great day.")
        break

    else:
        print("Bot: Sorry, I don't understand your question.")