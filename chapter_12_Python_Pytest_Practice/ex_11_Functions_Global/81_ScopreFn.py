public_toilet = "PB"   # Global variable


def home():
    private_toilet = "PT"   # Local variable
    print(public_toilet)
    print(private_toilet)

def stranger():
    print(public_toilet)
    print(private_toilet)


home()

stranger()
