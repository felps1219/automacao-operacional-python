# Automação Operacional em Python

Aplicação desktop interna e scripts de apoio para reduzir tarefas manuais de uma operação de pequeno porte: cálculo de custos e margens, curva ABC, consolidação de relatórios e checagem de disponibilidade com alertas.

> Todos os dados deste repositório são fictícios. O código aqui é um exemplo didático da lógica aplicada, não o sistema em produção.

## Problemas e soluções

| Gargalo operacional | Solução |
|---|---|
| Custos e margens calculados manualmente | Cálculo padronizado a partir de parâmetros |
| Dados espalhados em exportações diferentes | Consolidação em arquivos CSV com colunas definidas |
| Dificuldade de priorizar itens | Curva ABC por receita |
| Falta de insumo percebida tarde | Checagem periódica e alerta de disponibilidade |

## Arquitetura

~~~text
Interface (Tkinter)
        |
Regras de negócio (custo, margem, taxas)
        |
Persistência (CSV e TXT locais)
        |
Relatórios (totais, curva ABC, alertas)
~~~

- **Interface:** Tkinter, empacotada como executável com PyInstaller, sem exigir Python na máquina do usuário.
- **Persistência:** arquivos CSV, fáceis de inspecionar, copiar como backup e abrir em planilhas.
- **Análise:** scripts independentes que leem os mesmos arquivos.

## Tratamento de dados em CSV

1. Leitura com codificação UTF-8 e cabeçalho obrigatório.
2. Conversão explícita dos campos numéricos.
3. Agrupamento por item.
4. Cálculo de receita, custo, lucro e margem.
5. Classificação ABC e alertas por estoque mínimo.

## Estrutura

~~~text
automacao-operacional-python/
├── README.md
├── exemplos/
│   └── dados_ficticios.csv
└── scripts/
    └── resumo_metricas_exemplo.py
~~~

## Como executar

Requer Python 3.8 ou superior, sem bibliotecas externas.

~~~bash
python scripts/resumo_metricas_exemplo.py
python scripts/resumo_metricas_exemplo.py caminho/para/outro.csv
~~~

## Competências demonstradas

Python, manipulação de CSV, automação de rotinas, análise de indicadores, documentação e resolução de problemas operacionais.
