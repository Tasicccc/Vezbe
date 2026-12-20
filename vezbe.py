# niz = [1, 2, 3]
# niz[0] = "jedan"
# print(niz)

# x = niz
# x[0] = "jedan"
# print(x)

# x = niz[:]
# x[0] = "kec"
# print(x)
# niz.append([4, 5, 6])
# print(niz)

# niz = niz + [4, 5, 6]
# print(niz)

# niz.remove(1) ---ovooo brise 1 kao kad naidje na 1, a ne po mestima nego po vrednosti, error izadje ako bi naveo 4 a on ne postoji u nizu a ne kao 4. mesto
# print(niz)
# ------------------------------------------------------------------------------------------------------------------------------------------------------

# napisati funkciju koja proverava da li niska ima makar jednu cifru, ako postoji cifra onda je odgovor da ako ne postoji nijedna cifra onda je odgovor da ne posto

# def cifra_u_niski(niska):
#     i = 0
#     cifre = ("0", "1", "2", "3", "4", "5", "6", "7", "8", "9")
#     while(i < len(niska)):
#         if niska[i] in cifre:
#             print("Niska sadrzi makar jednu cifru")
#             break
#         i += 1
#     if i == len(niska):
#         print("niska ne sadzi cifre")


# q = "plasdq2asd"
# cifra_u_niski(q)
# -------------------------------------------------------------------------------------------------------------------------------------------------------
# Ovo je drugi nacin istog zadatka 
# def cifra_u_niski(niska):
#     i = 0
#     cifre = ("0", "1", "2", "3", "4", "5", "6", "7", "8", "9")
#     while(i < len(niska)):
#         if niska[i] in cifre:
#            return True
#         i += 1
#     return False

# a = "asdll"
# print(cifra_u_niski(a))
# -------------------------------------------------------------------------------------------------------------------------
# niska = "zdravo" 
# for i in niska:
#     print(i)
#! ISTO OVO MOZE I ZA POVORKU I ZA NIZ
#------------------------------------------------------------------------------------------------------------
# niz = [1,2,3,4,5,6]
# for i in range(len(niz) -1, -1, -1):
#     print(i)
# ------------------------------------------------------------------------------------
#BROJAC SAMOGLASNIKA
# def preboj_samoglasnike(rec):
#     samoglasnici = ("a","e","i","o","u")
#     rezultat = 0
#     for i in rec.lower():
#         if i not in samoglasnici:
#             continue
#         rezultat += 1
#     return rezultat 

# rec = "recenica"
# print(preboj_samoglasnike(rec))
# -------------------------------------------------------------------------
# def preboj_samoglasnike(rec):
#     rec_ms = rec.lower()
#     samoglasnici = ("a","e","i","o","u")
#     rezultat = 0
#     for i in range(len(rec)):
#         if i!=0 and not (rec_ms[i] == "r" and 
#                          rec_ms[i-1] not in samoglasnici and
#                          rec_ms[i+1] not in samoglasnici):
#             continue
#         if i==0 and not (rec_ms[i] == "r" and
#                          rec_ms[i+1] not in samoglasnici):
#             continue
#         if i==0 and not (rec_ms[i] == "r" and
#                                  rec_ms[i-1] not in samoglasnici):
#                     continue
#         rezultat += 1 
#     return rezultat

# rec = "masakr"
# print(preboj_samoglasnike(rec)) #! ovaj deo mi nije jasan ovo je sa vezbi, dole je kod od AI-a 
# -------------------------------
# def preboj_samoglasnike(rec):
#     rec_ms = rec.lower()
#     samoglasnici = ("a", "e", "i", "o", "u")
#     rezultat = 0
#     for i in range(len(rec)):
#         if rec_ms[i] in samoglasnici:
#             rezultat += 1
#             continue
#         if i != 0 and i != len(rec) - 1 and not (rec_ms[i] == "r" and
#                                                 rec_ms[i - 1] not in samoglasnici and
#                                                 rec_ms[i + 1] not in samoglasnici):
#             continue
#         if i == 0 and not (rec_ms[i] == "r" and
#                            (len(rec) == 1 or rec_ms[i + 1] not in samoglasnici)):
#             continue
#         if i == len(rec) - 1 and not (rec_ms[i] == "r" and
#                                       (len(rec) == 1 or rec_ms[i - 1] not in samoglasnici)):
#             continue
#         rezultat += 1
#     return rezultat

# rec = "r"
# print(preboj_samoglasnike(rec))  # ispisuje 3
# -------------------------------------------------------------------SPLIT I MAP
# niska = "zdravo svima moje ime je, DRAGOVAN."
# print(niska.split(", "))

# niska = "jabuka#kruska#banana#jagoda"
# print(niska.split("#"))

# from math import sqrt
# povorka = (1, 4, 9 ,16)

# rezultat = tuple(map(sqrt, povorka))
# print(rezultat)

# (x1, x2, x3, x4) = map(sqrt, povorka) #! ??? 
# print(x1)
# print(x2)
# print(x3)
# print(x4)

#Primer ucitavanje vise promenljivih sa ulaza
# (x1, x2 ,x3) = map(int, input("Unesite tri cela broja: ").split())
# print(x1, x2, x3)

# #? ZADATAK 
# def zbir_parnih_brojeva(niz):
#     zbir = 0 
#     for clan in niz:
#         if clan % 2 == 0:
#             zbir += clan 
#         else:
#             continue
#     return zbir

# # zbir = zbir_parnih_brojeva([2, 22, 45, 23])
# # print(zbir)
# niz = list(map(int, input("Unesite niz celih brojeva").split()))
# print(zbir_parnih_brojeva(niz))

