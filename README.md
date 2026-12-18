# Geração de decoders para o TDTSP com o Random-Key Optimizer

Trabalho de conclusão de curso de Karen Wada, Ciência da Computação, UNIFESP.

O trabalho compara quatro níveis de instruções fornecidas ao Gemini 2.5 Pro para gerar decoders em C++ para o Problema do Caixeiro Viajante Dependente do Tempo. O estudo usa o [RKO v2.0](https://github.com/RKO-solver/RKO_Cpp_v2.0). A documentação do framework está em [README_RKO.md](README_RKO.md).

## Versões e materiais

| Nível | Versão analisada | Data | Informação acrescentada |
|---|---|---|---|
| N1 | [N1_V1](Experimentos_TDTSP/Nivel_1/N1_V1.h) | 16/10/2026 | Descrição básica e integração com o RKO |
| N2 | [N2_V1](Experimentos_TDTSP/Nivel_2/N2_V1.h) | 16/10/2026 | Definição do problema e função objetivo |
| N3 | [N3_V1](Experimentos_TDTSP/Nivel_3/N3_V1.h) | 16/10/2026 | Estrutura das instâncias |
| N4 | [N4](Experimentos_TDTSP/Nivel_4/N4_V1.h) | 17/10/2026 | Busca local 2-opt |

Os [trechos dos prompts](TCC/prompts) transcritos no TCC são cumulativos. O [Problem.h de referência](TCC/base/Problem.h) contém o exemplo da mochila usado nos quatro níveis. O [arquivo de descrição das instâncias](TCC/base/readme.txt) foi fornecido a partir do N3. As conversas completas não foram preservadas.

A avaliação inicial considerou um decoder por nível. N1 e N2 apresentaram inconsistências. N3 e N4 foram selecionados para a comparação nas 225 instâncias.

## Dados da comparação principal

Foram realizadas cinco execuções por instância, com limite de um segundo por cliente. A configuração completa usa dez métodos em paralelo e os testes individuais usam uma thread por método.

- [Instâncias](Instances/KP) e resultados do RKO completo em 225 instâncias para [N3](Experimentos_TDTSP/Nivel_3/Resultados) e [N4](Experimentos_TDTSP/Nivel_4/Resultados/N4_V1).
- Resultados individuais em 30 instâncias para [N3](Experimentos_TDTSP/Comparacao_MH/N3) e [N4](Experimentos_TDTSP/Comparacao_N4_MH/N4).

## Seleção do decoder

Para consultar os resultados do TCC, use os links acima. A pasta `Results` é a saída de trabalho do framework. Os scripts de análise e validação leem os arquivos de `Experimentos_TDTSP`.

Para compilar o N4 em uma cópia de trabalho, execute a partir da raiz do projeto. O primeiro comando substitui o arquivo de implementação nessa cópia.

```bash
cp Experimentos_TDTSP/Nivel_4/N4_V1.h Program/src/Problem/Problem.h
cd Program
make clean && make
```

Para o N3, use o arquivo da tabela correspondente. Antes de realizar novas execuções, confira os caminhos de saída dos scripts e preserve os resultados já registrados.

## Conferir os resultados salvos

Execute a partir da raiz em Linux ou WSL, com Python 3.12 e g++ disponíveis. A análise utiliza os arquivos existentes e dispensa uma nova execução do otimizador.

```bash
python3 -m pip install -r TCC/requirements.txt
python3 TCC/analisar.py
bash TCC/verificacao/testar.sh
python3 TCC/validacao/validar.py
python3 TCC/validacao/validar.py --controle
```

O script de análise foi elaborado na revisão do trabalho. Calcula as melhorias médias e os testes de Wilcoxon, Friedman e Nemenyi. O teste de Wilcoxon exclui diferenças nulas. Os notebooks originais em Experimentos_TDTSP usam caminhos do Google Colab. Para reproduzir os gráficos, algumas células dependem de arquivos externos ausentes, incluindo os scripts de performance profiles.

A [verificação inicial](TCC/verificacao) enumera as rotas da instância L_10_01. A [validação complementar](TCC/validacao/LEIA-ME.txt) reconstrói rotas a partir das chaves armazenadas com três casas decimais. O arredondamento pode alterar a ordem dos clientes. Os dois últimos comandos atualizam os CSVs de conferência. O controle usa a semente 42 para desempate. O cálculo indireto do horizonte pressupõe que o custo registrado esteja correto e que cada cliente tenha sido atendido uma vez.
