from math import comb
import random as rd
import matplotlib.pyplot as plt

# Question 1

# n : nombre de votants
# m : nombre de candidats
# p : n sous-listes de taille m


# d : indique (approximativement) la proportion de 0 ou 1 qui vont être inversé dans les votes du p : si d=0, aucun bit n'est inversé et si d=1, tous les bits sont inversés
# Fonction qui ajoute du bruit dans les votes de sorte à ce que les votes ne soient pas tous exactement identiques mais appartiennent toujours au même bloc
def bruit(vote,d):
    voteN = []
    for v in vote:
        if rd.random() < d:
            voteN.append(1-v)
        else:
            voteN.append(v)
    return voteN




# Fonction qui génère aléatoirement un p de votes par approbation
# pol : détermine la polarisation du p, si pol=1 le p est très polarisé, si pol=0 le p est peu polarisé
def profilAleaA(n,m,pol,d=0.2):

    d=min(d,0.2) # Cela nous permet de garantir que d n'est pas trop grand et ne modifie pas complètement la structure des blocs

    a = [rd.randint(0,1) for i in range(m)]
    abar = [ (1-x) for x in a]
    p = []

    len_bloc_a = int((pol*n)/2)
    len_bloc_abar = n - len_bloc_a

    for i in range(len_bloc_a):
        p.append(bruit(a,d))
    for j in range(len_bloc_abar):
        p.append(bruit(abar,d))

    rd.shuffle(p)

    return p

# Question 2

# Bruit pour un vote par ordre total (permutation) de sorte à ce que les votes ne soient pas tous exactement identiques mais appartiennent toujours au même bloc
#d : intensité du bruit, interprétée ici comme la probabilité d'effectuer un échange entre deux positions adjacentes
def bruitL(vote,d):
    voteN=vote[:]
    for i in range(len(voteN)-1):
        if rd.random()<d:
            voteN[i],voteN[i+1]=voteN[i+1],voteN[i]
    return voteN


# Fonction qui génère aléatoirement un p de votes par ordres totaux
def profilAleaL(n,m,pol,d=0.2):
    d = min(d, 0.2)  # borne pour garder une structure à deux blocs

    # Ordre de référence : permutation de 0 à m-1
    ordre = list(range(m))
    rd.shuffle(ordre)

    # Ordre opposé
    ordreBar = ordre[::-1]

    p = []

    len_bloc_ordre = int((pol*n)/2)
    len_bloc_ordreBar = n-len_bloc_ordre

    for _ in range(len_bloc_ordre):
        p.append(bruitL(ordre, d))

    for _ in range(len_bloc_ordreBar):
        p.append(bruitL(ordreBar, d))

    rd.shuffle(p)

    return p

# Question 3

# Fonction intermédiaire qui compte le nombre de votantes qui préfèrent le candidat k au candidat l pour des votes par approbation
def nbVotantA(p,k,l):
    if (p==[] or ([] in p)): # à part cela on considère p valide avec que des 0 ou 1
        print("Erreur : p invalide")
        return 0
    m=len(p[0])
    if k < 0 or k >= m or l < 0 or l >= m:
        print("Erreur : candidat inexistant")
        return 0
    n=0
    for vote in p:
        if (vote[k]==1 and vote[l]==0):
            n+=1
    return n

# Fonction intermédiaire qui compte le nombre de votantes qui préfèrent le candidat k au candidat l pour des votes par ordres totaux
def nbVotantL(p,k,l):
    if (p==[] or ([] in p)):
        print("Erreur : p invalide")
        return 0
    m=len(p[0])
    if k < 0 or k >= m or l < 0 or l >= m:
        print("Erreur : candidat inexistant")
        return 0
    n=0
    for vote in p:
        indk = vote.index(k)
        indl = vote.index(l)
        if (indk < indl):
            n+=1
    return n

# Fonction calculant l'ensemble des différences absolues entre le nombre de votantes préférant ck à cl et celles préférant cl à ck pour le p p pour tout (k,l) dans {1,..,m}**2 (votes par approbation)
# Renvoie la matrice D correspondante
def DistA(p):
    # On considère que les candidats sont numérotés de 0 à m-1
    m = len(p[0])
    D = [[ 0 for i in range(m)] for j in range(m)]
    for i in range(m):
        for j in range(i+1,m):
            D[i][j]=abs(nbVotantA(p,i,j) - nbVotantA(p,j,i))
            D[j][i]=D[i][j]
    return D