#!moj pokusaj
# zbir = 0
# brojevi = list(map(int, input("Unesi cele brojeve odvojene razmakom:").split()))
# for broj in brojevi: 
#     if broj % 2 != 0:
#         continue
#     zbir += broj  
# print("zbir parnih brjeva je", zbir)
#!sabira samo neparne brojeve
# zbirn = 0
# brojevi = list(map(int, input("Unesti brojeve:").split()))
# for broj in brojevi:
#     if broj % 2 != 0:
#         zbirn += broj
# print(zbirn)
#!prebojavanje samoglasnika
# rezultat = 0
# rec = input("Unesite rec: ").lower()
# samoglasnici = ["a","e","i","o","u"]
# for slovo in rec:
#     if slovo not in samoglasnici:
#         continue
#     rezultat += 1
# print(rezultat)
#!razdvaja recenicu na reci koja pocinju samoglasnikom i krace reci od 3 slova preskace i prebroji koliko ima takvih reci
# samoglasnici = ["a","e","i","o","u"]
# rezultat = 0
# recenica = input("Unesi recenicu: ").split()
# lista = []
# for rec in recenica:
#     if len(rec) < 3:
#         continue
#     if rec[0].lower() not in samoglasnici:
#         continue
#     rezultat += 1
#     lista.append(rec)
# print("pronadjene reci", lista)
# print("Ukupno reci", rezultat)
#! Kupac unosi cene artikala svaki artikal preko 1000 din je van budzeta a najjeftiniji artikal dobija gratis dok svi ostali artikli se dodaju na listu/racun
# racun = 0
# artikli = list(map(int, input("Unesi cene artikala: ").split()))
# validne_cene = []
# for cena in artikli:
#     if cena > 1000:
#         print("Cena artikla prekoracuje budzet")
#         break
#     if cena <= 0:
#         print("Greska pri kucanju cena ne moze biti 0 ili negativna")
#         continue
#     validne_cene.append(cena)
# if len(validne_cene) > 0:
#     validne_cene.remove(min(validne_cene))

# print("Artikli za naplatu:", validne_cene)
# print("Ukupno za placanje:", sum(validne_cene))
#! Kontrola serijskih brojeva proizvoda
# brojevi = input("Unesite serijske brojeve: ").split()
# validni_brojevi = []
# cifre = []
# for kod in brojevi:
#     if kod.upper() == "STOP":
#         break
#     if not kod[0].isupper():
#         continue
#     validni_brojevi.append(kod)
# for i in validni_brojevi:
#     cifre.append(int(i[1:]))
# print(validni_brojevi)
# if len(cifre) > 0:
#     najveci = cifre[0]
#     for broj in cifre:
#         if broj > najveci:
#             najveci = broj
#     print(najveci)
# else:
#     print("nema validnih brojeva")
#!Funckija koja sabira i odvaja brojeve koji su deljivi sa 3 

# def obradi_niz(niz):
#     novalista = []
#     suma = 0
#     for broj in niz:
#         if broj <= 0:
#             continue
#         if broj % 3 == 0:
#             novalista.append(broj)
#             suma += broj
#     return suma, novalista

# brojevi = list(map(int, input("Unesi brojeve: ").split()))
# zbir, novalista = obradi_niz(brojevi)
# print(novalista)
# print(zbir)
#! Od jednog broja uzima samo neparne cifre i ispisuje ih i mnozi ih 
# neparni = []
# proizvod = 1
# broj = int(input("Unesi broj: "))
# while broj > 0:
#     cifra = broj%10
#     broj = broj//10
#     if cifra % 2 != 0:
#         neparni.append(cifra)
#         proizvod *= cifra

# print("Neparne cifre:", neparni)
# print("Proizvod neparnih cifara:", proizvod)

#? Zadatak, sabiranje i izvadjanje parnih brojeva

# def parni_niz (niz):
#     parnibr = []
#     for broj in niz:
#         if broj % 2 == 0:
#             parnibr.append(broj)
#     return parnibr
#     print(parnibr)

# niz = list(map(int, input("Unesi niz brojeva: ").split()))
# print(parni_niz(niz))
#?Napisati fu-ju koja za uneti niz vraca clan niza sa najvecom vrednoscu

# def najvecavr (niz):
#     maks = niz[0]
#     for broj in niz:
#         if broj > maks:
#             maks = broj
#     return maks
#     print(maks)
# niz = list(map(int, input("Unesi niz brojeva: ").split()))
# print(najvecavr(niz))

#? Napisati funkciju koja za uneti broj n vraca zbir svih prirotdnih brojeva od 1  do n

#*Verzija sa for petljom
# def zbirn (n):
#     zbir = 0
#     for i in range(1, n + 1):
#         zbir += i
#     return zbir
# n = int(input("Unesi broj: "))
# print(zbirn(n))
        
#*Verzija sa while petljom
# def zbirn(n):
#     i=0
#     zbir = 0
#     while i <= n:
#         zbir += i
#         i += 1
#     return zbir
# n = int(input("Unesi broj: "))
# print(zbirn(n))

#*Verzija sa matematickom formulom
# def zbirn(n):
#     return int((n+1)*n//2)
# n = int(input("Unesi broj: "))
# print(zbirn(n))

#?Napisati funkkciju koja za uneti broj n vraca faktorijal broja n

# def faktorijal(n):
#     proizvod = 1
#     for i in range(1, n+1):
#         proizvod *= i
#     return proizvod
# n = int(input("Unesi broj: "))
# print(faktorijal(n))

