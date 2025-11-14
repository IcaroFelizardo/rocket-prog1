
import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from classes.sistema_gestao import SistemaGestao
from interface import Interface

def preparar_apresentacao():
    sistema = SistemaGestao()
    

    pecas_aprovadas = [
        (100, "azul", 15),
        (98, "verde", 12),
        (102, "azul", 18),
        (95, "verde", 20),
        (105, "azul", 10),
        (99, "verde", 16),
        (101, "azul", 14),
        (97, "verde", 11),
        (103, "azul", 19)
    ]
    
    peca_reprovada = (120, "azul", 15)
    
    print("Preparando sistema para apresentacao...")
    print("Adicionando 9 pecas aprovadas...")
    
    for peso, cor, comprimento in pecas_aprovadas:
        resultado = sistema.adicionar_peca(peso, cor, comprimento)
        print(f"  {resultado['peca'].id}: {peso}g, {cor}, {comprimento}cm - APROVADA")
    
    print("\nAdicionando 1 peca reprovada...")
    resultado = sistema.adicionar_peca(*peca_reprovada)
    print(f"  {resultado['peca'].id}: {peca_reprovada[0]}g, {peca_reprovada[1]}, {peca_reprovada[2]}cm - REPROVADA")
    for motivo in resultado['motivos']:
        print(f"    Motivo: {motivo}")
    
    print(f"\nSistema preparado!")
    print(f"- 9 pecas aprovadas")
    print(f"- 1 peca reprovada") 
    print(f"- 1 caixa aberta com 9 pecas")
    print("\nIniciando interface interativa...\n")
    
    app = Interface()
    app.sistema = sistema
    

    app.executar()

if __name__ == "__main__":
    preparar_apresentacao()