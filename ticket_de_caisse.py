article = input("veullez saisir un article : ")
quantite = int(input("saisir la quantite : "))
prix=float(input("donner le prix en dh : "))
remise=float(input("donner le remise : "))
total=quantite*prix
montant_remise=total*remise/100
net_payer=total - montant_remise
print(f"Total : {article}")
print(f"Montant de la remise : {montant_remise}")
print(f"Net à payer : {net_payer}")
