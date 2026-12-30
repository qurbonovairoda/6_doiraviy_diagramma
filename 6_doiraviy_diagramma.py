import matplotlib.pyplot as plt

mashgulot = ["O'qish", "Uyqu", "Sport", "Dam olish", "Boshqa"]
soat = [8, 8, 2, 3, 3]

plt.pie(soat, labels=mashgulot, autopct="%1.0f%%", startangle=90)
plt.title("Kunlik vaqt taqsimoti - Qurbonova Iroda")
plt.show()
