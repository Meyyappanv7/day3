class number:
    def __iter__(self):
        self.num=1
        return self
    def __next__(self):
        x=self.num
        self.num=self.num*2
        return(x)
iterator=iter(number())
print(next(iterator))
print(next(iterator))
print(next(iterator))
print(next(iterator))
print(next(iterator))