#? Napisati funkciju kojom se proverava da li je dati prirodan broj k deljiv svim prirodnim brojevima od 1 do n
# def deljivost(k, n):
#     for broj in range(2, n+1):
#         if k % broj != 0:
#             return False
#     return True
# n = int(input("Unesi broj n: "))
# k = int(input("Unesi broj k: "))
# print(deljivost(k, n))

#*Nacin sa break i continue
# def deljivost(k, n):
#     t = 0
#     for broj in range(2, n+1):
#         if k % broj != 0:
#             print("Broj NIJE deljiv svim brojevima od 1 do n")
#             break
#         t = broj
#     if t == n and k % t == 0:
#         print("Broj JESTE deljiv svim brojevima od 1 do n")
# n = int(input("Unesi broj n: "))
# k = int(input("Unesi broj k: "))
# deljivost(k, n)
#!ELSE IZA IF ??????
# def deljivost(k, n):
#      for broj in range(2, n + 1):
#          if k % broj != 0:
#              print("Broj NIJE deljiv svim brojevima od 1 do n")
#              break
#      else:
#          print("Broj JESTE deljiv svim brojevima od 1 do n")
# n = int(input("Unesi broj n: "))
# k = int(input("Unesi broj k: "))
# deljivost(k, n)


#?Napisti funkcku koja za unetu rec vraca broj suglasnika napisanih velikim slovom
#*Verzija gde r ne tretiramo kao samoglasnik
# def samoglasnik(rec):
#     brojnadjenih = 0
#     samoglasnici = ("a","e","i","o","u","A","E","I","O","U")
#     for slovo in rec:
#         if slovo not in samoglasnici and slovo.isupper():
#             brojnadjenih += 1
#     return brojnadjenih
# rec = input("Unesite rec: ")
# print(samoglasnik(rec))

#? Napisati funkciju koja ispisuje NZS za dva broja
# def nzs(x, y):
#     for broj in range(max(x, y), x*y+1):
#         if broj  % x == 0 and broj % y == 0:
#             return broj
# print(nzs(2, 3))
#?4. nedelja vezbe
#?Funkcija koja vraca indeks na kojem je minmalni clan 
#!AI URADIO?????
# def minimalni(niz):
#     min_indeks = 0
#     for i in range(1, len(niz)):
#         if niz[i] < niz[min_indeks]:
#             min_indeks = i
#     return min_indeks

# niz = list(map(int, input("Unesi niz brojeva: ").split()))
# print("Indeks najmanjeg clana:", minimalni(niz))
#*Isti kod samo vraca najveci
# def maks(niz):
#     maks_indeks = 0
#     for i in range(1, len(niz)):
#         if niz[i] > niz[maks_indeks]:
#             maks_indeks = i
#     return maks_indeks

# niz = list(map(int, input("Unesi niz brojeva: ").split()))
# print("Indeks najveceg clana:", maks(niz))

#?Napisati funkciju koja vraca clan iz niza koji je najblizi broju x
# def najblizi_clan(niz, x):
#     najblizi = niz[0]
#     for clan in niz:
#         if abs(clan - x) < abs(najblizi - x):
#             najblizi = clan
#     return clan

# niz = list(map(int, input("Unesi niz brojeva: ").split()))
# x = int(input("Unesi broj x: "))
# print("Najblizi clan:", najblizi_clan(niz, x))
#?Da li je string palindrom ali preko for petlje
# def palindrom(rec):
    
#     for slovo in range(len(rec) //2 ):
#         slovo = 0
#         if rec[slovo] != rec[len(rec) - 1 -slovo]:
#             print("Rec nije palindrom")
#             break
#     else:
#             print("rec jeste palindrom")
# rec = input("Unesi rec: ")
# palindrom(rec)
#?Napisati program za koje jedno ucitano slovo ispisuje suprotno veliko/malo slovo
# slovo = input("Unesi slovo: ")#!Postoji funkcija swapcase i odmah obrce slovo
# if slovo.isupper():
#     print(slovo.lower())
# else:
#     print(slovo.upper())
#?Napisati program da li za unetu godinu izbacuje da li je prestupna(ako je deljiva sa 400 ili sa 4 a ne sa 100)
# godina = int(input("Unesti godinu: "))
# if godina % 400 == 0 or (godina % 4 == 0 and godina % 100 != 0):
#     print(f"Godina {godina}. je prestupna")
# else:
#     print(f"Godina {godina}. nije prestupna")
#?napisati program koji odredjuje ostatak pri dlejenju dva broja bez operatora / // % a>= 0 i b>0
# a = int(input("Unesi prvi broj a: "))
# b = int(input("Unesi prvi broj b: "))
# ostatak = a
# while ostatak >= b:
#     ostatak -=b
# print("Ostatak:", ostatak)
#?Napisati program koja trazi nzd
# broj1 = int(input("Unesi prvi broj: "))
# broj2 = int(input("Unesi drugi broj: "))
# nzd = 1
# for i in range(1, min(broj1,broj2)+1):
#     if broj1 % i == 0 and broj2 % i ==0:
#         nzd = i
# print("NZD:", nzd)
#?Napisati program koji nad unetim nizom A izvrsava K desnih rotacija(jedna desna rotacija je kad poslednji stavljamo na prvo mesto)
# niz = [1, 2, 3, 4, 5]
# #[4, 5, 1, 2, 3]
# k = 2
# niz = niz[-k:] + niz[:-k]
# print(niz)
#?SPOJLER(utakmice)
# a, b = map(int, input().split())
# x, y = map(int, input().split())
# if a != x and b != y:
#     print("?")
# elif a != x:
#     print("prvi")
# elif b != y:
#     print("Drugi")
# else:
#     print("Nijedan")
#?SKUPOVIIIIII (ovo nece biti na kolokvijumu)
# skup = {1, 2 ,3 }
# niz = [1, 2, 3]
# povorka = (1, 2, 3)
# skup2={4, 5, 6}
# # for i in skup:
# #     print(i)

