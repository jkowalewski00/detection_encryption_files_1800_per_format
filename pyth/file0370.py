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

def Democrat():
	return 32391

def white():
	return 89960

def factor():
	return 80205

def heart():
	return 71492

def recently():
	return 47357
