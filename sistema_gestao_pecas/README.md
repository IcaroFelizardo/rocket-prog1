# Sistema de Gestão de Peças - Automação Digital

## Descrição
Sistema desenvolvido para automatizar o controle de produção e qualidade de peças em linha de montagem industrial. O sistema valida automaticamente cada peça produzida, armazena as aprovadas em caixas organizadas e gera relatórios completos de qualidade.

## Objetivos
- Automatizar a inspeção de qualidade de peças
- Organizar o armazenamento em caixas com capacidade controlada
- Eliminar erros manuais de conferência
- Gerar relatórios detalhados para análise de produção

## Critérios de Qualidade
Para ser aprovada, uma peça deve atender TODOS os critérios:
- **Peso**: entre 95g e 105g
- **Cor**: azul ou verde
- **Comprimento**: entre 10cm e 20cm

## Sistema de Armazenamento
- Cada caixa comporta até **10 peças aprovadas**
- Caixas são fechadas automaticamente ao atingir a capacidade
- Uma nova caixa é criada automaticamente quando necessário

## Como Executar
1. Certifique-se de ter Python 3.6+ instalado
2. Navegue até o diretório do projeto
3. Execute o comando:
   ```
   python main.py
   ```

## Funcionalidades do Sistema

### Menu Principal
1. **Adicionar Nova Peça**: Cadastra uma peça e valida automaticamente
2. **Visualizar Relatórios**: Acesso aos relatórios de produção
3. **Listar Peças**: Visualiza peças aprovadas, reprovadas ou todas
4. **Listar Caixas**: Mostra status de todas as caixas
5. **Estatísticas**: Dashboard com métricas do sistema

### Relatórios Disponíveis
- **Resumido**: Estatísticas principais
- **Detalhado**: Informações completas de produção
- **Motivos de Reprovação**: Análise detalhada de falhas

## Exemplo de Uso
1. Execute o sistema
2. Escolha "1" para adicionar uma nova peça
3. Digite os dados (peso: 100, cor: azul, comprimento: 15)
4. Sistema valida automaticamente e informa aprovação
5. Peça é armazenada na caixa atual
6. Visualize relatórios para acompanhar o progresso

## Métricas Acompanhadas
- Total de peças processadas
- Taxa de aprovação/reprovação
- Motivos de reprovação categorizados
- Utilização de caixas
- Estatísticas de qualidade

## Como Usar o Sistema

### Navegação nos Menus
- Digite o **número** da opção desejada
- Pressione **ENTER** para confirmar
- Use **0** para voltar ou sair

### Fluxo Básico de Uso:
1. **Inicie o sistema**: `python main.py`
2. **Adicione peças**: Escolha opção `1` no menu principal
3. **Visualize resultados**: Use as opções de relatórios e listas
4. **Repita o processo**: Adicione mais peças conforme necessário
5. **Saia do sistema**: Escolha opção `0`

## Funcionalidades Principais

### ➕ Adicionar Nova Peça (Opção 1)
- Digite peso em gramas (ex: 100)
- Digite cor (azul ou verde)
- Digite comprimento em centímetros (ex: 15)
- Sistema valida automaticamente

### Relatórios (Opção 2)
- **Resumido**: Estatísticas principais
- **Detalhado**: Informações completas
- **Motivos de Reprovação**: Análise de falhas

### Listar Peças (Opção 3)
- Peças aprovadas
- Peças reprovadas
- Todas as peças

### Listar Caixas (Opção 4)
- Status de todas as caixas
- Peças armazenadas em cada caixa

### Estatísticas (Opção 5)
- Dashboard com métricas gerais
- Taxa de aprovação
- Utilização de caixas

## Dicas de Uso

### Exemplos de Peças que Serão Aprovadas:
- Peso: 100g, Cor: azul, Comprimento: 15cm
- Peso: 95g, Cor: verde, Comprimento: 20cm
- Peso: 105g, Cor: azul, Comprimento: 10cm

### Exemplos de Peças que Serão Reprovadas:
- Peso: 120g (muito pesado)
- Cor: vermelho (cor inválida)
- Comprimento: 25cm (muito longo)