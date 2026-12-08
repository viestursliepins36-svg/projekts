import itertools
import datetime
from datetime import time
#import svitr
#Kopīgo personu skaita sākotnējā vērtība katrā grupā
skolenu_skaits=0
skolotaju_skaits=0
darbinieku_skaits=0

#Personas kalse
class Person:
    id_iter= itertools.count()
    
    #Personas izveides funkcija
    def __init__(self,
               var=None,
                uzv=None):
            self.id=next(self.id_iter) +1
            self.vards=var
            self.uzvards=uzv
            a=datetime.datetime.now()
            self.datums=a.strftime("%x") 
    
    #Personas informācijas izvade
    def info_print(self):
        print("Vārds: " + str(self.vards))    
        print("Uzvārds: " + str(self.uzvards)) 
        print("Personas ID: " + str(self.id))
        print("Personas reģistrācijas datums: " + str(self.datums))

#Skolēnu klase
class Skoleni(Person):
    def __init__(self, var,uzv, kl=None):
        super().__init__(var,uzv)
        self.klase=kl

    def info_print(self):
                 super().info_print()
                 print(f"Klase: {self.klase}")

#skolotāju klase     
class Skolotaji(Person):
    def __init__(self, var,uzv):
            super().__init__(var,uzv)

#Darbinieku klase
class Darbinieki(Person):
    def __init__(self, var,uzv):
            super().__init__(var,uzv)


while True:
     try:
        print("_"*38)
        print(f"Ierakstiet: \n1-vēlaties ievadīt skolēnus \n2-izvadīt ievadīto skolēnu \n3-vēlaties ievadīt skolotājus \n4-izvadīt ievadīto skolotāju \n5-vēlaties ievadīt darbiniekus \n6-izvadīt ievadīto darbinieku \n7-izvadīt kopīgo personu skaitu katrā grupā \nQ-vēlaties beigt darbu ar programmu")
        print("_"*38)
        izvele=input("Ievadiet: ")
        print("_"*38)
        if izvele=="1":
            #Skolēnu ievade
            x=int(input("Ievadiet, cik skolēnu Jūs vēlēsieties ievadīt: "))
            #Parāda kļūdu, ja ir ievadīta negatīva vērtība
            while x<0:
                print("Ievadītā vērtība nav derīga. (Ja nevēlaties ievadīt nevienu skolēnu, tad ievadiet 0)")
                x=int(input("Ievadiet, cik skolēnu Jūs vēlēsieties ievadīt: "))
            #Notiek datu ievade, ja iepriekš tā ir pieprasīta
            if x>0:
                for i in range(x):
                    skol1=Skoleni(input("Ievadiet skolēna vārdu: "),
                                    input("Ievadiet skolēna uzvārdu: "),
                                    input("Ievadiet skolēna klasi: ")) 
                    #Kopīgā skolēnu skaita aprēķināšana
                    skolenu_skaits+=1
        elif izvele=="2":   
            #Skolēna izvade
            skol1.info_print() 



        elif izvele=="3":
            #Skolotāju ievade
            y=int(input("Ievadiet, cik skolotāju Jūs vēlēsieties ievadīt: "))
            #Parāda kļūdu, ja ir ievadīta negatīva vērtība
            while y<0:
                print("Ievadītā vērtība nav derīga. (Ja nevēlaties ievadīt nevienu skolēnu, tad ievadiet 0)")
                y=int(input("Ievadiet, cik skolotāju Jūs vēlēsieties ievadīt: "))
            #Notiek datu ievade, ja iepriekš tā ir pieprasīta
            if y>0:
                for i in range(y):
                    skolo1=Skolotaji(input("Ievadiet skolotāja vārdu: "),
                                    input("Ievadiet skolotāja uzvārdu: ")) 
                    #Kopīgā skolotāju skaita aprēķināšana
                    skolotaju_skaits+=1
        elif izvele=="4":
            #Skolotāja izvade
            skolo1.info_print()



        elif izvele=="5":
            #Darbinieku ievade
             m=int(input("Ievadiet, cik darbinieku Jūs vēlēsieties ievadīt: "))
             #Parāda kļūdu, ja ir ievadīta negatīva vērtība
             while m<0:
                 print("Ievadītā vērtība nav derīga. (Ja nevēlaties ievadīt nevienu skolēnu, tad ievadiet 0)")
                 m=int(input("Ievadiet, cik darbinieku Jūs vēlēsieties ievadīt: "))
                #Notiek datu ievade, ja iepriekš tā ir pieprasīta
             if m>0:
                for i in range(m):
                 darb1=Darbinieki(input("Ievadiet darbinieka vārdu: "),
                                  input("Ievadiet darbinieka uzvārdu: ")) 
                 #Kopīgā darbinieku skaita aprēķināšana
                 darbinieku_skaits+=1
        elif izvele=="6":
             #darbinieka izvade
             darb1.info_print()


   
        elif izvele=="7":
            #Kopīgo personu skaits katrā grupā
            print("Skolēnu kopīgais skaits: ", skolenu_skaits)
            print("Skolotāju kopīgais skaits: ", skolotaju_skaits)
            print("Darbinieku kopīgais skaits: ", darbinieku_skaits)
            #Vispār pieteikto pusdienu skaits
            print("Pusdienas ir pieteiktas ",skolenu_skaits+skolotaju_skaits+darbinieku_skaits," personām.")



        elif izvele=="Q" or izvele=="q":
            break
        else:
              print("Ievadītā vērtība ir nederīga!")

     except Exception as e:

        print("\nProgrammas darbības kļūda:", e)

print("Programmas darbība ir beigusies.")