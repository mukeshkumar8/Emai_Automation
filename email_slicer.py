# import json
# def slice_email(email):
#     try:
#         username, provider = email.split("@")
#         return {"username": username, "provider": provider}
#     except ValueError:
#         print(f"Invalid email: {email}")
#         return None
# def main():
#     print("Email Slicer (JSON File Output:-")
#     emails_input = input("Enter emails separated by commas:-")
#     emails = emails_input.split(",")
#
#     sliced_emails = []
#     for email in emails:
#         email = email.strip()
#         result = slice_email(email)
#         if result:
#             sliced_emails.append(result)
#     with open("emails.json", "w") as f:
#         json.dump(sliced_emails, f, indent=4)
#
#     print("Emails have been sliced and saved to emails.json")
#
#
# if __name__ == "__main__":
#     main()

a=[1,2,2,3,4]
b=[3,4,7,8]
a.extend(b)
print(a)
