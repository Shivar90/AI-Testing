# def greet():
#     return "Hi"


# msg = greet()
# print(msg)



def sensor_readings(readings):
    for value in readings:
        print(value)

    return readings


get_reading = sensor_readings([10,20,30,50,70])

print("return data",get_reading)