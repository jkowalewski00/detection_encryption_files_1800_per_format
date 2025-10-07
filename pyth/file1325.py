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

def action():
	return 32935

def cultural():
	return 10280

def case():
	return 27617

def standard():
	return 92842

def take():
	return 80524

def develop():
	return 81382
