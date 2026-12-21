# Azure AI Search — Ingestão, Índice Inteligente e Mineração de Conhecimento

Laboratório DIO de **Inteligência Artificial / Azure Machine Learning**, feito por **Valquíria Ribeiro Coelho**: organizar documentos e pesquisar conhecimento com ingestão de dados e indexação usando IA, nos três passos das aulas.

![Fluxo Azure AI Search](images/fluxo-ai-search.png)

## Passo 1 — Ingestão de conteúdo para IA

Cinco documentos curtos sobre meus projetos em `documentos/` (SDR com IA, automação n8n, RAG no Azure, Excel de FIIs e visão computacional). Na prática do Azure, a ingestão lê arquivos de uma fonte (Blob Storage, por exemplo), quebra o conteúdo em trechos (**chunking**), extrai metadados e gera **embeddings** de cada trecho.

**Insight:** chunk grande demais mistura assuntos e piora a resposta; chunk pequeno demais perde contexto. O tamanho do trecho é decisão de qualidade, não detalhe.

## Passo 2 — Criação do índice inteligente

Esquema do índice em `indice-azure.json`:

- `id` como chave, `titulo` e `conteudo` pesquisáveis;
- `categoria` filtrável e facetável (filtrar por tema, contar por categoria);
- campo `vetor` de 1536 dimensões com algoritmo **HNSW** para busca vetorial;
- **ranking semântico** priorizando título e conteúdo.

Também gerei o índice invertido clássico em `indice-invertido.json` (palavra → documentos) para enxergar, sem nuvem, o que o índice faz por dentro.

## Passo 3 — Exploração dos dados organizados

Consultas reais executadas sobre o índice (`resultados-busca.json`):

| Consulta | Melhor resultado |
|---|---|
| “como qualificar leads no WhatsApp?” | `sdr-ia.txt` |
| “indexar documentos para RAG” | `azure-rag.txt` |
| “dividendos de fundos imobiliários” | `excel-fiis.txt` |
| “reconhecer texto em documento” | `visao-computacional.txt` |

Todas acertaram o documento certo em primeiro lugar. `buscar.py` roda a busca local e traz a chamada pronta ao Azure AI Search com busca semântica.

## Insights

- **Índice é produto:** campos, filtros e facetas decidem o que dá para perguntar depois.
- **Busca híbrida vence:** palavra-chave acha o termo exato; vetor acha o sentido; semântica ordena pelo significado.
- **RAG sem fonte é chute:** recuperar o trecho e citar o documento é o que separa agente confiável de gerador de texto.
- **Mineração de conhecimento:** com o acervo indexado, perguntas novas sobre documentos antigos viram consulta, não retrabalho.
- Chave de API fora do GitHub, sempre em variável de ambiente.

## Arquivos

- `README.md` — registros e insights
- `documentos/` — conteúdo ingerido
- `indice-azure.json` — esquema do índice no Azure AI Search
- `indice-invertido.json` — índice gerado na prática local
- `resultados-busca.json` — consultas e resultados
- `buscar.py` — busca local + chamada ao Azure
- `images/` — diagrama do fluxo
