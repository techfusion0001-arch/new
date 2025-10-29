def chatbot(): # main function chatbot
  while True:
        user_input=input("Enter Your Choice:")
        user_input=user_input.lower()
        if user_input in ["hello", "hi", "hey","hmm","hm"]:
            answer=["Bot: Hey! How are you? How can I help you? ",
                    "Bot: Hello How are you?",
                    "Bot: Hey Welcome to Mychatbot ",
                    "Bot: Hello Gm,"]
            import random
            print(random.choice(answer))
                    
                
        elif user_input in ["sad","felling sad","not happy"]:
            print(" tum sad hi rhoge")
            
        elif "menu" in user_input:
            print  ("Hey Welcome to My Chatbot\n")
            print  ("U can learn anything using wikipedia \n")
            print  ("Solve math basics problem\n")
            print  ("Read Qoutes\n")
            print  ("U can create Qr\n")
            print  ("Know Current Date & time\n")
            print  ("Generate Otp\n")
            print  ("Calculate Age\n")
            print  ("Hey Welcome to My Chatbot\n")

        elif "want to learn new topic"  in user_input or "learn" in user_input:
            topic=input("Enter topic name:")
            import wikipedia as wp
            summary=wp.summary(topic)
            print(summary)

        
        elif "current date time" in user_input or "date" in user_input:
            import datetime
            now = datetime.datetime.now()
            print("Current Date and Time:", now)
            
        elif "solve math problem" in user_input or "solve" in user_input:
            print("1.Y can solve any expression here \n")
            choice=input("Enter Your Choice:")
            exp=eval(input("Enter Expression"))
            print(exp)
        
        elif "quote" in user_input or "motivate" in user_input:
            quotes = ["Believe in yourself and all that you are!",
             "The harder you work, the luckier you get.",
             "Push yourself, because no one else is going to do it for you.",
             "Great things never come from comfort zones."]
            import random
            print("💡 Quote of the Day:", random.choice(quotes))

        # CALCULATE AGE LOGIC IN YEAR
        elif "myage" in user_input or "calculate age" in user_input:
            import datetime as dt
            age=int(input("Enter Your DOB in Year"))
            c_year = dt.datetime.now().year
            final=c_year-age
            print("Your age in year",final)

        #CREATE QR CODE LOGIC
        elif "qr" in user_input or "createqr" in user_input:
              import qrcode as qr
              data=input("Enter data for QR")
              q=qr.make(data)
              q.save("qrbychatbot.png")
              print("Qr Saved Successfully")
              import os 
              path_qr=os.path.abspath("q")
              print(path_qr)

        # GENERATE OTP
        elif "otp" in user_input or"generateotp" in user_input:
            import random
            otp=random.randint(1000,9999)
            print("Otp is",otp)
      
        elif "bye" in user_input or "q" in user_input:
            print ("Thank You For Using My chatbot")
            break
        else:
            print ("Sorry I am not able to give more answer") 
            
        
chatbot()  # calling chatbot function

def chatbot_plus():  # Enhanced version, keeping original safe
    print("\n🤖 Enhanced Chatbot Features Activated!")
    print("Type 'help' to see new options.\n")

    while True:
        user_input = input("Enter command: ").lower()

        # 1️⃣ Weather info (dummy data)
        if "weather" in user_input:
            print("Today's weather: 🌤️ Sunny, 28°C")

        # 2️⃣ Joke feature
        elif "joke" in user_input:
            import random
            jokes = [
                "Why don't programmers like nature? It has too many bugs!",
                "Debugging: Being the detective in a crime movie where you are also the murderer.",
                "Why do Python programmers wear glasses? Because they can't C!"
            ]
            print("😂", random.choice(jokes))

        # 3️⃣ Reminder creator
        elif "reminder" in user_input:
            task = input("What should I remind you about? ")
            print(f"Reminder set for: '{task}' ⏰")

        # 4️⃣ Currency conversion (static example)
        elif "convert" in user_input or "usd" in user_input:
            amount = float(input("Enter amount in USD: "))
            inr = amount * 84.2
            print(f"{amount} USD = ₹{inr} INR 💰")

        # 5️⃣ Translation (simple demo)
        elif "translate" in user_input:
            word = input("Enter a word to translate (English to Spanish): ")
            translations = {"hello": "hola", "bye": "adiós", "love": "amor", "friend": "amigo"}
            print("Translation:", translations.get(word.lower(), "Not available."))

        # 6️⃣ Countdown timer
        elif "timer" in user_input:
            import time
            seconds = int(input("Enter seconds: "))
            for i in range(seconds, 0, -1):
                print(i)
                time.sleep(1)
            print("⏰ Time’s up!")

        # 7️⃣ Password generator
        elif "password" in user_input:
            import random, string
            chars = string.ascii_letters + string.digits + "!@#$%^&*"
            pwd = ''.join(random.choice(chars) for _ in range(10))
            print("Generated Password:", pwd)

        # 8️⃣ Fun fact
        elif "fact" in user_input:
            facts = [
                "Bananas are berries, but strawberries are not!",
                "Honey never spoils.",
                "Octopuses have three hearts."
            ]
            import random
            print("🧠 Fun Fact:", random.choice(facts))

        # 9️⃣ Basic greeting response
        elif "how are you" in user_input:
            print("I’m just code, but thanks for asking! 😄")

        # 🔟 Exit
        elif "exit" in user_input or "quit" in user_input:
            print("Goodbye from enhanced chatbot! 👋")
            break

        else:
            print("Command not recognized. Try 'weather', 'joke', 'fact', 'timer', etc.")

# chatbot using python
# this is my first mini project for python basics