# # print(*skup)

# print(skup | skup2)
# print(skup.union(skup2))

# print(skup.intersection(skup2))
# print(skup & skup2)

# print(skup - skup2)
            
# print(skup ^ skup2)

# skup.add(9)
# print(skup)
# skup.remove(2)
# print(skup)
        



# skup1=set([1,2,3,4,5,6,7,8,9])
# print(skup1)

# skup2={1,1, "krokodil",(1,2,3),53}
# print(skup2)

# skup3=set("velikarec")
# print(skup3)
#*Set koristimo kad od stringa ili tuple (niz ne moze biti u skupu kao celina) ili drugog objekta pravimo skup

#?Napisati funkciju koja za unetu nisku vraca karaktere koji se ponavljaju 
# def karakteri(niska):
#     rezultat = set()
#     skup=set(niska)
#     for karakter in skup:
#         if niska.count(karakter) > 1:
#             rezultat.add(karakter)
#     return rezultat
# niska = "krokodil"
# print(karakteri(niska))

#?Sortiranje nizova

# niz = ["rec","lazar", "a"]
# # print(sorted(niz))
# # print(sorted(niz,key=len))
# print(sorted(niz,key=len,reverse=True))

# # niz.sort(key=len,reverse=True)
# print(niz)

#?napisati funkciju koja za uneti niz vraca broj pojavljivanja maksimalnog clana

# niz = list(map(int, input("Unesi niz").split()))
# print(niz.count(max(niz)))











#?PRVA NEDELJA VEZBI
#!
# niz = list(map(int, input("Unesi niz brojeva:").split()))
# minimalni = 0
# for i in range (1, len(niz)):
#     if niz[i] < niz[minimalni]:
#         minimalni = i
# print(minimalni)
#!1
# from math import pi 
# step = int(input("Unesi velicinu ugla: "))
# rad = step*pi/180
# print(rad)
#!3
# from math import pi
# def radijani(ugao):
#     return round(ugao*pi/180, 3) #* round(sta zelis da zaokruzis, broj decimala na koji zelis da zaokruzis)

# print(radijani(180))
#!4
# def vreme(minuti):
#     vremes = minuti//60
#     vremem = minuti%60
#     vreme = vremes + vremem
#     return vremes, vremem
# minuti = int(input("Unesi minute:"))
# vremes, vremem = vreme(minuti)
# print(f"Ukupno ima {vremes} sati i {vremem} minuta")
#!5
# from math import sqrt,pi
# def obim_kruga(povrsina):
#     return sqrt(povrsina/pi)*2*pi
# povrsina = int(input("unesi povrsinu kruga: "))
# print(obim_kruga(povrsina))
#!6
# from math import sqrt
# def rastojanje(x1,x2,y1,y2):
#     return sqrt((x1-x2)**2+(y1-y2)**2)
# x1,x2,y1,y2 = map(int, input("Unesi redom kordinate x1,x2,y1,y2: ").split())
# print(rastojanje(x1,x2,y1,y2))
#!7 trougao nista spec 
#!8 zbir cifara cetvorocifrenog broja 1234
# def zbir(broj):
#     h = broj // 1000
#     s = (broj % 1000)//100
#     d = (broj % 100)//10
#     j = broj % 10
#     return h+s+d+j
# broj = int(input("unesi broj:"))
# print(zbir(broj))
#!9 1234
# def aritmeticka_sredina_cifara_4cbroja(broj):
#     j = broj%10
#     d = (broj//10)%10
#     s = (broj//100)%10
#     h = (broj//1000)%10
#     return (j+d+s+h)/4
# broj = int(input("unesi broj:"))
# print(aritmeticka_sredina_cifara_4cbroja(broj))
#!10
# from math import sqrt
# def geometrijska_sredina(broj):
#     j = broj%10
#     d = (broj//10)%10
#     s = (broj//100)%10
#     h = (broj//1000)%10
#     return round(sqrt(h*s*d*j), 2)
# broj = int(input("unesi broj:"))
# print(geometrijska_sredina(broj))
#?DRUGA NEDELJA VEZBI
#! 1 
# def zbir_cifara(broj):
#     j = int(broj[-1])
#     d = int(broj[-2])
#     s = int(broj[-3])
#     h = int(broj[-4])
#     return j+d+s+h
# broj = (input("unesi broj:").strip())
# print(zbir_cifara(broj))
#! 2 Написати функцију који враћа унети број, али са избаченом цифром стотина.
# def izbacivanjestotke(broj):
#     s = str(broj)
#     return int(s[:-3]+s[-2:])
# broj = int(input("unesi broj:"))
# print(izbacivanjestotke(broj))
#!3 Написати програм који на стандардни излаз исписује број који се добија када се обрне редослед последње 4 цифре броја n.
# def obrtanjecifara(broj):
#     prvacifra = broj[-1]
#     drugacifra = broj[-2]
#     trecacifra = broj[-3]
#     cetvrtacifra = broj[-4]
#     novibroj = broj[:-4] + prvacifra + drugacifra + trecacifra + cetvrtacifra
#     return novibroj
# broj = input("unesi broj: ")
# print(obrtanjecifara(broj))
#!4  Написати функцију која за унете дужине страница троугла проверава да ли такав троугао постоји
# a,b,c = map(int, (input("Unesi stranice a, b i c: ").split()))
# if a+b>c and b+c>a and c+a>b:
#     print("Takav trougao postoji")
# else:
#     print("Takav trougao ne postoji")
#!5 Написати функцију која обавештава корисника о томе да ли је унети број паран или непаран.
# def parnost(broj):
#     if broj % 2 == 0:
#         print("broj je paran")
#     else:
#         print("broj je neparan")

