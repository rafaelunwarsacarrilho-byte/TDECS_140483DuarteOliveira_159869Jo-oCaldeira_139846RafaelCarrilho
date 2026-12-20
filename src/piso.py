# Classe que representa um piso e a sua área bruta (Anexo A e B4)[span_5](start_span)[span_5](end_span)[span_6](start_span)[span_6](end_span)[span_7](start_span)[span_7](end_span)

class Piso:
    def __init__(self, piso, localizacao, area_bruta_m2):
        self._piso = piso
        self._localizacao = localizacao
        self._area_bruta_m2 = area_bruta_m2

    def get_piso(self):
        return self._piso

    def set_piso(self, piso):
        self._piso = piso

    def get_localizacao(self):
        return self._localizacao

    def set_localizacao(self, localizacao):
        self._localizacao = localizacao

    def get_area_bruta_m2(self):
        return self._area_bruta_m2

    def set_area_bruta_m2(self, area_bruta_m2):
        self._area_bruta_m2 = area_bruta_m2

    def __str__(self):
        return f"{self._piso} [{self._localizacao}] - {self._area_bruta_m2} m2"
