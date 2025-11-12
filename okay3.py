class school:
    def __init__(self,name,surname,position):
        self.name=name
        self.surname=surname
        self.position=position
        self.mail=name+surname+"@gmail.com"
    def show_info(self):
        print(f"Mevcut {self.name} {self.surname} {self.position} {self.mail}")
class student(school):
    def __init__(self,name,surname,CLASS):
        super().__init__(name, surname, position="student")
      
        self.CLASS=CLASS
        
    def show_info(self):
        print(f"Mevcut {self.name} {self.surname} {self.CLASS}")
class teacher(school):
    def __init__(self,name,surname,position,salary):
        super().__init__(name, surname, position)
        self.salary=salary

    def show_info(self):
            print(f"Mevcut {self.name} {self.surname} {self.position} {self.salary}")
class school_principal(teacher):
    def __init__(self,name,surname,position,salary,worker=None):
        super().__init__(name, surname, position,salary)
        if worker==None:
            self.worker=[]
        else:
            self.worker=worker
    def show_info(self):
        print(f"Mevcut {self.name} {self.surname} {self.position} {self.salary}")

    def worker_add(self,worker):
        if worker not in self.worker:
            self.worker.append(worker)
        else:
            print("it has in list")

    def worker_remove(self,worker):
        if worker  in self.worker:
            self.worker.remove(worker)
        else:
            print("it has not in list")
    def show_worker(self):
        for WORKER in self.worker:
            print(f"Mevcut {WORKER.name} {WORKER.surname} {WORKER.position} {WORKER.salary}")

ogrenci1=student(name="emir",surname="okuttrn",CLASS= "11-A")
ogrenci1.show_info()
ogretmen1=teacher(name="ali",surname="cabbar",position= "muzikci",salary= 5000 )
ogretmen2=teacher(name="ali1",surname="cabbar1",position= "tarih",salary= 6000 )
ogretmen1.show_info()
ogretmen2.show_info()
yonetici=school_principal(name="john",surname="john",position="prin.",salary=9000)
yonetici.show_info()
print("----------------")
yonetici.worker_add(ogretmen1)
yonetici.worker_add(ogretmen2)
yonetici.show_worker()