# broj = int(input("unesi broj: "))
# parnost(broj)
#!6 Написати функцију која за за унето x проверава дељивост са 3.
# def deljivost3(broj):
#     if broj % 3 == 0:
#         print("broj JE deljiv sa 3")
#     else:
#         print("broj NIJE deljiv sa 3")

# broj = int(input("unesi broj: "))
# deljivost3(broj)
#!7  Написати функцију која за за унети број проверава дељивост са 2 и са 3.
# def deljivost():
#     broj = int(input("unesi broj: "))
#     if broj % 2 == 0 and broj % 3 == 0:
#         print("broj JE deljiv i sa 2 i sa 3")
#     elif broj % 2 == 0 and broj % 3 != 0:
#         print("broj je deljiv sa 2 ali nije sa  3")
#     elif broj % 2 != 0 and broj % 3 != 0:
#         print("broj NIJE deljiv ni sa 2 ni sa 3")
#     elif broj % 2 != 0 and broj % 3 == 0:
#         print("broj nije deljiv sa 2 ali je deljiv sa 3")
# deljivost()
#!8Написати програм који за унете целе бројеве n, m, и k израчунава насумичан број z из интервала [n,m] а који је дељив са k.
# import random
# m = int(input("unesi broj m: "))
# k = int(input("unesi broj k: "))
# n = int(input("unesi broj n: "))
# lista = []
# for i in range(n,m+1):
#     if i % k == 0:
#         lista.append(i)
# z = random.choice(lista)
# print(z)
#!9 Написати програм који за унети целобројни број враћа збир његових цифара, користити while петљу.
#!????????????????????????????????????????????????????????????????????????????????????????????
# broj = int(input("unesi broj: "))
# i = 0
# while broj>0:
#     i += broj%10
#     broj = broj//10
# print(i)
#!10 Написати програм који за унету ниску враћа ниску уназад.
# niska = input("Unesi nisku: ")
# novaniska = niska[::-1]
# print(novaniska)
#!11 Написати функцију која проверава да ли је унета ниска палиндром.
# niska = input("Unesi nisku: ")
# niska2 = niska[::-1]
# if niska2 == niska:
#     print("Niska jeste palindrom")
# else: 
#     print("Niska nije palindrom")
#!12Написати функцију која реч “тачно” преводи у објекат True, реч “нетачно” у објекат False, док за сваки други унос обавештава корисника да такав унос није валидан.
# rec = input("Unesi rec: ")
# if rec == "Tacno":
#     rec = True
# elif rec == "Netacno":
#     rec = False
# else:
#     print("Unesite zeljeno tacno ili netacno")
#!13 Написати програм који исписује оцену на основу освојених поена
# poeni = int(input("Unesi broj poena: "))
# if poeni > 91:
#     print("Ocena 10")
# elif poeni > 81:
#     print("Ocena 9")
# elif poeni > 71:
#     print("Ocena 8")
# elif poeni > 61:
#     print("Ocena 7")
# elif poeni > 51:
#     print("Ocena 6")
# else:
#     print("Kolega pali ste")
#!14 Написати функцију која израчунава квадрат задатог целог броjа понављањем сабирања. 
#! ????????????????????????????????????????????????????????????????????????????????????//
# broj = int(input("unesi broj: ")) 
# brojponavaljanja = abs(broj)
# rezultat = 0
# for i in range(brojponavaljanja ):
#     rezultat += brojponavaljanja 
# print(rezultat)
#!15 Написати програм који рачуна факторијел унетог броја. 
# proizvod = 1
# broj = int(input("unesi broj: ")) 
# for i in range(1,broj+1):
#     proizvod *= i

# print(proizvod)
#!16 Написати функцију која одређује најмању цифру која се користи при записивању произвољног целог броја, учитаног са стандардног улаза.
# broj = input("unesi broj: ") 
# minimum = int(broj[0])
# for cifra in broj:
#     if int(broj[cifra]) < minimum:
#         minimum = broj[cifra]
# print(minimum)
#?3 NEDELJA
#!1 Написати функцију која, за унети низ, враћа суму парних цифара у низу.
# niz = list(map(int, input("Unesi niz: ").split()))
# zbir = 0
# for clan in niz:
#     if clan % 2 == 0:
#         zbir += clan
#         continue
# print(zbir)
#!2 Написати функцију која, за унети низ, враћа низ парних цифара.
# niz = list(map(int, input("Unesi niz: ").split()))
# parniniz = []
# for clan in niz:
#     if clan % 2 == 0:
#         parniniz.append(clan)
#         continue
# print(parniniz)
#!3 Написати функцију која, за унети низ, враћа члан низа са највећом вредношћу.
# niz = list(map(int, input("Unesi niz: ").split()))
# maxniza = niz[0]
# for clan in niz:
#     if clan > maxniza:
#         maxniza = clan
# print(maxniza)
#!4 Написати функцију која, за унети низ, враћа члан низа са најмањом вредношћу.
# niz = list(map(int, input("Unesi niz: ").split()))
# minniza = niz[0]
# for clan in niz:
#     if clan < minniza:
#         minniza = clan
# print(minniza)
#!5 Написати функцију која, за унети број н, враћа збир свих природних бројева од 1 до н.
# def zbir(broj):
#     suma = 0
#     for i in range(1,broj+1):
#         suma += i 
#     return suma
# broj = int(input("Unesi broj: "))
# print(zbir(broj))
#!6 Написати функцију која, за унети број н, враћа факторијел броја н.
# def faktorijal(broj):
#     proizvod = 1
#     for i in range(1,broj+1):
#         proizvod = proizvod*i
#     return proizvod
# broj = int(input("Unesi broj: "))
# print(faktorijal(broj))
#!7 Написати функцију којом се проверава да ли је дати природан број k дељив свим природним бројевима од 1 до n.
#! ??????????????????????????????????????????????????????????
# def provera(brojk,brojn):
#     for i in range(2,brojn+1):
#         if brojk % i != 0:
#             return False
#     return True

