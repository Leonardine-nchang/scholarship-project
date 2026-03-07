#password checker
secret = "s7j90"
guess = ""

while guess != secret:
    guess = input("Enter the password:")

    if guess != secret:
       print("Wrong password! Try again.")
    else:
      print("Access Granted!")