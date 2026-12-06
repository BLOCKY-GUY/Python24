class employee:
    def __init__(self):
        print('EMPLOYEE CREATED')

    def __del__(self):
        print("DESTRUCTER CALLED")

def create_obj():
    print('MAKING OBJECT...')
    obj = employee()
    print('FUNCTION END...')
    return obj

print('Calling Creat_obj() function...')
obj = create_obj()
print('PROGRAM ENG...')