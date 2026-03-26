class TupleAvecTotal(tuple):
    def __new__(cls, iterable): # On ne peut pas redéfinir le __init__ d'un tuple
        return super().__new__(cls, iterable)

    def total(self):
        return sum(self)

    def __str__(self):
        return f"{self.total()} : {super().__str__()}"
    
    def __add__(self, p_autre:tuple|int) :
        pass

if __name__ == '__main__' :
    point_normal:tuple = (5, 5)
    print(point_normal)

    point_addition:TupleAvecTotal = TupleAvecTotal([5, 5])
    print(point_addition.total())
    print(point_addition)