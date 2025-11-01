class Array:
    def __init__(self):
        self.data = []

    def insert(self, index, value):
        self.data.insert(index, value)

    def delete(self, index):
        if 0 <= index < len(self.data):
            self.data.pop(index)

    def access(self, index):
        return self.data[index] if 0 <= index < len(self.data) else None

    def display(self):
        print("Array:", self.data)

if __name__ == "__main__":
    arr = Array()
    arr.insert(0, 10)
    arr.insert(1, 20)
    arr.insert(2, 30)
    arr.display()
    arr.delete(1)
    arr.display()