# Fonction calculant l'ensemble des différences absolues entre le nombre de votantes préférant ck à cl et celles préférant cl à ck pour le p p pour tout (k,l) dans {1,..,m}**2 (votes par ordres totaux)
# Renvoie la matrice D correspondante
def DistL(p):
    # On considère que les candidats sont numérotés de 0 à m-1
    m = len(p[0])
    D = [[ 0 for i in range(m)] for j in range(m)]
    for i in range(m):
        for j in range(i+1,m):
            D[i][j]=abs(nbVotantL(p,i,j) - nbVotantL(p,j,i))
            D[j][i]=D[i][j]
    return D

# Question 5

# Fonction calculant la mesure de polarisation (p avec des votes par approbation)
def mdpA(p):
    # on considère p valide
    mdp = 0
    m = len(p[0])
    n = len(p)
    D=DistA(p)
    for i in range(m):
        for j in range(i+1,m):
            v = (n-D[i][j])/(n*comb(m,2))
            mdp+=v
    return mdp


# Fonction calculant la mesure de polarisation (p avec des votes par ordres totaux)
def mdpL(p):
    # on considère p valide
    mdp = 0
    m = len(p[0])
    n = len(p)
    D=DistL(p)
    for i in range(m):
        for j in range(i+1,m):
            v = (n-D[i][j])/(n*comb(m,2))
            mdp+=v
    return mdp

# Question 6 : évolution mesure de polarisation

# Calcul des moyennes des valeurs de la mesure de polarisation pour obtenir des résultats proches du résultat théorique et des courbes plus précises

def moyenne_mdpA(n,m,pol,d,T=30):
    s = 0.0
    for i in range(T):
        p=profilAleaA(n,m,pol,d)
        s += mdpA(p)
    return s / T

def moyenne_mdpL(n,m,pol,d,T=30):
    s = 0.0
    for i in range(T):
        p=profilAleaL(n, m, pol, d)
        s += mdpL(p)
    return s / T

# Courbe 1 : variation de pol

n = 100
m = 10
d_fixe = 0.05
T = 30

pol_valeurs = [i/20 for i in range(0, 21)]

phiA_r = [moyenne_mdpA(n, m, pol, d_fixe, T) for pol in pol_valeurs]
phiL_r = [moyenne_mdpL(n, m, pol, d_fixe, T) for pol in pol_valeurs]

plt.figure()
plt.plot(pol_valeurs, phiA_r, marker="o")
plt.xlabel("pol (Indice de polarisation)")
plt.ylabel("phi^2(p) (approbations)")
plt.title("Question 6 - Evolution de phi^2(p) en fonction de pol (d fixé)")
plt.grid(True)
plt.show()

plt.figure()
plt.plot(pol_valeurs, phiL_r, marker="o")
plt.xlabel("pol (Indice de polarisation)")
plt.ylabel("phi^2(p) (ordres totaux)")
plt.title("Question 6 - Evolution de phi^2(p) en fonction de pol (d fixé)")
plt.grid(True)
plt.show()

# Courbe 1 : variation de d

pol_fixe = 0.5
d_valeurs = [i/100 for i in range(0, 21, 2)]

phiA_d = [moyenne_mdpA(n, m, pol_fixe, d, T) for d in d_valeurs]
phiL_d = [moyenne_mdpL(n, m, pol_fixe, d, T) for d in d_valeurs]

plt.figure()
plt.plot(d_valeurs, phiA_d, marker="o")
plt.xlabel("d (bruit)")
plt.ylabel("phi^2(p) (approbations)")
plt.title("Question 6 - Evolution de phi^2(p) en fonction de d (pol=0.5)")
plt.grid(True)
plt.show()

plt.figure()
plt.plot(d_valeurs, phiL_d, marker="o")
plt.xlabel("d (bruit)")
plt.ylabel("phi^2(p) (ordres totaux)")
plt.title("Question 6 - Evolution de phi^2(p) en fonction de d (pol=0.5)")
plt.grid(True)
plt.show()


# Question 8

