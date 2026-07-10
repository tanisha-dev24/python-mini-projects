#import andom modules 
import random

#create subjects 
subjects=[
    "Sharukh khan"
    "Virat kohli"
    "shubhman gill"
    "a mumbai cat"
    "a group of monkeys"
    "prime minister modi"
    "auto rickshaw driver from delhi"
]

actions=[
    "launches"
    "cancels"
    "dances with"
    "eats"
    "declares war on"
    "orders"
    "celebrates"
]

places_or_things=[
    "at red fort"
    "in mumbai loacl train"
    "a plote of samosa"
    "inside parliament"
    "at ganga ghat"
    "during ipl match"
    "at india gate "
]

#3 start the headline generation loop
while True:
    subject= random.choice(subjects)
    action= random.choice(actions)
    place_or_thing= random.choice(places_or_things)

    headline=f"BREAKING NEWS:{subject}{action}{place_or_thing}"
    print("\n"+headline)

    user_input=input("\nDo you want another headline?(yes/no)").strip()
    if user_input=="no":
        break
#goodbye mssge
print("\nThanks for using the Fake News Headline Generator.Have a fun day")    
