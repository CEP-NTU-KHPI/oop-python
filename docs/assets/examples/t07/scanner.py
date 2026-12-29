from printer import Scanner, Printer

class Copier(Scanner, Printer): pass

if __name__=='__main__':
    copier = Copier()
    copier.do_work()