# brojk = int(input("Unesi broj k: "))
# brojn = int(input("Unesi broj n: "))
# print(provera(brojk,brojn))
#!8 Написати функцију која, за унету реч, враћа број сугласника написаних великим словом.
# samoglasnici = ["A","E","I","O","U"]
# trazeni = []
# rec = input("Unesi rec: ")
# for slovo in rec:
#     if slovo.isupper() and slovo not in samoglasnici:
#         trazeni.append(slovo)
#         continue
# print(trazeni)
#!9 Написати функцију која исписује најмањи заједнички садржалац два броја.
# def nzs(x,y):
#     for i in range(max(x,y), x*y+1):
#         if i%x == 0 and i%y == 0:
#             print(i)
#             break
# x = int(input("unesi broj x: "))
# y = int(input("unesi broj y: "))
# nzs(x,y)
#?CETVRTA NEDELJA
#!1 Написати функцију која, за унети низ, враћа индекс на којем је минимални члан.
# def minclan(niz):
#     indeks = 0
#     for i in range(1, len(niz)):
#         if niz[i] < niz[indeks]:
#             indeks = i
#     return indeks
# niz = list(map(int, input("Unesi niz: ").split()))
# print(minclan(niz))
#!2 Написати функцију која, за унети низ, враћа индекс на којем је максимални члан.
# def maksindeks(niz):
#     indeks = 0
#     for clan in range(1, len(niz)):
#         if niz[clan] < niz[indeks]:
#             indeks = clan
#     return clan

# niz = list(map(int, input("Unesi niz: ").split()))
# print(maksindeks(niz))
#!3 Написати функцију која враћа број из низа који је најближи броју x.
#! ????????????????????????????????????????????????????
# def najblizi(niz, x):
#     najblizi = niz[0]
#     for clan in niz:
#         if abs(clan-x) < abs(najblizi-x):
#             najblizi = clan
#     return najblizi
# niz = list(map(int, input("Unesi niz: ").split()))
# print(najblizi(niz))
#!4 palindorom
#! ????????????????????????????????????
# def palindrom(rec):
#     duzina = len(rec)
#     for slovo in range(rec//2):
#         if rec[slovo] != rec[duzina-1-slovo]:
#             return False
#     return True
#!5 Написати програм који за једно учитано слово исписује његов велики или мали пандан, у зависности од тога да ли је унето слово велико или мало.
# slovo = input("Unesi slovo: ")
# if slovo.isupper():
#     print(slovo.lower())
# elif slovo.islower():
#     print(slovo.upper())
#!6Написати програм коjи, за унету годину, проверава да ли jе преступна. Годину сматрамо преступном уколико jе дељива са 400, или jе дељива са 4, а ниjе дељива са 100.
# godina = int(input("Unesi godinu: "))
# if godina % 400 == 0 or godina % 4 == 0 and godina % 100 != 0:
#     print("godina JE prestupna")
# else:
#     print("godina NIJE prestuoppna")
#!7Написати програм који одређује остатак при дељењу броја А бројем Б без коришћења оператора /, // и %.
#! ???????????????????? 
# a = int(input("unesi broj a: "))
# b = int(input("unesi broj b: "))
# while a-b >=0:
#     a -= b
# print(a)
#!8Написати функцију која проналази највећи заједнички делилац два цела броја.
# a = int(input("unesi broj a: "))
# b = int(input("unesi broj b: "))
# rezultat = 1
# for i in range(1, min(abs(a),abs(b))+1):
#     if a%i ==0 and b%i == 0:
#         rezultat = i
# print(rezultat)
#!9 Написати програм коjи над унетим низом A извршава K десних ротациjа.
# niz = list(map(int,input("unesi niz: ").split()))
# k = int(input("Unesi k: "))
# noviniz = niz[-k:] + niz[:-k]
# print(noviniz)

#?nejasni zadaci
#!7 Написати функцију којом се проверава да ли је дати природан број k дељив свим природним бројевима од 1 до n.
# k = int(input("Unesi broj k: "))
# n = int(input("Unesi broj n: "))
# for i in range(1,n+1):
#     if k%i != 0:
#         print("NIJE deljiv svim brojevima")
#         break
# else:
#     print("JESTE deljiv svim brojevima")

#!4 Написати функцију која, за унети стринг с, проверава да ли је стринг палиндром.
# def palindrom(rec):
#     duzina = len(rec)
#     for slovo in range(duzina//2):
#         if rec[slovo] != rec[duzina-1-slovo]:
#             return False
#     return True
# rec = input("Unesi rec: ")
# print(palindrom(rec))
#!3 Написати функцију која враћа број из низа који је најближи броју x.
# def najblizi(x,niz):
#     najblizi = niz[0]
#     for broj in niz:
#         if abs(broj-x) < abs(najblizi-x):
#             najblizi = broj
#     return(najblizi)
# x = int(input("Unesi broj x: "))
# niz = list(map(int, input("Unesi niz: ").split()))
# print(najblizi(x,niz))
#!14 Написати функцију која израчунава квадрат задатог целог броjа понављањем сабирања. 
# def kvadrat(broj):
#     broj_ponavaljanja = broj
#     novibroj = 0
#     for i in range(broj_ponavaljanja):
#         novibroj +=broj
#     return novibroj
# broj = int(input("Unesi broj: "))
# print(kvadrat(broj))
#!9 Написати програм који за унети целобројни број враћа збир његових цифара, користити while петљу.
# broj = input("Unesi broj: ")
# suma = 0
# i = 0
# n = broj[0+i]
# while i < len(broj):
#     suma += int(broj[0+i])
#     i +=1
# print(suma)

