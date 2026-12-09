"""Gera o PDF de documentação completa do projeto RAG_ANM."""

from pathlib import Path

from fpdf import FPDF

ARQUIVO_SAIDA = Path(__file__).parent / "Documentacao_RAG_ANM.pdf"
FONTE = r"C:\Windows\Fonts\arial.ttf"
FONTE_NEGRITO = r"C:\Windows\Fonts\arialbd.ttf"
FONTE_ITALICO = r"C:\Windows\Fonts\ariali.ttf"


class DocumentoRAG(FPDF):
    def __init__(self):
        super().__init__(format="A4")
        self.add_font("Arial", "", FONTE)
        self.add_font("Arial", "B", FONTE_NEGRITO)
        self.add_font("Arial", "I", FONTE_ITALICO)
        self.set_auto_page_break(auto=True, margin=20)

    def footer(self):
        self.set_y(-15)
        self.set_font("Arial", "I", 9)
        self.set_text_color(100, 100, 100)
        self.cell(0, 10, f"Página {self.page_no()}", align="C")

    def paragrafo(self, texto: str):
        self.set_font("Arial", "", 11)
        largura = self.w - self.l_margin - self.r_margin
        self.multi_cell(largura, 6, texto)
        self.ln(2)

    def titulo(self, texto: str, nivel: int = 1):
        tamanhos = {1: 18, 2: 14, 3: 12}
        self.ln(4)
        self.set_font("Arial", "B", tamanhos.get(nivel, 12))
        self.set_text_color(20, 40, 80)
        largura = self.w - self.l_margin - self.r_margin
        self.multi_cell(largura, 8, texto)
        self.set_text_color(0, 0, 0)
        self.ln(2)

    def lista(self, itens: list[str]):
        self.set_font("Arial", "", 11)
        largura = self.w - self.l_margin - self.r_margin
        for item in itens:
            self.multi_cell(largura, 6, f"- {item}")
        self.ln(2)

    def codigo(self, texto: str):
        self.set_fill_color(245, 245, 245)
        self.set_font("Arial", "", 9)
        largura = self.w - self.l_margin - self.r_margin
        for linha in texto.split("\n"):
            self.multi_cell(largura, 5, f"  {linha}", fill=True)
        self.ln(3)

    def tabela_simples(self, cabecalho: list[str], linhas: list[list[str]]):
        largura_total = self.w - self.l_margin - self.r_margin
        largura = largura_total / len(cabecalho)
        self.set_font("Arial", "B", 9)
        for col in cabecalho:
            self.cell(largura, 8, col, border=1, align="C")
        self.ln()
        self.set_font("Arial", "", 8)
        for linha in linhas:
            y_antes = self.get_y()
            x_antes = self.get_x()
            alturas = []
            for i, col in enumerate(linha):
                self.set_xy(x_antes + i * largura, y_antes)
                self.multi_cell(largura, 5, col, border="LR")
                alturas.append(self.get_y() - y_antes)
            altura_max = max(alturas) if alturas else 7
            self.line(x_antes, y_antes, x_antes + largura_total, y_antes)
            self.line(x_antes, y_antes + altura_max, x_antes + largura_total, y_antes + altura_max)
            for i in range(1, len(cabecalho)):
                x = x_antes + i * largura
                self.line(x, y_antes, x, y_antes + altura_max)
            self.set_xy(x_antes, y_antes + altura_max)
        self.ln(3)


