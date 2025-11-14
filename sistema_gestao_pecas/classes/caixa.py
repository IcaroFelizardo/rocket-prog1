class Caixa:
    
    def __init__(self, numero, capacidade=10):
        self.numero = numero
        self.capacidade = capacidade
        self.pecas = []
        self.fechada = False
    
    def adicionar_peca(self, peca):
        if self.fechada:
            return False
        if len(self.pecas) >= self.capacidade:
            return False
        if not peca.aprovada:
            return False
        
        self.pecas.append(peca)
        
        if len(self.pecas) >= self.capacidade:
            self.fechar_caixa()
        
        return True
    
    def fechar_caixa(self):
        self.fechada = True
    
    def esta_cheia(self):
        return len(self.pecas) >= self.capacidade
    
    def obter_quantidade_pecas(self):
        return len(self.pecas)
    
    def obter_espaco_disponivel(self):
        return self.capacidade - len(self.pecas)
    
    def __str__(self):
        status = "FECHADA" if self.fechada else "ABERTA"
        return f"Caixa {self.numero}: {len(self.pecas)}/{self.capacidade} peças - {status}"
    
    def obter_info_detalhada(self):
        return {
            'numero': self.numero,
            'capacidade': self.capacidade,
            'quantidade_pecas': len(self.pecas),
            'fechada': self.fechada,
            'pecas_ids': [peca.id for peca in self.pecas]
        }