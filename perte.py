import numpy as np

class FibrePerte:
    def __init__(self):
        """Initialise avec des valeurs par défaut ou des inputs utilisateur."""
        self.fiber_length_km = self._get_input("Longueur de la fibre (km)", default=1.0, type_=float)
        self.alpha_db_km = self._get_input("Atténuation linéique (dB/km)", default=0.2, type_=float)
        self.connector_loss_db = self._get_input("Perte par connecteur (dB)", default=0.5, type_=float)
        self.splice_loss_db = self._get_input("Perte par épissure (dB)", default=0.1, type_=float)
        self.num_connectors = self._get_input("Nombre de connecteurs", default=2, type_=int)
        self.num_splices = self._get_input("Nombre d'épissures", default=1, type_=int)

    def _get_input(self, prompt, default=None, type_=float):
        """Gère l'entrée utilisateur avec des valeurs par défaut et vérification du type."""
        while True:
            try:
                user_input = input(f"{prompt} [défaut: {default}]: ").strip()
                if not user_input and default is not None:
                    return default
                return type_(user_input)
            except ValueError:
                print(f"Erreur: Entrez un nombre valide (type: {type_.__name__}).")

    def linear_loss(self):
        """Calcule la perte linéique (dB)."""
        return self.alpha_db_km * self.fiber_length_km

    def connector_loss(self):
        """Calcule la perte totale des connecteurs (dB)."""
        return self.num_connectors * self.connector_loss_db

    def splice_loss(self):
        """Calcule la perte totale des épissures (dB)."""
        return self.num_splices * self.splice_loss_db

    def fresnel_loss(self, n1=1.46, n2=1.0):
        """Calcule la perte par réflexion de Fresnel (dB)."""
        R = ((n1 - n2) / (n1 + n2)) ** 2
        return -10 * np.log10(1 - R)

    def total_loss(self):
        """Calcule la perte totale (dB)."""
        return (
            self.linear_loss() +
            self.connector_loss() +
            self.splice_loss() +
            self.fresnel_loss()
        )

    def summary(self):
        """Affiche un résumé des paramètres et pertes."""
        print("\n=== Résumé des Pertes ===")
        print(f"Longueur fibre: {self.fiber_length_km} km")
        print(f"Atténuation linéique: {self.alpha_db_km} dB/km")
        print(f"Pertes connecteurs: {self.connector_loss()} dB ({self.num_connectors} connecteurs)")
        print(f"Pertes épissures: {self.splice_loss()} dB ({self.num_splices} épissures)")
        print(f"Perte Fresnel: {self.fresnel_loss():.2f} dB")
        print(f"Perte totale: {self.total_loss():.2f} dB")