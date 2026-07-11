import random

CaseBad = ["Army Spec ", "Cold ", "Apple Red ", "Camo-19 ", "Nitro "]
CaseMid = ["Hyper Beast ", "Redline ", "Frontside Misty ", "Water Elemental ", "Mecha Industries "]
CaseGood = ["Fade ", "Lore ", "Asimov ", "Case Hardened ", "Vulcan "]
KnifeSkins = ["Fade ", "Lore ", "Case Hardened ", "Crimson Web ", "Doppler "]

AllGuns = [
    "Glock-18", "USP-S", "P2000", "Dual Berettas", "P250", "Five-SeveN", "Tec-9", "CZ75-Auto", "Desert Eagle", "R8 Revolver", 
    "MAC-10", "MP9", "MP7", "MP5-SD", "UMP-45", "P90", "PP-Bizon", 
    "Galil AR", "FAMAS", "AK-47", "M4A4", "M4A1-S", "SG 553", "AUG", "SSG 08", "AWP", "G3SG1", "SCAR-20",
    "Nova", "XM1014", "MAG-7", "Sawed-Off", "M249", "Negev"
    ]

Knives = ["Karambit", "M9 Bayonet", "Bayonet", "Butterfly Knife", "Huntsman Knife", "Shadow Daggers", "Falchion Knife", "Bowie Knife", "Skeleton Knife", "Nomad Knife", "Kukri Knife", "Talon Knife"]

Luck = random.randint(1, 100)

FloatGun = random.uniform(0.0, 1.0)

    
SkinPalet = random.randint(1,1000)


if Luck <= 50:
        DropCaseSkin = random.choice(CaseBad)
        DropGun = random.choice(AllGuns)
        FullItem = DropCaseSkin + DropGun
        print("Stinky poo " + str(FullItem) + " | Float: " + str(FloatGun) + " | seed: " + str(SkinPalet))

elif Luck > 50 and Luck < 75:
        DropCaseSkin = random.choice(CaseMid)
        DropGun = random.choice(AllGuns)
        FullItem = DropCaseSkin + DropGun
        print("Give me and i will trade it bro  " + str(FullItem) + " | Float: " + str(FloatGun) + " | seed: " + str(SkinPalet))

elif Luck > 75 and Luck < 98:
        DropCaseSkin = random.choice(CaseGood)
        DropGun = random.choice(AllGuns)
        FullItem = DropCaseSkin + DropGun
        print("Nice BROO " + str(FullItem) + " | Float: " + str(FloatGun) + " | seed: " + str(SkinPalet))

elif Luck > 98 and Luck <= 100:
        DropCaseSkin = random.choice(KnifeSkins)
        DropGun = random.choice(Knives)
        FullItem = DropCaseSkin + DropGun
        print("GOLD GOLD GOLD!! " + str(FullItem) + " | Float: " + str(FloatGun) + " | seed: " + str(SkinPalet))
