def lire_sad(nom_fichier):
    dict={}
    fichier=open(nom_fichier)
    i=1
    for ligne in fichier.readlines():
        ligne=ligne.strip("\n").split(" ")
        efficasite=str(int((ligne[0]))/int((ligne[1])))
        ligne.append(efficasite)
        dict["objet"+str(i)]=ligne
        i+=1
    return dict
        

print(lire_sad("U:\\mtd_aide_decision\\sad\\sad_4.txt"))

def glouton(dictionnaire_param):
    #trier le dictionnaire en fonction de l'efficassité 
    dict_trie={}
    dict_trie= dict(sorted(dictionnaire_param.items(), key=lambda item: float(item[1][2]), reverse=True))

