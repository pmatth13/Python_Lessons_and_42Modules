class Question:
    def __init__(self, id, phrase, choix_a, choix_b, choix_c, choix_d, reponse
                 ) -> None:
        self.id = id
        self.phrase = phrase
        self.choix_a = choix_a
        self.choix_b = choix_b
        self.choix_c = choix_c
        self.choix_d = choix_d
        self.reponse = reponse

    def __str__(self) -> str:
        return (f"{self.phrase}\n\n"
                f"A. {self.choix_a}\n"
                f"B. {self.choix_b}\n"
                f"C. {self.choix_c}\n"
                f"D. {self.choix_d}\n"
                )
