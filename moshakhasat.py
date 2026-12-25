age=int(input("sennet ro wared kon:"))
nime=input("nime avali hasti ya nime dovomi? ")
motavaled=1405-age
paye2=(age-6)
paye1=(age-5)
if nime=="2":
    if age==6:
        print("paye ye pish dabestani")
    if age==5:
        print("paye ye kudakestan")
    if age<5:
        print(f"motavaled sale {motavaled}")
    if age<18:
        print(f"paye ye {paye2}")
        print(f"motavaled sale {motavaled}")
    if age>31:
        print(f"motavaled sale {motavaled}")
    if age==18:
        print("paye ye davazdaho ya konkur ya daneshgah")
        print(f"motavaled sale {motavaled}")
    if age>18:
        if age<22:
            lisans=4
            nime2_lisans=int(lisans-(age-18))
            print(f"{nime2_lisans} sal mande be gereftan madrake lisans")
            print(f"motavaled sale {motavaled}")
    if age==22:
            print("dar hale gereftan madrake lisans")
            print(f"motavaled sale {motavaled}")
    if age>22:
        if age<24:
            foghelisans1=2
            foghelisan2=int(foghelisans1-(age-22))
            print(f"{foghelisan2} sal mande ba gereftan madrake foghelisans")
            print(f"motavaled sale {motavaled}")
    if age==24:
        print("dar hale gereftane madrake foghelisans")
        print(f"motavaled sale {motavaled}")
    if age>24:
        if age<32:
            doctora=6
            doctora2=int(doctora-(age-26))
            print(f"{doctora2} sal mande be gereftan madrake doktora")
            print(f"motavaled sale {motavaled}")
if nime=="1":
    if age<17:
        if age<21:
            print(f"paye ye {paye1}")
            print(f"motavaled sale {motavaled}")
    if age==17:
        print("paye ye davazdaho ya konkur")
        print(f"motavaled sale {motavaled}")
    if age>17:
        if age<21:
            lisans=4
            nime2_lisans=int(lisans-(age-17))
            print(f"{nime2_lisans} sal mande be gereftan madrake lisans")
            print(f"motavaled sale {motavaled}")
    if age==21:
            print("dar hale gereftan madrake lisans")
            print(f"motavaled sale {motavaled}")
    if age>21:
        if age<23:
            foghelisans1=2
            foghelisan2=int(foghelisans1-(age-21))
            print(f"{foghelisan2} sal  mande ba gereftan madrake foghelisans")
            print(f"motavaled sale {motavaled}")
    if age==23:
        print("dar hale gereftane madrake foghelisans")
        print(f"motavaled sale {motavaled}")
    if age>23:
        if age<31:
            doctora=6
            doctora2=int(doctora-(age-25))
            print(f"{doctora2} sal mande be gereftan madrake doktora")
            print(f"motavaled sale {motavaled}")
        if age>31:
            print(f"motavaled sale {motavaled}")
            if age==5:
                    print("paye ye pish dabestani")
        if age==4:
            print("paye ye kudakestan")
        if age<4:
            print(f"motavaled sale {motavaled}")