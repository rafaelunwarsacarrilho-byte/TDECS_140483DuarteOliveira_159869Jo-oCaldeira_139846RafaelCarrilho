# Classe que representa um cenário de substituição de material (Anexo A e B6)[span_15](start_span)[span_15](end_span)[span_16](start_span)[span_16](end_span)[span_17](start_span)[span_17](end_span)

class Cenario:
    def __init__(self, codigo, nome, material_original, material_novo, armadura_nova_pct_vol):
        self._codigo = codigo
        self._nome = nome
        self._material_original = material_original
        self._material_novo = material_novo
        self._armadura_nova_pct_vol = armadura_nova_pct_vol

    def get_codigo(self):
        return self._codigo

    def get_nome(self):
        return self._nome

    def set_nome(self, nome):
        self._nome = nome

    def get_material_original(self):
        return self._material_original

    def set_material_original(self, material_original):
        self._material_original = material_original

    def get_material_novo(self):
        return self._material_novo

    def set_material_novo(self, material_novo):
        self._material_novo = material_novo

    def get_armadura_nova_pct_vol(self):
        return self._armadura_nova_pct_vol

    def set_armadura_nova_pct_vol(self, armadura_nova_pct_vol):
        self._armadura_nova_pct_vol = armadura_nova_pct_vol

    def __str__(self):
        return (
            f"{self._codigo} | {self._nome} | "
            f"{self._material_original} -> {self._material_novo} "
            f"({self._armadura_nova_pct_vol}%)"
        )
