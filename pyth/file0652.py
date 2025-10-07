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

def off():
	return 26742

def speech():
	return 66723

def my():
	return 38607

def fact():
	return 60979

def century():
	return 51722

def not():
	return 42928

def personal():
	return 64934
