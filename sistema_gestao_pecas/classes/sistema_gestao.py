from classes.peca import Peca
from classes.caixa import Caixa

class SistemaGestao:
    
    def __init__(self):
        self.pecas_aprovadas = []
        self.pecas_reprovadas = []
        self.caixas = []
        self.contador_pecas = 0
        self.contador_caixas = 0
        self.caixa_atual = None
    
    def adicionar_peca(self, peso, cor, comprimento):
        self.contador_pecas += 1
        id_peca = f"P{self.contador_pecas:03d}"
        
        peca = Peca(id_peca, peso, cor, comprimento)
        
        if peca.aprovada:
            self.pecas_aprovadas.append(peca)
            resultado_armazenamento = self._armazenar_peca(peca)
            
            resultado = {
                'peca': peca,
                'aprovada': True,
                'armazenada': resultado_armazenamento['sucesso'],
                'caixa_numero': resultado_armazenamento.get('caixa_numero'),
                'caixa_fechada': resultado_armazenamento.get('caixa_fechada', False)
            }
        else:
            self.pecas_reprovadas.append(peca)
            resultado = {
                'peca': peca,
                'aprovada': False,
                'motivos': peca.motivos_reprovacao
            }
        
        return resultado
    
    def _armazenar_peca(self, peca):
        if self.caixa_atual is None or self.caixa_atual.fechada:
            self._criar_nova_caixa()
        
        sucesso = self.caixa_atual.adicionar_peca(peca)
        
        resultado = {
            'sucesso': sucesso,
            'caixa_numero': self.caixa_atual.numero
        }
        
        if self.caixa_atual.fechada:
            resultado['caixa_fechada'] = True
        
        return resultado
    
    def _criar_nova_caixa(self):
        self.contador_caixas += 1
        self.caixa_atual = Caixa(self.contador_caixas)
        self.caixas.append(self.caixa_atual)
    
    def obter_estatisticas(self):
        motivos_contador = {}
        for peca in self.pecas_reprovadas:
            for motivo in peca.motivos_reprovacao:
                categoria = self._categorizar_motivo(motivo)
                motivos_contador[categoria] = motivos_contador.get(categoria, 0) + 1
        
        estatisticas = {
            'total_pecas': len(self.pecas_aprovadas) + len(self.pecas_reprovadas),
            'pecas_aprovadas': len(self.pecas_aprovadas),
            'pecas_reprovadas': len(self.pecas_reprovadas),
            'total_caixas': len(self.caixas),
            'caixas_fechadas': sum(1 for caixa in self.caixas if caixa.fechada),
            'caixas_abertas': sum(1 for caixa in self.caixas if not caixa.fechada),
            'motivos_reprovacao': motivos_contador,
            'taxa_aprovacao': (len(self.pecas_aprovadas) / max(1, len(self.pecas_aprovadas) + len(self.pecas_reprovadas))) * 100
        }
        
        return estatisticas
    
    def _categorizar_motivo(self, motivo):
        if "Peso" in motivo:
            return "Peso inadequado"
        elif "Cor" in motivo:
            return "Cor inválida"
        elif "Comprimento" in motivo:
            return "Comprimento fora do padrão"
        else:
            return "Outros"
    
    def obter_relatorio_detalhado(self):
        relatorio = {
            'estatisticas': self.obter_estatisticas(),
            'caixas_info': [caixa.obter_info_detalhada() for caixa in self.caixas],
            'pecas_reprovadas_detalhes': [peca.obter_info_detalhada() for peca in self.pecas_reprovadas]
        }
        return relatorio
    
    def listar_pecas_aprovadas(self):
        return self.pecas_aprovadas.copy()
    
    def listar_pecas_reprovadas(self):
        return self.pecas_reprovadas.copy()
    
    def listar_caixas(self):
        return self.caixas.copy()
    
    def remover_peca(self, id_peca):
        peca_encontrada = None
        lista_origem = None
        

        for peca in self.pecas_aprovadas:
            if peca.id == id_peca:
                peca_encontrada = peca
                lista_origem = "aprovadas"
                break

        if not peca_encontrada:
            for peca in self.pecas_reprovadas:
                if peca.id == id_peca:
                    peca_encontrada = peca
                    lista_origem = "reprovadas"
                    break
        
        if not peca_encontrada:
            return {'sucesso': False, 'motivo': 'Peça não encontrada'}
        

        if lista_origem == "aprovadas":
            self.pecas_aprovadas.remove(peca_encontrada)

            self._remover_de_caixa(peca_encontrada)
        else:
            self.pecas_reprovadas.remove(peca_encontrada)
        
        return {
            'sucesso': True,
            'peca': peca_encontrada,
            'origem': lista_origem
        }
    
    def _remover_de_caixa(self, peca):
        for caixa in self.caixas:
            if peca in caixa.pecas:
                caixa.pecas.remove(peca)

                if caixa.fechada and len(caixa.pecas) < caixa.capacidade:
                    caixa.fechada = False
                    self.caixa_atual = caixa
                break