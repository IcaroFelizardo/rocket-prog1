#!/usr/bin/env python3

import sys
import os

sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from interface import Interface

def main():
    try:
        app = Interface()
        app.executar()
        
    except KeyboardInterrupt:
        print("\n\nSistema interrompido pelo usuario.")
        print("Obrigado por usar o Sistema de Gestao de Pecas!")
        
    except Exception as e:
        print(f"\nErro inesperado: {e}")
        print("Por favor, reinicie o sistema.")
        
    finally:
        print("\nAte logo!")

if __name__ == "__main__":
    main()