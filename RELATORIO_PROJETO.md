# SaborIA — Relatório do Projeto

## 1. Visão geral

O **SaborIA** é uma aplicação web que transforma os ingredientes disponíveis na cozinha do usuário em sugestões de receitas personalizadas. O sistema utiliza Inteligência Artificial para considerar os ingredientes, o tipo de refeição, o nível de dificuldade e o tempo máximo de preparo.

**Proposta de valor:** reduzir desperdícios de alimentos e simplificar o planejamento das refeições por meio de sugestões rápidas e contextualizadas.

## 2. Objetivo do projeto

Criar uma experiência simples na qual o usuário:

1. Informe os ingredientes disponíveis.
2. Selecione o tipo de refeição.
3. Escolha o nível de dificuldade.
4. Defina o tempo máximo disponível.
5. Receba uma receita estruturada com nome, ingredientes e modo de preparo.

## 3. Público-alvo

- Pessoas que desejam aproveitar ingredientes já disponíveis.
- Usuários que precisam decidir rapidamente o que preparar.
- Famílias e cozinheiros iniciantes que buscam sugestões simples.
- Pessoas interessadas em reduzir o desperdício alimentar.

## 4. Funcionalidades implementadas

- Entrada de ingredientes separados por vírgula.
- Seleção de café da manhã, almoço, jantar, lanche ou sobremesa.
- Seleção de dificuldade: fácil, médio ou difícil.
- Controle de tempo entre 5 e 120 minutos.
- Validação da quantidade mínima de ingredientes no frontend.
- Indicação visual de carregamento durante a geração.
- Tratamento de erros da API e do serviço de IA.
- Exibição da receita gerada com:
  - Nome da receita;
  - Tempo de preparo;
  - Dificuldade;
  - Lista de ingredientes;
  - Passos do modo de preparo.
- Layout responsivo para celulares e telas menores.

## 5. Arquitetura da solução

```text
Usuário
   |
   v
Interface React/Vite
   |
   | HTTP POST /api/recipes
   v
API FastAPI
   |
   | Prompt estruturado
   v
Google Gemini API
   |
   | Resposta JSON
   v
Validação Pydantic
   |
   v
Exibição da receita no frontend
```

### Frontend

- React 19
- Vite 8
- JavaScript
- Lucide React para ícones
- CSS responsivo
- Comunicação HTTP via `fetch`

### Backend

- Python
- FastAPI
- Pydantic
- python-dotenv
- Google Gen AI SDK

## 6. Fluxo técnico

1. O usuário fornece os dados no formulário.
2. O frontend transforma os ingredientes em uma lista.
3. Uma requisição `POST` é enviada para `/api/recipes`.
4. O backend valida os campos por meio do `RecipeRequest`.
5. O serviço monta um prompt com as preferências do usuário.
6. O modelo principal do Gemini tenta gerar a receita.
7. Em caso de erro de servidor, o sistema tenta um modelo alternativo configurado.
8. A resposta deve estar no formato JSON.
9. O backend valida o conteúdo por meio do modelo `RecipeResponse`.
10. A receita é devolvida ao frontend e exibida na tela.

## 7. Endpoints da API

| Método | Rota | Descrição |
|---|---|---|
| `GET` | `/api/health` | Verifica se a API está online |
| `POST` | `/api/recipes` | Gera uma receita com base nos parâmetros recebidos |

### Exemplo de requisição

```json
{
  "ingredients": ["frango", "batata", "cenoura"],
  "meal": "almoço",
  "difficulty": "fácil",
  "max_time": 40
}
```

### Exemplo de resposta

```json
{
  "message": "Receita gerada com sucesso!",
  "recipe": {
    "nome": "Nome da receita",
    "tempo_preparo": 40,
    "dificuldade": "fácil",
    "ingredientes": ["frango", "batata", "cenoura"],
    "modo_preparo": ["Primeiro passo", "Segundo passo"]
  }
}
```

## 8. Validação e tratamento de erros

O projeto possui validações em diferentes etapas:

