
username_corretto = 'giuseppegeslomino'
password_corretta = 'gelso_1234'

user = input('Inserisci Username ')
pass_ = input('Inserisci la password ')

if user == username_corretto and pass_ == password_corretta:
    print('Login Riuscito')
elif user != username_corretto:
    print('Username Errato!')
elif pass_ != password_corretta:
    print('Password Errata!')

# conta_lavorativi = 0
# lista_giorni = ['lunedi','martedi','mercoledi','giovedi','venerdi','sabato','domenica']

# for giorno in lista_giorni:
#     if giorno == 'lunedi' or giorno == 'martedi' or giorno == 'mercoledi' or giorno == 'giovedi' or giorno == 'venerdi':
#         conta_lavorativi += 1
# print(conta_lavorativi)
        
# conta_lavorativi = 0

# for giorno in lista_giorni:
#     if giorno in lista_giorni:
#         if giorno != 'sabato' and giorno != 'domenica': conta_lavorativi += 1
# print(conta_lavorativi)

