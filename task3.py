print("chatbot:Hellow!I am you python chatbit Type 'exit' to quit.\n")
while True:
    user=input("you:").lower()
    if user == "exit":
        print("Chatbot:Good bye have a Good Day!")
        break
    if "hello" in user or "hi" in user:
        print("Chatbot:Hi!How i can help you?")
    elif "your name" in user:
        print("chatbot:I am your python chatbot")
    elif "how are you" in user:
        print("Chatbot:I am just program, but I am doing great!")
    elif "weather" in user:
        print("Chatbot:Sorry,I cannot check real weather yet.")
    elif "bye" in user:
        print("chatbot:Bye!Take Care.")
    else:
        print("Chatbot:I donot understand")
        