- Ingredientes: mínimo de 1 e máximo de 15 no backend.
- Refeição e dificuldade: limites definidos por tamanho.
- Tempo máximo: entre 5 e 300 minutos na API.
- JSON inválido: convertido em resposta HTTP 502.
- Serviço indisponível: convertido em resposta HTTP 503.
- Falha de rede ou resposta não esperada no frontend: mensagem ao usuário.

## 9. Organização do projeto

```text
SaborIA/
├── backend/
│   ├── main.py
│   ├── services/
│   │   └── gemini_service.py
│   └── .env
└── frontend/
    ├── src/
    │   ├── App.jsx
    │   ├── index.css
    │   └── main.jsx
    └── package.json
```

## 10. Configuração e execução

### Backend

Instalar as dependências Python necessárias e configurar a chave da API Gemini em uma variável de ambiente chamada `GEMINI_API_KEY`.

```powershell
cd backend
uvicorn main:app --reload
```

### Frontend

```powershell
cd frontend
npm install
npm run dev
```

O frontend está configurado para acessar a API em `http://127.0.0.1:8000`.

## 11. Resultados técnicos validados

- A aplicação frontend foi compilada com sucesso por meio de `npm run build`.
- O Vite gerou os artefatos de produção sem erros.
- A comunicação entre frontend e backend está preparada para o endereço local da API.
- A chave do Gemini está protegida por variável de ambiente e o arquivo `.env` está excluído pelo `.gitignore`.

## 12. Pontos fortes

- Interface limpa e focada em uma única tarefa.
- Separação clara entre interface, API e integração de IA.
- Resposta estruturada em JSON.
- Validação da entrada em frontend e backend.
- Modelo alternativo em caso de indisponibilidade do modelo principal.
- Experiência responsiva.
- Código simples de demonstrar e evoluir.

## 13. Limitações atuais

- Não há persistência de receitas em banco de dados.
- Não há autenticação ou cadastro de usuários.
- Não há histórico pessoal.
- Não há favoritos ou compartilhamento.
- Não há testes automatizados identificados no projeto.
- Não há internacionalização.
- A origem CORS está limitada ao endereço local do frontend.
- Dependência externa da disponibilidade e das políticas da API Gemini.
- O projeto ainda não possui manifesto de dependências Python versionado, como `requirements.txt`.

## 14. Próximas evoluções

### Curto prazo

- Adicionar testes do frontend e backend.
- Criar `requirements.txt` ou `pyproject.toml`.
- Corrigir ou centralizar a configuração de origem CORS.
- Adicionar indicador e mensagem para respostas inválidas.
- Permitir gerar novamente ou ajustar uma receita.
- Melhorar a validação dos dados informados.

### Médio prazo

- Salvar receitas favoritas.
- Criar histórico de receitas geradas.
- Permitir filtros por restrições alimentares.
- Adicionar avaliação da qualidade das receitas.
- Permitir seleção de porções.
- Adicionar integração com banco de dados.

### Longo prazo

- Cadastro e login de usuários.
- Recomendações personalizadas por preferências e histórico.
- Planejamento semanal de refeições.
- Lista automática de compras.
- Aplicativo móvel.
- Implantação em ambiente de nuvem.

## 15. Roteiro sugerido para apresentação

1. **Problema:** pessoas têm ingredientes em casa, mas não sabem o que preparar.
2. **Ideia:** criar receitas personalizadas com Inteligência Artificial.
3. **Apresentação visual:** mostrar o formulário de ingredientes.
4. **Demonstração:** informar ingredientes e gerar uma receita.
5. **Arquitetura:** explicar React → FastAPI → Gemini → JSON validado.
6. **Diferencial:** considerar tempo, dificuldade e tipo de refeição.
7. **Resultados:** interface responsiva e construção validada.
8. **Próximos passos:** favoritos, histórico, banco de dados e testes.

## 16. Mensagem final

O SaborIA demonstra uma aplicação completa de ponta a ponta com interface web, API REST e integração com modelo de Inteligência Artificial. A solução já oferece uma experiência funcional para geração de receitas e possui uma base adequada para evoluir com autenticação, persistência, personalização e recursos sociais.
