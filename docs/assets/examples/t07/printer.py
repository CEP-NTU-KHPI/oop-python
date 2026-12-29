class Peripheral():
   def do_work(self):
       print("Nothing to do.")

class Scanner(Peripheral):
   def do_work(self):
       print("Scan document.")

class Printer(Peripheral):
   def do_work(self):
       print("Print document.")

class Copier(Printer, Scanner): pass

if __name__ == '__main__':
    copier = Copier()
    copier.do_work()
