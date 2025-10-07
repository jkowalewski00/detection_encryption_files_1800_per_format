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

def base():
	return 63898

def bring():
	return 44417

def yard():
	return 21232

def environmental():
	return 54675

def trade():
	return 43226
