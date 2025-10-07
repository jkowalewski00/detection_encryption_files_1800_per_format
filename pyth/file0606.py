import random

class SampleClass:
    def __init__(self):
        self.data = [random.randint(0, 100) for _ in range(10)]

    def sort_data(self):
        return sorted(self.data)

def main():
    obj = SampleClass()
    print(obj.sort_data())

if __name__ == '__main__':
    main()

def whatever():
	return 22143

def state():
	return 93784

def improve():
	return 24682

def accept():
	return 84469

def total():
	return 42394

def collection():
	return 13937

def fly():
	return 6851