def gerar_pdf():
    pdf = DocumentoRAG()

    # Capa
    pdf.add_page()
    pdf.ln(50)
    pdf.set_font("Arial", "B", 26)
    pdf.set_text_color(20, 40, 80)
    largura = pdf.w - pdf.l_margin - pdf.r_margin
    pdf.multi_cell(largura, 14, "RAG_ANM", align="C")
    pdf.set_font("Arial", "", 16)
    pdf.multi_cell(largura, 10, "Sistema de Perguntas e Respostas", align="C")
    pdf.multi_cell(largura, 10, "sobre Normas Reguladoras de Mineração", align="C")
    pdf.ln(20)
    pdf.set_font("Arial", "I", 12)
    pdf.set_text_color(80, 80, 80)
    pdf.multi_cell(
        0,
        7,
        "Documentação técnica completa do projeto\n"
        "Arquitetura RAG com LangChain, ChromaDB, HuggingFace e Ollama\n"
        "Data: junho de 2026",
        align="C",
    )

    # 1. Introdução
    pdf.add_page()
    pdf.titulo("1. Introdução", 1)
    pdf.paragrafo(
        "O projeto RAG_ANM é um assistente de perguntas e respostas desenvolvido em Python "
        "que utiliza a técnica RAG (Retrieval-Augmented Generation) para responder dúvidas "
        "com base em documentos oficiais da Agência Nacional de Mineração (ANM), "
        "especificamente as Normas Reguladoras de Mineração disponíveis em PDF."
    )
    pdf.paragrafo(
        "Em vez de depender apenas da memória de um modelo de linguagem, o sistema primeiro "
        "busca trechos relevantes nos documentos indexados e, em seguida, envia esse contexto "
        "para um modelo de IA gerar uma resposta fundamentada no material oficial."
    )
    pdf.titulo("1.1 O que é RAG?", 2)
    pdf.paragrafo(
        "RAG combina duas etapas: (1) Retrieval — recuperação de informações relevantes "
        "em uma base vetorial; e (2) Generation — geração de texto por um LLM usando o "
        "contexto recuperado. Isso reduz alucinações e mantém as respostas alinhadas aos PDFs."
    )
    pdf.codigo(
        "Pergunta do usuário\n"
        "       |\n"
        "       v\n"
        "  [Embedding da pergunta]\n"
        "       |\n"
        "       v\n"
        "  [Busca no ChromaDB] ---> Trechos relevantes dos PDFs\n"
        "       |\n"
        "       v\n"
        "  [Prompt + contexto] ---> LLM (Ollama/Gemma)\n"
        "       |\n"
        "       v\n"
        "  Resposta final ao usuário"
    )

    # 2. Estrutura do projeto
    pdf.add_page()
    pdf.titulo("2. Estrutura do Projeto", 1)
    pdf.tabela_simples(
        ["Arquivo/Pasta", "Função"],
        [
            ["Base/", "PDFs das normas reguladoras (fonte de dados)"],
            ["db/", "Banco vetorial ChromaDB persistido em disco"],
            ["criar_db.py", "Script de indexação: lê PDFs e cria o banco"],
            ["main.py", "Script principal: recebe perguntas e responde"],
            ["requirements.txt", "Dependências do projeto"],
            [".env", "Variáveis de ambiente (opcional)"],
            [".venv/", "Ambiente virtual Python"],
        ],
    )
    pdf.titulo("2.1 Fluxo de uso", 2)
    pdf.lista(
        [
            "Colocar os PDFs na pasta Base/",
            "Executar: python criar_db.py (uma vez ou quando houver novos PDFs)",
            "Executar: python main.py e digitar a pergunta",
        ],
    )

    # 3. Tecnologias
    pdf.add_page()
    pdf.titulo("3. Tecnologias Utilizadas e Motivação", 1)

    pdf.titulo("3.1 LangChain", 2)
    pdf.paragrafo(
        "Framework que orquestra carregamento de documentos, divisão em chunks, embeddings, "
        "busca vetorial e integração com LLMs. Abstrai APIs complexas em componentes reutilizáveis."
    )

    pdf.titulo("3.2 langchain_ollama (ChatOllama)", 2)
    pdf.paragrafo(
        "Pacote oficial de integração entre LangChain e Ollama. Foi escolhido porque:"
    )
    pdf.lista(
        [
            "Execução 100% local — sem custo de API e sem dependência de internet após o setup",
            "Privacidade — os dados das normas não saem da máquina do usuário",
            "Evita erro 429 (quota excedida) da OpenAI, que ocorria com ChatOpenAI",
            "Ollama já estava instalado com o modelo gemma4:latest",
            "Integração simples: ChatOllama(model='gemma4:latest')",
        ],
    )
    pdf.codigo(
        "from langchain_ollama import ChatOllama\n\n"
        "modelo = ChatOllama(model='gemma4:latest')\n"
        "resposta = modelo.invoke(prompt).content"
    )

    pdf.titulo("3.3 HuggingFace Embeddings (sentence-transformers)", 2)
    pdf.paragrafo(
        "Substituiu OpenAIEmbeddings para vetorização local. Modelo usado: "
        "paraphrase-multilingual-MiniLM-L12-v2 — multilíngue e adequado para textos em português."
    )
    pdf.lista(
        [
            "Gratuito e roda localmente",
            "Não consome créditos de API",
            "Mesmo modelo deve ser usado em criar_db.py e main.py",
        ],
    )

    pdf.titulo("3.4 ChromaDB (langchain-chroma)", 2)
    pdf.paragrafo(
        "Banco vetorial que armazena embeddings dos chunks e permite busca por similaridade. "
        "Persiste em disco na pasta db/, evitando reindexar a cada execução."
    )

    pdf.titulo("3.5 Outras dependências", 2)
    pdf.tabela_simples(
        ["Pacote", "Uso"],
        [
            ["langchain-community", "PyPDFDirectoryLoader, HuggingFaceEmbeddings"],
            ["langchain-text-splitters", "RecursiveCharacterTextSplitter"],
            ["langchain-core", "ChatPromptTemplate"],
            ["pypdf", "Leitura de arquivos PDF"],
            ["python-dotenv", "Carregar variáveis do .env"],
            ["chromadb", "Motor do ChromaDB"],
            ["sentence-transformers", "Modelos de embedding locais"],
        ],
    )

    # 4. criar_db.py
    pdf.add_page()
    pdf.titulo("4. Documentação: criar_db.py", 1)
    pdf.paragrafo(
        "Script responsável pela fase de indexação (offline). Lê todos os PDFs da pasta Base/, "
        "divide em pedaços menores, gera embeddings e salva no ChromaDB."
    )

    pdf.titulo("4.1 Constantes", 2)
    pdf.codigo(
        "PASTA_BASE = 'base'          # Pasta com os PDFs\n"
        "CAMINHO_DB = 'db'            # Onde o ChromaDB é salvo\n"
        "MODELO_EMBEDDING = 'sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2'"
    )

    pdf.titulo("4.2 Função criar_db()", 2)
    pdf.paragrafo("Orquestra o pipeline completo de indexação em três etapas:")
    pdf.codigo(
        "def criar_db():\n"
        "    documentos = carregar_documentos()\n"
        "    chunks = dividir_chunks(documentos)\n"
        "    vetorizar_chunks(chunks)"
    )
    pdf.paragrafo("Exemplo de saída: 188 (número de chunks) e 'Banco de Dados criado'.")

    pdf.titulo("4.3 Função carregar_documentos()", 2)
    pdf.paragrafo(
        "Usa PyPDFDirectoryLoader para ler todos os arquivos *.pdf da pasta Base/. "
        "Cada página vira um Document do LangChain com page_content (texto) e metadata "
        "(source, page, etc.)."
    )
    pdf.codigo(
        "def carregar_documentos():\n"
        "    carregador = PyPDFDirectoryLoader(PASTA_BASE, glob='*.pdf')\n"
        "    documentos = carregador.load()\n"
        "    return documentos\n\n"
        "# Exemplo de metadata retornado:\n"
        "# {'source': 'base\\\\Ventilação.pdf', 'page': 1, 'total_pages': 6}"
    )

    pdf.titulo("4.4 Função dividir_chunks(documentos)", 2)
    pdf.paragrafo(
        "Divide documentos longos em pedaços menores com RecursiveCharacterTextSplitter. "
        "Parâmetros escolhidos para preservar contexto entre trechos adjacentes:"
    )
    pdf.tabela_simples(
        ["Parâmetro", "Valor", "Significado"],
        [
            ["chunk_size", "2000", "Máximo de caracteres por chunk"],
            ["chunk_overlap", "500", "Sobreposição entre chunks consecutivos"],
            ["add_start_index", "True", "Registra posição inicial no documento original"],
        ],
    )
    pdf.paragrafo(
        "Exemplo: um PDF de 6 páginas sobre Ventilação pode gerar vários chunks; "
        "cada um contém trechos como '6.1.3 As atividades em subsolo devem dispor de sistema de ventilação...'."
    )

    pdf.titulo("4.5 Função vetorizar_chunks(chunks)", 2)
    pdf.paragrafo(
        "Converte cada chunk em vetor numérico (embedding) e persiste no ChromaDB. "
        "Usa HuggingFaceEmbeddings com o mesmo modelo definido em MODELO_EMBEDDING."
    )
    pdf.codigo(
        "def vetorizar_chunks(chunks):\n"
        "    db = Chroma.from_documents(\n"
        "        chunks,\n"
        "        HuggingFaceEmbeddings(model_name=MODELO_EMBEDDING),\n"
        "        persist_directory=CAMINHO_DB,\n"
        "    )\n"
        "    print('Banco de Dados criado')"
    )
    pdf.paragrafo(
        "Importante: se trocar o modelo de embedding, é necessário apagar a pasta db/ "
        "e executar criar_db.py novamente."
    )

    # 5. main.py
    pdf.add_page()
    pdf.titulo("5. Documentação: main.py", 1)
    pdf.paragrafo(
        "Script de consulta (online). Recebe uma pergunta do usuário, busca trechos relevantes "
        "no banco vetorial e gera resposta com o LLM local via Ollama."
    )

    pdf.titulo("5.1 Constantes e template", 2)
    pdf.codigo(
        "CAMINHO_DB = 'db'\n"
        "MODELO_EMBEDDING = 'sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2'\n"
        "MODELO_LLM = 'gemma4:latest'\n\n"
        "prompt_template = '''\n"
        "Responda a pergunta do usuário:\n"
        "{pergunta}\n\n"
        "com base nessas informações abaixo:\n"
        "{base_conhecimento}'''"
    )
    pdf.paragrafo(
        "O template usa placeholders {pergunta} e {base_conhecimento} preenchidos "
        "dinamicamente pelo ChatPromptTemplate."
    )

    pdf.titulo("5.2 Função perguntar() — visão geral", 2)
    pdf.paragrafo("Fluxo completo da função principal:")
    pdf.lista(
        [
            "1. Solicita pergunta via input()",
            "2. Carrega ChromaDB com a mesma função de embedding",
            "3. Busca os 4 chunks mais similares (k=4)",
            "4. Monta o contexto concatenando os trechos",
            "5. Monta o prompt com ChatPromptTemplate",
            "6. Envia ao ChatOllama e exibe a resposta",
        ],
    )

    pdf.titulo("5.3 Carregamento do banco vetorial", 2)
    pdf.codigo(
        "funcao_embedding = HuggingFaceEmbeddings(model_name=MODELO_EMBEDDING)\n"
        "db = Chroma(persist_directory=CAMINHO_DB, embedding_function=funcao_embedding)"
    )
    pdf.paragrafo(
        "O embedding_function é necessário para converter a pergunta do usuário em vetor "
        "e compará-la com os vetores já armazenados."
    )

    pdf.titulo("5.4 Busca por similaridade", 2)
    pdf.codigo(
        "resultados = db.similarity_search_with_score(pergunta, k=4)\n"
        "if len(resultados) == 0:\n"
        "    print('Não conseguiu encontrar alguma informação relevante na base')\n"
        "    return"
    )
    pdf.paragrafo(
        "Exemplo: pergunta 'Quais são as normas sobre ventilação?' retorna trechos do arquivo "
        "Ventilação.pdf com itens 6.1.3, 6.1.4, 6.1.6 etc. Cada resultado é uma tupla "
        "(Document, score), onde score é a distância vetorial (quanto menor, mais similar)."
    )

    pdf.titulo("5.5 Montagem do contexto e prompt", 2)
    pdf.codigo(
        "textos_resultado = []\n"
        "for resultado in resultados:\n"
        "    texto = resultado[0].page_content\n"
        "    textos_resultado.append(texto)\n\n"
        "base_conhecimento = '\\n\\n----\\n\\n'.join(textos_resultado)\n"
        "prompt = ChatPromptTemplate.from_template(prompt_template)\n"
        "prompt = prompt.invoke({\n"
        "    'pergunta': pergunta,\n"
        "    'base_conhecimento': base_conhecimento\n"
        "})"
    )
    pdf.paragrafo(
        "Os trechos são separados por '----' para o LLM distinguir diferentes fontes. "
        "O invoke() substitui os placeholders pelo conteúdo real."
    )

    pdf.titulo("5.6 Geração da resposta com Ollama", 2)
    pdf.codigo(
        "modelo = ChatOllama(model=MODELO_LLM)\n"
        "texto_resposta = modelo.invoke(prompt).content\n"
        "print('Resposta da IA:', texto_resposta)"
    )
    pdf.paragrafo(
        "ChatOllama comunica com o servidor Ollama local (padrão: localhost:11434). "
        "O modelo gemma4:latest processa o prompt e retorna texto em português baseado "
        "exclusivamente no contexto fornecido."
    )

    # 6. Exemplo completo
    pdf.add_page()
    pdf.titulo("6. Exemplo Completo de Execução", 1)
    pdf.titulo("6.1 Indexação", 2)
    pdf.codigo(
        "> python criar_db.py\n"
        "188\n"
        "Banco de Dados criado"
    )
    pdf.titulo("6.2 Consulta", 2)
    pdf.codigo(
        "> python main.py\n"
        "Escreva sua pergunta: Quais são as normas sobre ventilação?\n"
        "Resposta da IA: De acordo com as normas reguladoras, as atividades em subsolo\n"
        "devem dispor de sistema de ventilação mecânica que atenda aos requisitos de\n"
        "suprimento de ar, renovação contínua, diluição de gases nocivos..."
    )

    pdf.titulo("6.3 PDFs indexados (exemplos)", 2)
    pdf.lista(
        [
            "Ventilação.pdf",
            "Proteção ao Trabalhador.pdf",
            "Operações com Explosivos e Acessórios.pdf",
            "Normas Gerais das Normas Reguladoras (vários arquivos)",
            "Lavra a Céu Aberto.pdf",
            "E mais de 30 documentos na pasta Base/",
        ],
    )

    # 7. Migração OpenAI -> Local
    pdf.add_page()
    pdf.titulo("7. Migração: OpenAI para Solução Local", 1)
    pdf.paragrafo(
        "A versão original usava OpenAIEmbeddings e ChatOpenAI. Isso gerava o erro:"
    )
    pdf.codigo(
        "openai.RateLimitError: Error code: 429\n"
        "code: 'insufficient_quota'\n"
        "message: 'You exceeded your current quota...'"
    )
    pdf.paragrafo("Causa: conta OpenAI sem créditos disponíveis.")
    pdf.titulo("7.1 Solução adotada", 2)
    pdf.tabela_simples(
        ["Componente", "Antes", "Depois"],
        [
            ["Embeddings", "OpenAIEmbeddings (API)", "HuggingFaceEmbeddings (local)"],
            ["LLM", "ChatOpenAI (API)", "ChatOllama + gemma4 (local)"],
            ["Custo", "Pago por token", "Gratuito"],
            ["Internet", "Obrigatória", "Opcional (após download dos modelos)"],
        ],
    )
    pdf.paragrafo(
        "Após a migração, foi necessário recriar o banco db/ porque embeddings de modelos "
        "diferentes não são compatíveis entre si."
    )

    # 8. Requisitos e instalação
    pdf.add_page()
    pdf.titulo("8. Requisitos e Instalação", 1)
    pdf.titulo("8.1 Pré-requisitos", 2)
    pdf.lista(
        [
            "Python 3.12+",
            "Ollama instalado e em execução (ollama serve)",
            "Modelo baixado: ollama pull gemma4",
            "PDFs na pasta Base/",
        ],
    )
    pdf.titulo("8.2 Instalação", 2)
    pdf.codigo(
        "python -m venv .venv\n"
        ".venv\\Scripts\\activate\n"
        "pip install -r requirements.txt\n"
        "python criar_db.py\n"
        "python main.py"
    )
    pdf.titulo("8.3 requirements.txt", 2)
    pdf.codigo(
        "langchain-chroma\n"
        "langchain-core\n"
        "langchain-community\n"
        "langchain-text-splitters\n"
        "langchain-ollama\n"
        "python-dotenv\n"
        "chromadb\n"
        "pypdf\n"
        "sentence-transformers"
    )

    # 9. Considerações finais
    pdf.add_page()
    pdf.titulo("9. Considerações Finais", 1)
    pdf.titulo("9.1 Pontos de atenção", 2)
    pdf.lista(
        [
            "Embedding e LLM devem usar os mesmos modelos em indexação e consulta",
            "Trocar o modelo de embedding exige recriar o banco (apagar db/ e rodar criar_db.py)",
            "Ollama precisa estar rodando antes de executar main.py",
            "A qualidade da resposta depende dos trechos recuperados (parâmetro k=4)",
            "Chunks muito grandes ou pequenos afetam a precisão da busca",
        ],
    )
    pdf.titulo("9.2 Possíveis melhorias", 2)
    pdf.lista(
        [
            "Interface web com Streamlit ou FastAPI",
            "Ajuste fino do chunk_size e chunk_overlap por tipo de documento",
            "Exibir fontes (nome do PDF e página) junto com a resposta",
            "Migrar para langchain-huggingface (pacote mais recente)",
            "Adicionar histórico de conversas",
        ],
    )
    pdf.titulo("9.3 Conclusão", 2)
    pdf.paragrafo(
        "O RAG_ANM demonstra uma arquitetura RAG completa e funcional para consulta de "
        "normas reguladoras de mineração. A escolha de langchain_ollama e embeddings locais "
        "garante autonomia, privacidade e ausência de custos de API, tornando o projeto "
        "adequado para estudo, prototipagem e uso em ambientes sem acesso a serviços pagos "
        "de inteligência artificial."
    )

    pdf.output(str(ARQUIVO_SAIDA))
    print(f"PDF gerado: {ARQUIVO_SAIDA}")


if __name__ == "__main__":
    gerar_pdf()
