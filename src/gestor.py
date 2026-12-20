# Classe Gestor: coordena dados, consultas, cálculos e cenários (Anexo A)[span_25](start_span)[span_25](end_span)[span_26](start_span)[span_26](end_span)[span_27](start_span)[span_27](end_span)
from gestorDados import GestorDados, validar_cenario_dados
from cenario import Cenario

CAMINHO_ELEMENTOS = "data/elementos_estrutura.csv"
CAMINHO_FATORES = "data/fatores_carbono.csv"
CAMINHO_AREAS = "data/areas_pisos.csv"
CAMINHO_CENARIOS = "cenarios.csv"
MATERIAL_ACO = "360_Rebar-A500NR"

class Gestor:
    def __init__(self):
        self.lista_elementos = []
        self.lista_materiais = []
        self.lista_pisos = []
        self.lista_cenarios = []
        self.dados_carregados = False
        self._gestor_dados = GestorDados()

    def _obter_fator(self, nome_material):
        for m in self.lista_materiais:
            if m.get_material() == nome_material:
                return m.get_fator_kgCO2e()
        return 0.0

    def _area_total(self):
        total = 0.0
        for p in self.lista_pisos:
            total += p.get_area_bruta_m2()
        return total

    def carregar_dados(self):
        materiais, c_mat, r_mat, ok_mat = self._gestor_dados.carregar_fatores(CAMINHO_FATORES)
        pisos, c_pis, r_pis, ok_pis = self._gestor_dados.carregar_areas(CAMINHO_AREAS)
        if not ok_mat or not ok_pis:
            print("Falha ao carregar catálogos base. Dados anteriores mantidos.")
            return
        elementos, c_elem, r_elem, ok_elem = self._gestor_dados.carregar_elementos(
            CAMINHO_ELEMENTOS, materiais, pisos
        )
        if not ok_elem:
            print("Falha ao carregar elementos. Dados anteriores mantidos.")
            return
        area_total = 0.0
        for p in pisos:
            area_total += p.get_area_bruta_m2()
        if area_total <= 0:
            print("Área total inválida (deve ser superior a zero).")
            return

        self.lista_materiais = materiais
        self.lista_pisos = pisos
        self.lista_elementos = elementos
        self.dados_carregados = True

        print(f"Materiais: {c_mat} carregados, {r_mat} rejeitados.")
        print(f"Pisos: {c_pis} carregados, {r_pis} rejeitados.")
        print(f"Elementos: {c_elem} carregados, {r_elem} rejeitados.")
        self.carregar_cenarios()

    def carregar_cenarios(self):
        self.lista_cenarios = self._gestor_dados.carregar_cenarios(
            CAMINHO_CENARIOS, self.lista_materiais, self.lista_elementos
        )

    def guardar_cenarios(self):
        return self._gestor_dados.guardar_cenarios(CAMINHO_CENARIOS, self.lista_cenarios)

    def listar_elementos(self):
        if not self.dados_carregados:
            print("Carregue os dados primeiro (opção 1).")
            return
        print("\nLISTAR ELEMENTOS")
        print("1 Todos os elementos")
        print("2 Filtrar por categoria")
        print("3 Filtrar por piso")
        print("0 Voltar ao menu principal")
        op = input("Escolha uma opção: ").strip()

        elementos_ordenados = list(self.lista_elementos)
        elementos_ordenados.sort(key=lambda e: e.get_id())

        filtrados = []
        if op == "1":
            filtrados = elementos_ordenados
        elif op == "2":
            categorias = []
            for e in elementos_ordenados:
                if e.get_categoria() not in categorias:
                    categorias.append(e.get_categoria())
            print("Categorias disponíveis:", ", ".join(categorias))
            cat = input("Categoria: ").strip()
            for e in elementos_ordenados:
                if e.get_categoria() == cat:
                    filtrados.append(e)
        elif op == "3":
            pisos_disp = []
            for e in elementos_ordenados:
                if e.get_piso() not in pisos_disp:
                    pisos_disp.append(e.get_piso())
            print("Pisos disponíveis:", ", ".join(pisos_disp))
            piso = input("Piso: ").strip()
            for e in elementos_ordenados:
                if e.get_piso() == piso:
                    filtrados.append(e)
        elif op == "0":
            return
        else:
            print("Opção inválida.")
            return

        if len(filtrados) == 0:
            print("Não existem elementos para o filtro selecionado.")
            return
        for e in filtrados:
            print(e)
        print(f"Total de elementos listados: {len(filtrados)}")

    def consultar_elemento(self):
        if not self.dados_carregados:
            print("Carregue os dados primeiro (opção 1).")
            return
        id_proc = input("Identificador: ").strip()
        encontrado = None
        for e in self.lista_elementos:
            if e.get_id() == id_proc:
                encontrado = e
                break
        if encontrado is None:
            print("ID inexistente.")
            return
        fator_mat = self._obter_fator(encontrado.get_material())
        fator_aco = self._obter_fator(MATERIAL_ACO)
        print("\nDADOS DO ELEMENTO")
        print(f"ID: {encontrado.get_id()}")
        print(f"Categoria: {encontrado.get_categoria()}")
        print(f"Piso: {encontrado.get_piso()}")
        print(f"Material: {encontrado.get_material()}")
        print(f"Largura: {encontrado.get_dim_largura_m()} m")
        print(f"Profundidade: {encontrado.get_dim_profundidade_m()} m")
        print(f"Altura: {encontrado.get_dim_altura_m()} m")
        print(f"Armadura em volume: {encontrado.get_armadura_pct_vol()}%")
        print("\nVALORES CALCULADOS")
        print(f"Volume total: {encontrado.volume():.3f} m3")
        print(f"Volume de aço: {encontrado.volume_aco():.3f} m3")
        print(f"Massa de aço: {encontrado.massa_aco():.2f} kg")
        print(f"Volume do material: {encontrado.volume_material():.3f} m3")
        print(f"Carbono incorporado: {encontrado.carbono(fator_mat, fator_aco):.2f} kgCO2e")

    def calcular_carbono(self, cenario=None):
        fator_aco = self._obter_fator(MATERIAL_ACO)
        carbono_total_kg = 0.0
        for e in self.lista_elementos:
            mat = e.get_material()
            arm = e.get_armadura_pct_vol()
            if cenario is not None and mat == cenario.get_material_original():
                mat = cenario.get_material_novo()
                arm = cenario.get_armadura_nova_pct_vol()
            vol = e.volume()
            vol_aco = vol * arm / 100
            massa_aco = vol_aco * 7850
            vol_mat = vol - vol_aco
            fator_mat = self._obter_fator(mat)
            carbono_total_kg += vol_mat * fator_mat + massa_aco * fator_aco
        area_total = self._area_total()
        carbono_t = carbono_total_kg / 1000
        intensidade = carbono_total_kg / area_total
        return carbono_t, area_total, intensidade

    def apresentar_base(self):
        if not self.dados_carregados:
            print("Carregue os dados primeiro (opção 1).")
            return
        carbono_t, area_total, intensidade = self.calcular_carbono(None)
        print("\nCENÁRIO BASE")
        print(f"Carbono total: {carbono_t:.1f} tCO2e")
        print(f"Área total: {area_total:.1f} m2")
        print(f"Intensidade: {intensidade:.1f} kgCO2e/m2")

    def _buscar_cenario(self, codigo):
        for c in self.lista_cenarios:
            if c.get_codigo() == codigo:
                return c
        return None

    def criar_cenario(self):
        if not self.dados_carregados:
            print("Carregue os dados primeiro (opção 1).")
            return
        codigo = input("Código: ").strip()
        if codigo == "" or self._buscar_cenario(codigo) is not None:
            print("Código inválido ou já existente.")
            return
        nome = input("Nome: ").strip()
        mat_orig = input("Material original: ").strip()
        mat_novo = input("Material novo: ").strip()
        try:
            armadura = float(input("Nova armadura em volume (%): ").strip())
        except ValueError:
            print("Armadura inválida.")
            return
        valido, msg = validar_cenario_dados(
            nome, mat_orig, mat_novo, armadura, self.lista_materiais, self.lista_elementos
        )
        if not valido:
            print(f"Cenário inválido: {msg}")
            return
        self.lista_cenarios.append(Cenario(codigo, nome, mat_orig, mat_novo, armadura))
        if self.guardar_cenarios():
            print("Cenário criado e guardado em cenarios.csv.")

    def listar_cenarios(self):
        if not self.dados_carregados:
            print("Carregue os dados primeiro (opção 1).")
            return
        if len(self.lista_cenarios) == 0:
            print("Não existem cenários criados.")
            return
        print("\nCENÁRIOS")
        for c in self.lista_cenarios:
            print(c)

    def editar_cenario(self):
        if not self.dados_carregados:
            print("Carregue os dados primeiro (opção 1).")
            return
        codigo = input("Código do cenário a editar: ").strip()
        c = self._buscar_cenario(codigo)
        if c is None:
            print("Cenário não encontrado.")
            return
        nome = input("Novo nome: ").strip()
        mat_orig = input("Novo material original: ").strip()
        mat_novo = input("Novo material novo: ").strip()
        try:
            armadura = float(input("Nova armadura em volume (%): ").strip())
        except ValueError:
            print("Armadura inválida.")
            return
        valido, msg = validar_cenario_dados(
            nome, mat_orig, mat_novo, armadura, self.lista_materiais, self.lista_elementos
        )
        if not valido:
            print(f"Alteração inválida: {msg}")
            return
        c.set_nome(nome)
        c.set_material_original(mat_orig)
        c.set_material_novo(mat_novo)
        c.set_armadura_nova_pct_vol(armadura)
        if self.guardar_cenarios():
            print("Cenário atualizado e guardado em cenarios.csv.")

    def apagar_cenario(self):
        if not self.dados_carregados:
            print("Carregue os dados primeiro (opção 1).")
            return
        codigo = input("Código do cenário a apagar: ").strip()
        c = self._buscar_cenario(codigo)
        if c is None:
            print("Cenário não encontrado.")
            return
        self.lista_cenarios.remove(c)
        if self.guardar_cenarios():
            print("Cenário removido.")
            self.listar_cenarios()

    def comparar_cenario(self):
        if not self.dados_carregados:
            print("Carregue os dados primeiro (opção 1).")
            return
        codigo = input("Código do cenário a comparar: ").strip()
        c = self._buscar_cenario(codigo)
        if c is None:
            print("Cenário não encontrado.")
            return
        carb_base, _, int_base = self.calcular_carbono(None)
        carb_cen, _, int_cen = self.calcular_carbono(c)
        dif = carb_cen - carb_base
        var_pct = (dif / carb_base) * 100
        if dif > 0:
            estado = "aumento de carbono"
        elif dif < 0:
            estado = "redução de carbono"
        else:
            estado = "manutenção do carbono"
        print("\nCOMPARAR COM O CENÁRIO BASE")
        print(f"Carbono base: {carb_base:.2f} tCO2e")
        print(f"Carbono cenário: {carb_cen:.2f} tCO2e")
        print(f"Intensidade base: {int_base:.2f} kgCO2e/m2")
        print(f"Intensidade cenário: {int_cen:.2f} kgCO2e/m2")
        print(f"Diferença: {dif:+.2f} tCO2e")
        print(f"Variação: {var_pct:+.2f}%")
        print(f"Resultado: {estado}")
