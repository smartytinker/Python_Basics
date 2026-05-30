signups = [
            "siddhant@gmail.com",
            "priya@gmail.com",
            "ravi@gmail.com",
            "siddhant@gmail.com",
            "ravi@gmail.com",
            "chetak@gmail.com",
            "priya@gmail.com"
 ]

def checkemail(emails):
    a = []
    b = set()
    for email in emails:
        if email not in b:
            a.append(email)
            b.add(email)
    return a

print(checkemail(signups))