#drugi nacin

# broj = int(input("Unesi broj: "))
# i=0 
# while broj > 0:
#     i += broj%10
#     broj = broj//10
# print(i)

#*WHILE PETLJJA
# a = int(input("Unesi broj a: "))
# b = int(input("unesi broj b: "))
# kolicnik = 0
# while a>=b:
#     a -=b
#     kolicnik += 1
# print(f"kolicnik je {kolicnik},a ostatak je {a}")
#*while 2. maks cifra broja
# broj = int(input("Unesi ceo broj: "))
# maks = 0
# while broj > 0:
#     cifra = broj % 10
#     broj = broj // 10
#     if cifra > maks:
#         maks = cifra
# print(maks)
#*NZD I NZS 
# def nzd(x,y):
#     najveci = 1
#     for i in range(1, min(x,y)+1):
#         if x%i == 0 and y%i ==0 and i > najveci:
#             najveci = i
#     return najveci

# x = int(input("Unesi ceo broj: "))
# y = int(input("Unesi ceo broj: "))
# print(nzd(x,y))

# def nzs(x,y):
#     for i in range(max(x,y),x*y+1):
#         if i%x==0 and i%y==0:
#             return i
# x = int(input("Unesi ceo broj: "))
# y = int(input("Unesi ceo broj: "))
# print(nzs(x,y))
# #*Da li niska ima cifru u sebi
# cifre = ["1","2","3","4","5","6","7","8","9","0"]
# rec = input("unesi rec: ")
# for slovo in rec:
#     if slovo in cifre:
#         print("rec IMA cifru u sebi")
#         break
# else:
#     print("rec NEMA cifru u sebi")
#? Napisati funkciju koja za uneti broj n vraca zbir svih prirotdnih brojeva od 1  do n

# broj = int(input("Unesi broj: "))
# suma = 0
# i = 1
# while i <= broj:
#     suma += i
#     i += 1
# print(suma)
#*Prestupna godina (ako je deljiva sa 400 ili sa 4 a ne sa 100)
# godina = int(input("Unesi godinu: "))
# if godina % 400 == 0 or godina % 4 == 0 and godina % 100 != 0:
#     print("Godina je prestupna")
# else:
#     print("godina nije prestupna")
#*NZD NZS
# def nzd(x,y):
#     najveci = 1
#     for i in range(min(x,y),x*y+1):
#         if x%i ==0 and y%i==0 and i>najveci:
#             najveci = i
#     return najveci
# x = int(input("unesi broj x: "))
# y = int(input("unesi broj y: "))
# print(nzd(x,y))
#*DESNE ROTACIJE
# niz = [1,2,3,4,5] 
# k = int(input("unesi k:"))
# noviniz = niz[-k:] + niz[:-k]
# print(noviniz)





#?Napisati program koji nad unetim nizom A izvrsava K desnih rotacija(jedna desna rotacija je kad poslednji stavljamo na prvo mesto)
# niz = [1, 2, 3, 4, 5]
# #[4, 5, 1, 2, 3]
# k = 2
# niz = niz[-k:] + niz[:-k]
# print(niz)
#*faktorijal preko while
# broj = int(input("Unesi broj: "))
# faktorijal = 1
# while broj>0:
#     faktorijal *= broj
#     broj -= 1
# print(faktorijal)
#*najmanji inedks

#!7Написати програм који одређује остатак при дељењу броја А бројем Б без коришћења оператора /, // и %.

#!Написати функцију која одређује најмању цифру која се користи при записивању произвољног целог броја, учитаног са стандардног улаза.


#?Parking(unesti broj minuta,prvih 15min free,prvi sat je 100 din svaki naredni je 60din,ako preko 5 sati budes popust 20%)
# m = int(input("Unesi broj minuta: "))
# sati = m//60
# zapoceti = m%60
# cena = (sati-1)*60+100
# if m%60 != 0:
#    cena += 60
# if sati >= 5 and zapoceti != 0:
#    cena = cena *0.8
# if zapoceti <= 15 and zapoceti != 0 and sati == 0:
#    cena = 0
# print(cena)

#?laza skuplja za komp s je cena kompa,treba uneti svaki dan koliko je stedeo dok nije skupio za komp preko while petlje, i koliko mu je ostalo nakon sto je kupio komp
# s=int(input("Unesi cenu: "))
# sakupljeno = 0
# broj_dana = 0
# while sakupljeno < s:
#    dnevni_iznos = int(input("Unesi koliko si danas skupio: "))
#    sakupljeno += dnevni_iznos
#    broj_dana += 1
# print(sakupljeno)
# print(broj_dana)

#?imamo merenja, pogresna merenja su obelezena sa -999, u funkicju se ubacuje niz merenja A, i nenegativan broj D, treba se izbaciti sve greske
#? i naci aritmeticka sredina samo validnih merenja, zatim ispisati broj merenja cija razlika od te arimeticke sredine nije veca od broja D
# def funckija (a,d):
#     niz1 = []
#     niz_vraceni = []
#     asredina = 0
#     zbir = 0
#     broj = 0
#     for i in a:
#         if i != -999:
#             niz1.append(i)
#     for i in niz1:
#         zbir += i
#         broj += 1
#         asredina = zbir // broj
#     for i in niz1:
#         if i - asredina <= d:
#             niz_vraceni.append(i)   
#     return len(niz_vraceni)

