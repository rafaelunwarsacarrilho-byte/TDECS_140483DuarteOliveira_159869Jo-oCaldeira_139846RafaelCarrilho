# Leitura e escrita dos ficheiros CSV em UTF-8 (Anexo A, B e RF1/RF5/RNF)[span_19](start_span)[span_19](end_span)[span_20](start_span)[span_20](end_span)[span_21](start_span)[span_21](end_span)[span_22](start_span)[span_22](end_span)[span_23](start_span)[span_23](end_span)
import csv
from elemento import Elemento
from material import Material
from piso import Piso
from cenario import Cenario

class GestorDados:
    def carregar_fatores(self, caminho):
        materiais = []
        ids_vistos = []
        carregados = 0
        rejeitados = 0
        try:
            with open(caminho, "r", encoding="utf-8") as ficheiro:
                leitor = csv.reader(ficheiro)
                next(leitor, None)
                for linha in leitor:
                    if len(linha) < 3:
                        rejeitados += 1
                        continue
                    nome = linha[0].strip()
                    unidade = linha[2].strip()
                    try:
                        fator = float(linha[1].strip())
                    except ValueError:
                        rejeitados += 1
                        continue
                    if nome == "" or unidade == "" or fator < 0:
                        rejeitados += 1
                        continue
                    if nome in ids_vistos:
                        rejeitados += 1
                        continue
                    ids_vistos.append(nome)
                    materiais.append(Material(nome, fator, unidade))
                    carregados += 1
        except OSError as erro:
            print(f"Erro ao ler {caminho}: {erro}")
            return [], 0, 0, False
        return materiais, carregados, rejeitados, True

    def carregar_areas(self, caminho):
        pisos = []
        nomes_vistos = []
        carregados = 0
        rejeitados = 0
        try:
            with open(caminho, "r", encoding="utf-8") as ficheiro:
                leitor = csv.reader(ficheiro)
                next(leitor, None)
                for linha in leitor:
                    if len(linha) < 3:
                        rejeitados += 1
                        continue
                    nome = linha[0].strip()
                    localizacao = linha[1].strip()
                    try:
                        area = float(linha[2].strip())
                    except ValueError:
                        rejeitados += 1
                        continue
                    if nome == "" or localizacao == "" or area < 0:
                        rejeitados += 1
                        continue
                    if nome in nomes_vistos:
                        rejeitados += 1
                        continue
                    nomes_vistos.append(nome)
                    pisos.append(Piso(nome, localizacao, area))
                    carregados += 1
        except OSError as erro:
            print(f"Erro ao ler {caminho}: {erro}")
            return [], 0, 0, False
        return pisos, carregados, rejeitados, True

    def carregar_elementos(self, caminho, materiais, pisos):
        elementos = []
        ids_vistos = []
        nomes_materiais = [m.get_material() for m in materiais]
        nomes_pisos = [p.get_piso() for p in pisos]
        carregados = 0
        rejeitados = 0
        try:
            with open(caminho, "r", encoding="utf-8") as ficheiro:
                leitor = csv.reader(ficheiro)
                next(leitor, None)
                for linha in leitor:
                    if len(linha) < 8:
                        rejeitados += 1
                        continue
                    id_elem = linha[0].strip()
                    categoria = linha[1].strip()
                    piso = linha[2].strip()
                    material = linha[3].strip()
                    try:
                        largura = float(linha[4].strip())
                        profundidade = float(linha[5].strip())
                        altura = float(linha[6].strip())
                        armadura = float(linha[7].strip())
                    except ValueError:
                        rejeitados += 1
                        continue
                    if (
                        id_elem == ""
                        or categoria == ""
                        or id_elem in ids_vistos
                        or piso not in nomes_pisos
                        or material not in nomes_materiais
                        or largura <= 0
                        or profundidade <= 0
                        or altura <= 0
                        or armadura < 0
                        or armadura > 100
                    ):
                        rejeitados += 1
                        continue
                    ids_vistos.append(id_elem)
                    elementos.append(
                        Elemento(
                            id_elem,
                            categoria,
                            piso,
                            material,
                            largura,
                            profundidade,
                            altura,
                            armadura,
                        )
                    )
                    carregados += 1
        except OSError as erro:
            print(f"Erro ao ler {caminho}: {erro}")
            return [], 0, 0, False
        return elementos, carregados, rejeitados, True

    def carregar_cenarios(self, caminho, materiais, elementos):
        cenarios = []
        codigos_vistos = []
        try:
            with open(caminho, "r", encoding="utf-8") as ficheiro:
                leitor = csv.reader(ficheiro)
                next(leitor, None)
                for linha in leitor:
                    if len(linha) < 5:
                        print("Linha de cenário inválida ignorada.")
                        continue
                    codigo = linha[0].strip()
                    nome = linha[1].strip()
                    mat_orig = linha[2].strip()
                    mat_novo = linha[3].strip()
                    try:
                        armadura = float(linha[4].strip())
                    except ValueError:
                        print(f"Cenário {codigo} rejeitado: armadura inválida.")
                        continue
                    if codigo in codigos_vistos:
                        print(f"Cenário {codigo} duplicado rejeitado.")
                        continue
                    valido, msg = validar_cenario_dados(
                        nome, mat_orig, mat_novo, armadura, materiais, elementos
                    )
                    if not valido:
                        print(f"Cenário {codigo} rejeitado: {msg}")
                        continue
                    codigos_vistos.append(codigo)
                    cenarios.append(Cenario(codigo, nome, mat_orig, mat_novo, armadura))
        except FileNotFoundError:
            return []
        except OSError as erro:
            print(f"Erro ao ler {caminho}: {erro}")
            return []
        return cenarios

    def guardar_cenarios(self, caminho, cenarios):
        try:
            with open(caminho, "w", encoding="utf-8", newline="") as ficheiro:
                escritor = csv.writer(ficheiro)
                escritor.writerow(
                    ["codigo", "nome", "material_original", "material_novo", "armadura_nova_pct_vol"]
                )
                for c in cenarios:
                    escritor.writerow([
                        c.get_codigo(),
                        c.get_nome(),
                        c.get_material_original(),
                        c.get_material_novo(),
                        c.get_armadura_nova_pct_vol(),
                    ])
            return True
        except OSError as erro:
            print(f"Erro ao guardar {caminho}: {erro}")
            return False

def validar_cenario_dados(nome, mat_orig, mat_novo, armadura, materiais, elementos):
    if nome == "":
        return False, "o nome não pode estar vazio."
    if mat_orig == mat_novo:
        return False, "os materiais devem ser distintos."
    m_orig = None
    m_novo = None
    for m in materiais:
        if m.get_material() == mat_orig:
            m_orig = m
        if m.get_material() == mat_novo:
            m_novo = m
    if m_orig is None or m_novo is None:
        return False, "material inexistente no catálogo."
    if m_orig.get_unidade() != "m3" or m_novo.get_unidade() != "m3":
        return False, "apenas materiais com unidade m3 são permitidos."
    if mat_orig == "360_Rebar-A500NR" or mat_novo == "360_Rebar-A500NR":
        return False, "o aço das armaduras não pode ser material principal."
    usado = False
    for e in elementos:
        if e.get_material() == mat_orig:
            usado = True
            break
    if not usado:
        return False, "o material original não é utilizado por nenhum elemento."
    if armadura < 0 or armadura > 100:
        return False, "a armadura deve estar entre 0 e 100."
    if not mat_novo.startswith("360_Concrete-") and armadura != 0:
        return False, "para materiais não betão, a nova armadura deve ser 0."
    return True, ""
