# Classe que representa um material do catálogo (Anexo A e B3)[span_1](start_span)[span_1](end_span)[span_2](start_span)[span_2](end_span)[span_3](start_span)[span_3](end_span)

class Material:
    def __init__(self, material, fator_kgCO2e, unidade):
        self._material = material
        self._fator_kgCO2e = fator_kgCO2e
        self._unidade = unidade

    def get_material(self):
        return self._material

    def set_material(self, material):
        self._material = material

    def get_fator_kgCO2e(self):
        return self._fator_kgCO2e

    def set_fator_kgCO2e(self, fator_kgCO2e):
        self._fator_kgCO2e = fator_kgCO2e

    def get_unidade(self):
        return self._unidade

    def set_unidade(self, unidade):
        self._unidade = unidade

    def __str__(self):
        return f"{self._material} ({self._unidade}) - {self._fator_kgCO2e} kgCO2e"
