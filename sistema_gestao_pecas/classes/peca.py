class Peca:
    
    def __init__(self, id_peca, peso, cor, comprimento):
        self.id = id_peca
        self.peso = peso
        self.cor = cor.lower()
        self.comprimento = comprimento
        self.aprovada = False
        self.motivos_reprovacao = []
        self._validar_peca()
    
    def _validar_peca(self):
        motivos = []
        
        if not (95 <= self.peso <= 105):
            motivos.append(f"Peso fora do padrão: {self.peso}g (deve estar entre 95g-105g)")
        
        cores_validas = ['azul', 'verde']
        if self.cor not in cores_validas:
            motivos.append(f"Cor inválida: {self.cor} (deve ser azul ou verde)")
        
        if not (10 <= self.comprimento <= 20):
            motivos.append(f"Comprimento fora do padrão: {self.comprimento}cm (deve estar entre 10cm-20cm)")
        
        if not motivos:
            self.aprovada = True
        else:
            self.aprovada = False
            self.motivos_reprovacao = motivos
    
    def __str__(self):
        status = "APROVADA" if self.aprovada else "REPROVADA"
        return f"Peça {self.id}: {self.peso}g, {self.cor}, {self.comprimento}cm - {status}"
    
    def obter_info_detalhada(self):
        return {
            'id': self.id,
            'peso': self.peso,
            'cor': self.cor,
            'comprimento': self.comprimento,
            'aprovada': self.aprovada,
            'motivos_reprovacao': self.motivos_reprovacao
        }