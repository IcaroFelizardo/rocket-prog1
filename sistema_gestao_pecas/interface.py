import os
from classes.sistema_gestao import SistemaGestao

class Interface:
    
    def __init__(self):
        self.sistema = SistemaGestao()
        self.rodando = True
    
    def limpar_tela(self):
        os.system('cls' if os.name == 'nt' else 'clear')
    
    def pausar(self):
        input("\nPressione ENTER para continuar...")
    
    def exibir_cabecalho(self):
        print("=" * 60)
        print("           SISTEMA DE GESTAO DE PECAS")
        print("         Automacao Digital - Controle de Qualidade")
        print("=" * 60)
    
    def exibir_menu_principal(self):
        self.exibir_cabecalho()
        print("\nMENU PRINCIPAL")
        print("-" * 30)
        print("1. Adicionar Nova Peca")
        print("2. Remover Peca")
        print("3. Relatorio")
        print("4. Listar Caixas")
        print("0. Sair do Sistema")
        print("-" * 30)
    
    def obter_opcao(self, max_opcao):
        while True:
            try:
                opcao = int(input(f"\nEscolha uma opcao (0-{max_opcao}): "))
                if 0 <= opcao <= max_opcao:
                    return opcao
                else:
                    print(f"Opcao invalida! Digite um numero entre 0 e {max_opcao}.")
            except ValueError:
                print("Por favor, digite apenas numeros!")
    
    def adicionar_peca(self):
        self.exibir_cabecalho()
        print("\nADICIONAR NOVA PECA")
        print("-" * 30)
        print("Criterios de qualidade:")
        print("* Peso: 95g a 105g")
        print("* Cor: azul ou verde")
        print("* Comprimento: 10cm a 20cm")
        print("-" * 30)
        
        try:
            peso = float(input("\nDigite o peso da peca (em gramas): "))
            cor = input("Digite a cor da peca: ").strip()
            comprimento = float(input("Digite o comprimento da peca (em cm): "))
            
            resultado = self.sistema.adicionar_peca(peso, cor, comprimento)
            
            print("\n" + "=" * 50)
            print(f"ID da Peca: {resultado['peca'].id}")
            print(f"Dados: {peso}g, {cor}, {comprimento}cm")
            
            if resultado['aprovada']:
                print("STATUS: APROVADA")
                print(f"Armazenada na Caixa {resultado['caixa_numero']}")
                if resultado.get('caixa_fechada'):
                    print(f"Caixa {resultado['caixa_numero']} foi FECHADA (capacidade atingida)")
            else:
                print("STATUS: REPROVADA")
                print("Motivos da reprovacao:")
                for motivo in resultado['motivos']:
                    print(f"   * {motivo}")
            
            print("=" * 50)
            
        except ValueError:
            print("Erro: Por favor, digite valores numericos validos para peso e comprimento!")
        
        self.pausar()
    
    def remover_peca(self):
        self.exibir_cabecalho()
        print("\nREMOVER PECA")
        print("-" * 30)
        
        # Mostra peças disponíveis para remoção
        aprovadas = self.sistema.listar_pecas_aprovadas()
        reprovadas = self.sistema.listar_pecas_reprovadas()
        
        if not aprovadas and not reprovadas:
            print("Nenhuma peca cadastrada para remover.")
            self.pausar()
            return
        
        print("Pecas cadastradas:")
        print("\nAPROVADAS:")
        if aprovadas:
            for peca in aprovadas:
                print(f"   {peca.id}: {peca.peso}g, {peca.cor}, {peca.comprimento}cm")
        else:
            print("   Nenhuma")
        
        print("\nREPROVADAS:")
        if reprovadas:
            for peca in reprovadas:
                print(f"   {peca.id}: {peca.peso}g, {peca.cor}, {peca.comprimento}cm")
        else:
            print("   Nenhuma")
        
        print("-" * 30)
        id_peca = input("\nDigite o ID da peca a remover (ex: P001): ").strip().upper()
        
        if not id_peca:
            print("ID nao informado. Operacao cancelada.")
            self.pausar()
            return
        
        resultado = self.sistema.remover_peca(id_peca)
        
        print("\n" + "=" * 50)
        if resultado['sucesso']:
            peca = resultado['peca']
            origem = resultado['origem']
            print(f"PECA REMOVIDA COM SUCESSO!")
            print(f"ID: {peca.id}")
            print(f"Dados: {peca.peso}g, {peca.cor}, {peca.comprimento}cm")
            print(f"Origem: Peca {origem}")
            if origem == "aprovadas":
                print("Observacao: Peca removida da caixa correspondente")
        else:
            print("ERRO AO REMOVER PECA!")
            print(f"Motivo: {resultado['motivo']}")
        print("=" * 50)
        
        self.pausar()
    
    def exibir_relatorio_unico(self):
        self.exibir_cabecalho()
        print("\nRELATORIO COMPLETO")
        print("=" * 50)
        
        stats = self.sistema.obter_estatisticas()
        pecas_aprovadas = self.sistema.listar_pecas_aprovadas()
        pecas_reprovadas = self.sistema.listar_pecas_reprovadas()
        
        # Total e lista de peças aprovadas
        print(f"TOTAL DE PECAS APROVADAS: {stats['pecas_aprovadas']}")
        if pecas_aprovadas:
            print("Lista de pecas aprovadas:")
            for peca in pecas_aprovadas:
                print(f"   {peca.id}: {peca.peso}g, {peca.cor}, {peca.comprimento}cm")
        else:
            print("   Nenhuma peca aprovada ainda.")
        
        print()
        
        # Total e lista de peças reprovadas
        print(f"TOTAL DE PECAS REPROVADAS: {stats['pecas_reprovadas']}")
        if pecas_reprovadas:
            print("Lista de pecas reprovadas:")
            for peca in pecas_reprovadas:
                print(f"   {peca.id}: {peca.peso}g, {peca.cor}, {peca.comprimento}cm")
                for motivo in peca.motivos_reprovacao:
                    print(f"      Motivo: {motivo}")
                print()
        else:
            print("   Nenhuma peca reprovada ainda.")
        
        print()
        
        # Total de caixas
        print(f"TOTAL DE CAIXAS FECHADAS: {stats['caixas_fechadas']}")
        print(f"TOTAL DE CAIXAS ABERTAS: {stats['caixas_abertas']}")
        
        print("=" * 50)
        self.pausar()
    
    def listar_caixas(self):
        self.exibir_cabecalho()
        print("\nLISTA DE CAIXAS")
        print("=" * 50)
        
        caixas = self.sistema.listar_caixas()
        
        if not caixas:
            print("Nenhuma caixa foi criada ainda.")
        else:
            for caixa in caixas:
                status = "FECHADA" if caixa.fechada else "ABERTA"
                print(f"Caixa {caixa.numero}: {caixa.obter_quantidade_pecas()}/10 pecas - {status}")
                if caixa.pecas:
                    pecas_ids = ", ".join([peca.id for peca in caixa.pecas])
                    print(f"   Pecas: {pecas_ids}")
                print()
        
        print("=" * 50)
        self.pausar()
    
    def exibir_estatisticas(self):
        self.exibir_cabecalho()
        print("\nESTATISTICAS DO SISTEMA")
        print("=" * 50)
        
        stats = self.sistema.obter_estatisticas()
        
        print(f"Total de Pecas Processadas: {stats['total_pecas']}")
        print(f"Pecas Aprovadas: {stats['pecas_aprovadas']}")
        print(f"Pecas Reprovadas: {stats['pecas_reprovadas']}")
        print(f"Taxa de Aprovacao: {stats['taxa_aprovacao']:.1f}%")
        print()
        print(f"Total de Caixas: {stats['total_caixas']}")
        print(f"Caixas Fechadas: {stats['caixas_fechadas']}")
        print(f"Caixas Abertas: {stats['caixas_abertas']}")
        
        if stats['motivos_reprovacao']:
            print(f"\nPrincipais Motivos de Reprovacao:")
            for motivo, quantidade in stats['motivos_reprovacao'].items():
                print(f"   * {motivo}: {quantidade} peca(s)")
        
        print("=" * 50)
        self.pausar()
    
    def executar(self):
        while self.rodando:
            self.exibir_menu_principal()
            opcao = self.obter_opcao(4)
            
            if opcao == 0:
                self.confirmar_saida()
            elif opcao == 1:
                self.adicionar_peca()
            elif opcao == 2:
                self.remover_peca()
            elif opcao == 3:
                self.exibir_relatorio_unico()
            elif opcao == 4:
                self.listar_caixas()
    
    def confirmar_saida(self):
        self.exibir_cabecalho()
        print("\nSAIR DO SISTEMA")
        print("-" * 30)
        
        stats = self.sistema.obter_estatisticas()
        print(f"Resumo da sessao:")
        print(f"   * {stats['total_pecas']} pecas processadas")
        print(f"   * {stats['pecas_aprovadas']} aprovadas, {stats['pecas_reprovadas']} reprovadas")
        print(f"   * {stats['total_caixas']} caixas utilizadas")
        
        print("\nTem certeza que deseja sair? (s/n): ", end="")
        resposta = input().strip().lower()
        
        if resposta in ['s', 'sim', 'y', 'yes']:
            self.rodando = False