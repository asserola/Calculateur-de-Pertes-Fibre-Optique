📜 Licence
MIT License © 2023 Eddy Okito]

📌 Auteur
Eddy OKITO

📧 Contact: eddyokito@gmail.com

🔗 GitHub: github.com/asserola





# Calculateur-de-Pertes-Fibre-Optique
Un outil Python pour calculer et visualiser les pertes dans une fibre optique, avec une interface graphique  de  Matplotlib.

🚀 Fonctionnalités
✔ Calcul des pertes (linéiques, connecteurs, épissures, Fresnel)
✔ Interface graphique intuitive (Tkinter)
✔ Visualisation des résultats (diagramme à barres + camembert)
✔ Gestion des erreurs (vérification des entrées numériques)

 Installation
Cloner le dépôt

git clone https://github.com/asserola/Calculateur-de-Pertes-Fibre-Optique.git

Installer les dépendances

pip install numpy matplotlib tk

Utilisation
Remplir les paramètres de la fibre :

Longueur (km)

Atténuation (dB/km)

Pertes par connecteur/épissure

Nombre de connecteurs/épissures

Cliquer sur "Calculer les Pertes"

Visualiser les résultats :

Graphique des pertes (Matplotlib intégré)

Résumé des pertes totales



===========RESULTAT===========

=== Configuration de la Fibre Optique ===
Longueur de la fibre (km) [défaut: 1.0]: 10
Atténuation linéique (dB/km) [défaut: 0.2]: 0.35
Perte par connecteur (dB) [défaut: 0.5]: 0.3
Perte par épissure (dB) [défaut: 0.1]: 0.2
Nombre de connecteurs [défaut: 2]: 4
Nombre d'épissures [défaut: 1]: 2

=== Résumé des Pertes ===
Longueur fibre: 10.0 km
Atténuation linéique: 0.35 dB/km
Pertes connecteurs: 1.2 dB (4 connecteurs)
Pertes épissures: 0.4 dB (2 épissures)
Perte Fresnel: 0.33 dB
Perte totale: 5.33 dB

<img width="1200" height="500" alt="Figure_1" src="https://github.com/user-attachments/assets/f589ecfe-8f7a-4a98-91fb-646b8ef8e3d9" />