# Fonction qui calcule la distance de Hamming entre deux bulletins a et b
# Elle compte le nombre de positions où a et b diffèrent
def dH(a, b):
    m = len(a)
    distance = 0
    for i in range(m):
        if a[i] != b[i]:
            distance += 1
    return distance


# Fonction intermédiaire qui renvoie le rang de la candidate c dans un vote v
# On ajoute 1 car les rangs vont de 1 à m
def rang(v, c):
    return v.index(c) + 1


# Fonction qui calcule la distance de Spearman entre deux votes par ordres totaux
# Elle correspond à la somme des écarts absolus entre les rangs de chaque candidate
def dS(vk, vl):
    distance = 0
    for c in range(len(vk)):
        distance += abs(rang(vk, c) - rang(vl, c))
    return distance


# Question 12

import numpy as np
from scipy.optimize import linear_sum_assignment


# Fonction qui calcule u1*(p) pour des votes par approbation
# On construit le bulletin consensus en prenant, colonne par colonne,la valeur majoritaire parmi les votantes
# La fonction renvoie à la fois la valeur de u1*(p) et le bulletin consensus obtenu
def u1A(p):
    n = len(p)
    m = len(p[0])
    consensus = []

    for j in range(m):
        nb1 = sum(p[i][j] for i in range(n))  # on compte le nombre de 1 dans la colonne j
        if nb1 >= n/2:
            consensus.append(1)
        else:
            consensus.append(0)

    return sum(dH(consensus, vote) for vote in p), consensus


# Fonction qui calcule u1*(p) pour des votes par ordres totaux
# On construit une matrice de coûts : cout[c][k] est le coût total si on place la candidate c au rang k+1 dans le consensus
# On résout ensuite le problème de couplage parfait de poids minimum dans un graphe biparti grâce à linear_sum_assignment
# La fonction renvoie la valeur de u1*(p) et l'ordre consensus obtenu
def u1L(p):
    n=len(p)
    m=len(p[0])
    cout=np.zeros((m, m), dtype=int)

    for c in range(m):
        for k in range(m):
            s = 0
            for vote in p:
                s += abs((k+1) - rang(vote, c))
            cout[c][k] = s

    ligne_i, col_i =linear_sum_assignment(cout)

    consensus = [0 for i in range(m)]
    for i in range(m):
        candidat = ligne_i[i]
        position = col_i[i]
        consensus[position] = candidat

    sfinal = 0
    for i in range(m):
        sfinal += cout[ligne_i[i]][col_i[i]]

    return sfinal, consensus


# Question 13

# Fonction qui calcule une approximation de u2*(p) pour des votes par approbation en effectuant une seule exécution du procédé de type k-means à 2 centres
def u2A_once(p):
    ind1 = 0
    ind2 = 0
    while ind1 == ind2:
        ind1 = rd.randint(0, len(p)-1)
        ind2 = rd.randint(0, len(p)-1)

    a1 = p[ind1]
    a2 = p[ind2]

    anciencluster = [-1 for i in range(len(p))]
    cluster = [0 for i in range(len(p))]
    s1 = 0
    s2 = 0

    while anciencluster != cluster:
        anciencluster = cluster[:]
        p1 = []
        p2 = []

        for i in range(len(p)):
            if dH(p[i], a1) <= dH(p[i], a2):
                cluster[i] = 1
                p1.append(p[i])
            else:
                cluster[i] = 2
                p2.append(p[i])

        if p1 != []:
            s1, a1 = u1A(p1)
        if p2 != []:
            s2, a2 = u1A(p2)

    return s1 + s2


# Fonction qui calcule une approximation de u2*(p) pour des votes par approbation
# On répète plusieurs fois l'algorithme précédent et on garde la meilleure valeur trouvée
def u2A(p, T=10):
    best = float("inf")
    for i in range(T):
        val = u2A_once(p)
        if val<best:
            best = val
    return best


