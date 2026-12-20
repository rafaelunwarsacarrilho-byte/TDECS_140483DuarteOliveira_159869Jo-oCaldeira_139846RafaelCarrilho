# Classe que representa um elemento estrutural e os cálculos do Anexo B5[span_9](start_span)[span_9](end_span)[span_10](start_span)[span_10](end_span)[span_11](start_span)[span_11](end_span)

DENSIDADE_ACO = 7850  # kg/m3 conforme Anexo B5[span_12](start_span)[span_12](end_span)[span_13](start_span)[span_13](end_span)

class Elemento:
    def __init__(
        self,
        id_elem,
        categoria,
        piso,
        material,
        dim_largura_m,
        dim_profundidade_m,
        dim_altura_m,
        armadura_pct_vol,
    ):
        self._id = id_elem
        self._categoria = categoria
        self._piso = piso
        self._material = material
        self._dim_largura_m = dim_largura_m
        self._dim_profundidade_m = dim_profundidade_m
        self._dim_altura_m = dim_altura_m
        self._armadura_pct_vol = armadura_pct_vol

    def get_id(self):
        return self._id

    def get_categoria(self):
        return self._categoria

    def get_piso(self):
        return self._piso

    def get_material(self):
        return self._material

    def set_material(self, material):
        self._material = material

    def get_dim_largura_m(self):
        return self._dim_largura_m

    def get_dim_profundidade_m(self):
        return self._dim_profundidade_m

    def get_dim_altura_m(self):
        return self._dim_altura_m

    def get_armadura_pct_vol(self):
        return self._armadura_pct_vol

    def set_armadura_pct_vol(self, armadura_pct_vol):
        self._armadura_pct_vol = armadura_pct_vol

    def volume(self):
        return self._dim_largura_m * self._dim_profundidade_m * self._dim_altura_m

    def volume_aco(self):
        return self.volume() * self._armadura_pct_vol / 100

    def massa_aco(self):
        return self.volume_aco() * DENSIDADE_ACO

    def volume_material(self):
        return self.volume() - self.volume_aco()

    def carbono(self, fator_material, fator_aco):
        return self.volume_material() * fator_material + self.massa_aco() * fator_aco

    def __str__(self):
        return (
            f"ID: {self._id} | Categoria: {self._categoria} | "
            f"Piso: {self._piso} | Material: {self._material}"
        )
