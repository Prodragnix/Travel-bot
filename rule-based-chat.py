import re,random
from colorama import Fore,init
init(autoreset=True)
destinations={
    'beaches':['Bali','Maldives','Phuket'],
    'moutains':['himaliyas','swiss alps','rocky mountains'],
    'cites':['tokyo','paris','new york']
}
jokes=['I tried to make small talk with an ice cube.\nIt gave me the cold shoulder.',
       "I told my computer I needed a break... Now it won’t stop sending me vacation ads.",
       "I told my shoes I’m tired. They said, “We’ve been carrying you for years.”",
       "I told my brain to chill. It started overthinking about how to relax."]
def normalize(text):
    return re.sub(r'\s',' ',text.strip().lower())
def recommend():
    print(Fore.CYAN+'Travelbot: Beaches, Mountains or Cities?')
    preference=input(Fore.YELLOW+'You: ')
    preference=normalize(preference)
    if  preference in destinations:
        suggestion=random.choice(destinations[preference.lower()])
        print(Fore.GREEN+f'Travelbot: How about {suggestion}')
        print(Fore.CYAN+'Travelbot: Do you like it? (Yes or no)')
        answer=input(Fore.YELLOW+'You: ').lower()
        if answer=='yes':
            print(Fore.GREEN+f'Travelbot: Awesome, enjoy your trip to {suggestion}')
        elif answer=='no':
            print(Fore.RED+"Travelbot: Let's try another place")
            recommend()
        else:
            print(Fore.RED+'Travelbot: I will suggest again')
            recommend()
    else:
        print(Fore.RED+'Travelbot: Sorry, I do not have that destination.')
    show_help()
def packingtips():
    print(Fore.CYAN+'Travelbot: Where to?')
    location=normalize(input(Fore.YELLOW+'You: '))
    print(Fore.CYAN+'Travelbot: HGow many days? ')
    days=input('You: ')
    print(f'Travelbot: Packing tips for {days} days in {location}')
    print(Fore.GREEN+'-Pack versatile clothes')
    print(Fore.GREEN+'-Bring chargers and adapters')
    print(Fore.GREEN+'-Check weather forecast')
def tell_joke():
    print(Fore.YELLOW+f'Travelbot: {random.choice(jokes)}')
def show_help():
    print(Fore.MAGENTA+'\nI can: ')
    print(Fore.GREEN+'\nsUGGEST TRAVEL SPOTS')
    print(Fore.GREEN+'\nOffer packing tips (say packing)')
    print(Fore.GREEN+'\nSay a joke (say joke)')
    print(Fore.CYAN+'\nExit or bye to quit')
def chat():
    print(Fore.CYAN+'Hello I am Travelbot')
    name=input(Fore.YELLOW+'Your name?')
    print(Fore.GREEN+f"nice to meet you{name}")
    show_help()
    while True:
        user=input(Fore.YELLOW+f'{name}:')
        user=normalize(user)
        if 'recommend' in user or 'suggest' in user:
            recommend()
        elif 'pack' in user or 'packing' in user:
            packingtips()
        elif 'joke' in user or 'funny' in user:
            tell_joke()
        elif 'exit' in user or 'bye' in user:
            print('Travel safe, Good bye!')
            break
        elif "help" in user:
            show_help()
        else:
            print(Fore.RED+'Travelbot: I did noy understand')
if __name__=='__main__':
    chat()