# Fonction qui calcule une approximation de u2*(p) pour des votes par ordres totaux en effectuant une seule exécution du procédé de type k-means à 2 centres
def u2L_once(p):
    ind1 = 0
    ind2 = 0
    while ind1 == ind2:
        ind1 = rd.randint(0, len(p)-1)
        ind2 = rd.randint(0, len(p)-1)

    a1 = p[ind1]
    a2 = p[ind2]

    anciencluster = [-1 for i in range(len(p))]
    cluster = [0 for i in range(len(p))]
    s1 = 0
    s2 = 0

    while anciencluster != cluster:
        anciencluster = cluster[:]
        p1 = []
        p2 = []

        for i in range(len(p)):
            if dS(p[i], a1) <= dS(p[i], a2):
                cluster[i] = 1
                p1.append(p[i])
            else:
                cluster[i] = 2
                p2.append(p[i])

        if p1 != []:
            s1, a1 = u1L(p1)
        if p2 != []:
            s2, a2 = u1L(p2)

    return s1 + s2


# Fonction qui calcule une approximation de u2*(p) pour des votes par ordres totaux
# On repete plusieurs fois l'algorithme précédent et on garde la meilleure valeur trouvée
def u2L(p, T=10):
    best = float("inf")
    for i in range(T):
        val = u2L_once(p)
        if val < best:
            best = val
    return best


# Question 14

# Fonction qui calcule la mesure de polarisation phi_dH pour un profil de votes par approbation
def phidH(p):
    u1, c1 = u1A(p)
    u2 = u2A(p)
    n = len(p)
    m = len(p[0])
    phidH = (2/(n*m))*(u1-u2)
    return phidH


# Fonction qui calcule la mesure de polarisation phi_dS pour un profil de votes par ordres totaux
def phidS(p):
    u1, c1 = u1L(p)
    u2 = u2L(p)
    n = len(p)
    m = len(p[0])
    phidS = (4/(n*(m**2)))*(u1-u2)
    return phidS


# Question 15 : évolution des mesures de polarisation phi_dH et phi_dS

# Calcul des moyennes des valeurs des mesures pour obtenir des résultats plus stables et des courbes plus précises

def moyenne_phidH(n, m, pol, d, T=30):
    s = 0.0
    for i in range(T):
        p = profilAleaA(n, m, pol, d)
        s += phidH(p)
    return s / T


def moyenne_phidS(n, m, pol, d, T=30):
    s = 0.0
    for i in range(T):
        p = profilAleaL(n, m, pol, d)
        s += phidS(p)
    return s / T


# Courbe 1 : variation de pol

n = 100
m = 10
d_fixe = 0.05
T = 30

pol_valeurs = [i/20 for i in range(0, 21)]

phiH_pol = [moyenne_phidH(n, m, pol, d_fixe, T) for pol in pol_valeurs]
phiS_pol = [moyenne_phidS(n, m, pol, d_fixe, T) for pol in pol_valeurs]

plt.figure()
plt.plot(pol_valeurs, phiH_pol, marker="o")
plt.xlabel("pol (Indice de polarisation)")
plt.ylabel("phi_dH(p) (approbations)")
plt.title("Question 15 - Evolution de phi_dH(p) en fonction de pol (d fixé)")
plt.grid(True)
plt.show()

plt.figure()
plt.plot(pol_valeurs, phiS_pol, marker="o")
plt.xlabel("pol (Indice de polarisation)")
plt.ylabel("phi_dS(p) (ordres totaux)")
plt.title("Question 15 - Evolution de phi_dS(p) en fonction de pol (d fixé)")
plt.grid(True)
plt.show()


# Courbe 2 : variation de d

pol_fixe = 0.5
d_valeurs = [i/100 for i in range(0, 21, 2)]

phiH_d = [moyenne_phidH(n, m, pol_fixe, d, T) for d in d_valeurs]
phiS_d = [moyenne_phidS(n, m, pol_fixe, d, T) for d in d_valeurs]

plt.figure()
plt.plot(d_valeurs, phiH_d, marker="o")
plt.xlabel("d (bruit)")
plt.ylabel("phi_dH(p) (approbations)")
plt.title("Question 15 - Evolution de phi_dH(p) en fonction de d (pol=0.5)")
plt.grid(True)
plt.show()

plt.figure()
plt.plot(d_valeurs, phiS_d, marker="o")
plt.xlabel("d (bruit)")
plt.ylabel("phi_dS(p) (ordres totaux)")
plt.title("Question 15 - Evolution de phi_dS(p) en fonction de d (pol=0.5)")
plt.grid(True)
plt.show()