# a = list(map(int, input("Unesi niz: ").split()))
# d = abs(int(input("Unesi broj d:")))
# print(funckija(a,d))




#?3 zadatak
# def nov(s):
#     s1 = s[0]
#     s2 = s1
#     for i in range(1, len(s)):
#         if s[i]!=s1:
#             s1 = s[i]
#             s2 += s1
#     return(s2)
# s = input()
# print(nov(s))

# def funkcija(s):
#     for i in s:
#         if s[i] == s[i+1]:
#             s[i+1].remove
#     return s
# s = input()
# print(funkcija(s))

#?cetvrti zadatak

#osnovni korak , rekurzivni korak sta je 
#sta je stack
#sorted i sort razlika??
#!REKURIZVNE FUNKCIJE
# def faktorijal_iterativno(n):
#     rezultat = 1
#     while n > 1:
#         rezultat *= n
#         n -= 1
#     return rezultat

#ovo je iterativno, sad radimo rekuzivno #*klupko se odmotava

# def faktorijal_rekurizvino(n):
#     if n <= 1:
#         return 1
#     return n*faktorijal_rekurizvino(n-1)
# print(faktorijal_rekurizvino(5))
#?6. NEDELJA
#?Napisati funkuciju koja vraca zbir prvih n brojeva, trazi se rekurizvno resenje
# def zbir(n):
#     if n == 1:
#         return 1
#     return n+zbir(n-1)
# print(zbir(5))
#?Napisati funkicju koja ne koristi petlje, a vraca zbir cifara unetog proizvoljnog celog broja
# def zbircifara(n):
#     if n < 10:
#         return n
#     return (n % 10)+zbircifara(n//10)
# print(zbircifara(521))
#?17.12.2026 vezbe(polomljeno koleno)
#? 3 zadatak 6. nedelja, napisati funkciju koja vrsi izracunavanje proizvoda dva broja ponavljanjem sabiranja
#*OVO JE ITERATIVNI NACIN
# def iterativni_proizvod(a,b):
#     proizvod = 0
#     while b>0:
#         proizvod += a
#         b -= 1
#     return proizvod
# a = int(input("Unesi broj a: "))
# b = int(input("Unesi broj b: "))
# print(iterativni_proizvod(a,b))
#*OVO JE REKURZIVNI NACIN
# def rekurzivni_proizvod(a,b):
#     if a<b:
#         return rekurzivni_proizvod(b,a)
#     if b == 1:
#         return a
#     return a + rekurzivni_proizvod(a,b-1)
# print(rekurzivni_proizvod(5,5))
#?5. napisati funkciju koja vraca n-ti clan fibonacijevog niza. Svaki clan fibonacijevog niza se dobija kao zbir prethodna dva njegova clana, pocetni clanovi su 0 i 1 
#*ITERATIVNI NACIN
# def fibonaci_iterativni(n):
#     prethodna, trenutna = 0, 1
#     if n == 1:
#         return prethodna
#     elif n == 2:
#         return trenutna
#     else:
#         i = 2
#         while i < n:
#             prethodna,trenutna = trenutna, prethodna+trenutna
#             i += 1
#         return trenutna
# print(fibonaci_iterativni(6))
#*REKURIZVNI NACIN
# def fibonaci_rekurzivno(n):
#     if n == 1:
#         return 0
#     if n == 2:
#         return 1
#     return fibonaci_rekurzivno(n-1) + fibonaci_rekurzivno(n-2)
# print(fibonaci_rekurzivno(5))
#?6. Napisati funkciju koja ceo broj preovdi iz dekadnog u binarni sistem, traze se i rekurzivno i iterativno resenje
#*iterativno
# def dek_bin(broj):
#     rezultat = ""
#     while broj > 0:
#         ostatak = broj % 2
#         rezultat += str(ostatak)
#         broj //= 2
#     return rezultat[::-1]
# print(dek_bin(21))
#*rekurzivno 
#! ??????????? OBJASNI OVO 
# def dek_bin_rekurzivno(n):
#     if n == 0 or n == 1:
#         return n
#     return int(str(dek_bin_rekurzivno(n//2)) + str(n % 2))
# print(dek_bin_rekurzivno(8))
#?7. Napisati funkciju koja za uneti ceo broj racuna sledeci potkoreni izraz. (za uneti broj 5 ide koren(5+koren4(koren3(koren2...))))
#*ITERATIVNI NACIN
# from math import sqrt
# def koren(n):
#     brojac = 0
#     rezultat = 0
#     while brojac < n:
#         brojac += 1
#         rezultat = sqrt(rezultat + brojac)
#     return rezultat
# print(koren(5))
#*REKURZIVNI NACIN
from math import sqrt
# def rek_koren(n):
#     if n == 1:
#         return 1
#     return sqrt(n + rek_koren(n-1))
# print(rek_koren(5))
#?9.Napisati funkciju koja vraca vrednost iz odredjenje vrste i kolone takozvanog paskalovog trougla. Svaki broj unutar p. trougla predstavlja zbir dva broja...
def paskal(red,kolona):
    if kolona == 1 or kolona == red:
        return 1
    return paskal(red-1,kolona-1 )+ paskal(red-1,kolona)
print(paskal(15,21))#testovanje za github i push #testiranje opet novog komita i gresaka sto se tice gita#poslednje testiranje