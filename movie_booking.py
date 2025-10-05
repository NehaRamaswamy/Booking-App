def SingleTon(arg):
    L = []
    def Inner():
        if len(L) == 0:
            obj = arg()
            L.append(obj)
        return L[0]
    return Inner

@SingleTon
class Movie1:
    def __init__(self):
        self.maxtic = 150
    def Booking(self):
        print(f'Available tickets are : {self.maxtic}')
        count = int(input('Enter the number of tickets: '))
        if 0 < count <= self.maxtic:
            self.maxtic -= count
            print('Booked Successfully\n')
        else:
            print('Invalid Entry\n')

@SingleTon
class Movie2:
    def __init__(self):
        self.maxtic = 200
    def Booking(self):
        print(f'Number of tickets are available : {self.maxtic}')
        count = int(input('Enter the number of tickets: '))
        if 0 < count <= self.maxtic:
            self.maxtic -= count
            print('Booked Successfully\n')
        else:
            print('Invalid Entry\n')

@SingleTon
class Movie3:
    def __init__(self):
        self.maxtic = 180
    def Booking(self):
        print(f'Number of tickets are available : {self.maxtic}')
        count=int((input('Enter the number of tickets: ')))
        if 0 < count <= self.maxtic:
            self.maxtic -= count
            print('Booked Successfully\n')
        else:
            print('Invalid Entry\n')

def Bookmys():
    print('1. Movie1 \n2. Movie2 \n3. Movie3')
    ch = int(input('Select the movie : '))
    if ch == 1:
        obj = Movie1()
        obj.Booking()
    elif ch == 2:
        obj = Movie2()
        obj.Booking()
    elif ch == 3:
        obj = Movie3()
        obj.Booking()
    else:
        print('Invalid choice')

def Paytm():
    print('1. Movie1 \n2. Movie2 \n3. Movie3')
    ch = int(input('Select the movie : '))
    if ch == 1:
        obj = Movie1()
        obj.Booking()
    elif ch == 2:
        obj = Movie2()
        obj.Booking()
    elif ch == 3:
        obj = Movie3()
        obj.Booking()
    else:
        print('Invalid Choice')
    
user1 = Bookmys()
user2 = Paytm()
user3 = Bookmys()
user4 = Paytm()