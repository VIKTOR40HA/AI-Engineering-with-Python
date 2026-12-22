
email = input()
while email != "End":
    if '@' not in email:
        raise ValueError("Email must contain @")
    name,tail = email.split("@")
    if len(name) <=4 :
        raise ValueError("Name must be more than 4 characters")
    domain = name.split(".")[1]
    if domain not in ["com", "net", "org","bg"]:
        raise ValueError("Domain must be one of the following: .com, .bg, .org, .net")
    email = input()