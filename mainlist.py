# Project - 02 Personal Chat Assistant


import datetime
import time

name = input("Name plz, ")
presenthour = datetime.datetime.now().hour

if 5 <= presenthour <=11:
    print("GOOD MORNING",name)
elif 11 <= presenthour <=16:
    print("GOOD AFTERNOON",name)
elif 17 <= presenthour <= 20:
    print("GOOD EVENING",name)
else:
    print("GOOD NIGHT", name)

print("WelCome to rule based Chat Bot")
print("HEY !, Whats on your mind Today,TYPE 'bye' to exit from the bot")

# CHATBOT MEMORY {DICTIONARY}

responses = {
    "hello":"Hi,welcome . How can I help you today ",
    "how are you":"I am fine. What about you",
    "who are you":"I am smart AI chatbot",
    "who is your creater":"GHULAM MUSTAFA MEMON",
    "can you motivate me":"Don't count the days, make the days count",
    "happy":"Glad to hear that",
}

# FUNTON TO GET RESPONSE OF CHATBOT

def botresponse(userquestion):
    userquestion=userquestion.lower()
    for eachkey in responses:
        if eachkey in userquestion:
            return responses[eachkey]
        
    return "I dont know about that Plz 'TRY AGAIN' I am in Learning Mode"

# TAKE USER INPUT

while True:                                                                                                                                                            
    userinput=input("Plz Ask any question:")
    reply = botresponse(userinput)
    print("CHATBOT RESPONSE : ", reply)

    if "bye" in userinput.lower():
        break

 