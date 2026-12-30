#!/usr/bin/env python
# coding: utf-8

# In[114]:


F.<g> = GF(2**8)
PF = PolynomialRing(F,'x');
x = PF.gen()


# In[115]:


F._cache.repr = 0


# In[118]:


from collections import Counter


# In[120]:


fonctions=open("liste_fonctions.txt","r")


# In[121]:


fct_liste=fonctions.readlines()


# In[122]:


liste_fct=[]
for f in [f.strip() for f in fct_liste]:
    liste_fct.append(sage_eval( f,locals={'x':x,'g':g}))


# In[123]:


liste_fct


# In[84]:


def cardinal_spectre(f_liste,F):
    #lister tous les couples à tester dans F
    #f_liste est une liste de fonction 
    couples=[]
    c=[]
    for i in F:
        for j in F:
            couples.append((i,j))
    table=[i for i in F] #table des éléments de F
    for f in f_liste:     
        table_image=[]#table d'image
        for i in range(len(table)):
            table_image.append(f(table[i]))                   
    #créer un dictionnaire dont les clés sont les valeurs dans F:
        dic=dict()
        for i in F:
            dic[i]=[]
    #pour un couple dans couples, tester si la valeur de 2nd dérivée correspond à une clé de dictionnaire
        for item in couples:
            a_index=table.index(item[0])
            b_index=table.index(item[1])
            ab_index=table.index(item[0]+item[1])
            deriv_2=table_image[0]+table_image[a_index]+table_image[b_index]+table_image[ab_index]
            dic[deriv_2].append(item)
        cardinal=[]
        for i in dic:
            cardinal.append(len(dic[i]))
        c.append(cardinal)
    return c


# In[85]:


#enregister les resultats
l=cardinal_spectre(liste_fct,F)


# In[124]:


#l'occurence de chaque sous-liste
frequency_counter = Counter(tuple(sublist) for sublist in l)
# imprimer chaque sous-liste et son occurence
for sublist, frequency in frequency_counter.items():
    print(f"The sublist {list(sublist)} appears {frequency} times.")


# In[125]:


#mettre les spectres sous forme tableau
frequency_dict = {}

for sublist in l:

    sublist_counter = Counter(sublist)

    key = tuple(sorted(sublist_counter.items()))

    if key in frequency_dict:
        frequency_dict[key].append(sublist)
    else:
        frequency_dict[key] = [sublist]

for key, sublists in frequency_dict.items():
    frequency = len(sublists)
    print(f"Class {key}: {frequency} times")


# In[89]:


#nombre total de classe 
num_classes = len(frequency_dict)
print(f"Nombre total de classes: {num_classes}")


# In[113]:


#lien avec les fonctions APN
frequency_dict = {}
for index, sublist in enumerate(l):
    sublist_counter = Counter(sublist)
    key = tuple(sorted(sublist_counter.items()))
    if key in frequency_dict:
        frequency_dict[key].append(index)
    else:
        frequency_dict[key] = [index]
#filterer
filtered_dict = {key: sublists for key, sublists in frequency_dict.items() if len(sublists) == 19}
# afficher
for key, indices in filtered_dict.items():
    frequency = len(indices)
    lf=[]
    for i in indices:
        lf.append(liste_fct[i])
    print(f"Spectre{key}: {frequency} fois, fonctions dans cette classe: {lf}")


# In[112]:


for i in range(1,20):
    filtered_dict = {key: sublists for key, sublists in frequency_dict.items() if len(sublists) ==i}
    print("nombre de fonctions dans le spectre:",i)
    cpt=0

    for key, indices in filtered_dict.items():
        frequency = len(indices)
        lf=[]
        cpt+=1
        for i in indices:
            
            lf.append(liste_fct[i])
    print(cpt)
        #print(f"Spectre{key}: {frequency} fonctions dans cette classe. Fonctions: {lf}")


# In[ ]:





# In[ ]:





# In[ ]:





# In[119]:


fonctions.close()


# In[ ]:





# In[ ]:




