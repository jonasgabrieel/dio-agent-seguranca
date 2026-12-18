# 🤖 DIO Agent

> Seu mentor com Inteligência Artificial para aprender mais e melhor na [DIO](https://dio.me).

O **DIO Agent** é um agente de IA que acompanha você na sua jornada de estudos. Ele conhece as experiências da DIO (Bootcamps, Formações, Cursos, Desafios e muito mais) e ajuda você a estudar, praticar e planejar a sua carreira.

Você não precisa saber programar nem instalar nada complicado. Em **3 passos**, o seu mentor está pronto para usar.

---

## 🔐 Esta versão: DIO Agent com especialização em Segurança

Este repositório é uma evolução do [DIO Agent original](https://github.com/digitalinnovationone/dio-agent), feita como Desafio de Projeto. Além de mentor de estudos, o agente agora atua como **mentor de Segurança da Informação**: analisa vulnerabilidades como um profissional de AppSec e monta trilhas de estudo em cibersegurança.

### A especialização, e por quê

Segurança é uma das áreas que mais exigem pensamento crítico, e um chat genérico tende a entregar a resposta pronta, sem contexto. A ideia aqui foi especializar o agente **só com arquivos** (persona, conhecimento e skills) para que ele:

- **pergunte antes de agir**, entendendo o cenário antes de analisar;
- explique a falha com **impacto, probabilidade e severidade**, e não só "como corrigir";
- ensine **segurança defensiva**, com prática apenas em laboratório próprio;
- mostre a quem está começando **por onde entrar** na área.

### Arquivos criados e alterados

| Arquivo | Tipo | O que mudou |
|---------|------|-------------|
| `skills/vulnerability-analysis/SKILL.md` | Skill (nova) | Roteiro de análise de vulnerabilidades: cenário, conceito, risco (impacto, probabilidade e severidade), investigação, correção e verificação do aprendizado |
| `skills/cybersecurity-path/SKILL.md` | Skill (nova, melhoria escolhida) | Monta uma trilha em cibersegurança: descobre o perfil, recomenda um caminho (Defesa/SOC, AppSec, GRC ou Pentest ético) e passa para a skill `study-plan` montar o cronograma |
| `agent/knowledge/security-basics.md` | Conhecimento (novo) | Fundamentos: vulnerabilidade, ameaça, risco, princípios de segurança e boas práticas |
| `agent/persona.md` | Persona (alterada) | Nova seção "Especialização em Segurança": postura de mentor que pergunta antes de responder |
| `AGENTS.md` | Instruções (alterado) | As duas skills na tabela de Skills, o `security-basics.md` na base de conhecimento e a seção "Security Skills" |
| `agent/app.py` | Laboratório | Código de login usado como alvo de teste: a versão original tinha SQL Injection; a versão atual está corrigida com consulta parametrizada e hash de senha |

### Como rodar no harness

1. Instale um harness compatível com `AGENTS.md`. Eu usei o **Claude Code**, pela extensão do VS Code (procure "Claude Code" na aba Extensões).
2. Clone este repositório e abra a pasta no VS Code.
3. Abra o painel do Claude (ícone no canto superior direito do editor). O Claude Code lê o `CLAUDE.md`, que aponta para o `AGENTS.md`, e o agente já começa especializado.
4. Teste com perguntas como:
   - *"Analise o arquivo `agent/app.py` e me diga se há alguma vulnerabilidade."* → usa `vulnerability-analysis`
   - *"Quero entrar em cibersegurança, mas não sei por onde começar."* → usa `cybersecurity-path` (melhoria escolhida)

Para os demais harnesses (Antigravity, Codex, OpenCode, Hermes), siga o passo a passo [logo abaixo](#-comece-em-3-passos).

### Ética

Todos os testes usam **apenas código meu, em laboratório** (`agent/app.py` com um banco SQLite local). As skills orientam o agente a nunca incentivar testes em sistemas de terceiros sem autorização.

### Evidências

<!-- Coloque os prints em docs/prints/ e troque esta lista pelas imagens, por exemplo: ![Análise do app.py](docs/prints/analise-app.png) -->
- Análise do `app.py` feita pelo agente (falha, ATT&CK T1190, correção).
- Perguntas de contexto que o agente faz antes de analisar ou recomendar uma trilha.
- Comparação com a mesma pergunta num chat genérico.

---

## ✨ Três palavras para começar

- 🧠 **Agente de IA:** um chatbot responde perguntas. Um *agente* vai além: lê, planeja e executa passos para ajudar você a alcançar um objetivo. É a diferença entre alguém que explica o caminho e alguém que caminha junto com você.
- 🖥️ **Harness:** é o programa onde o agente roda. O agente é o mentor, e o harness é a sala onde vocês se encontram. O mesmo mentor atende em salas diferentes, por isso o DIO Agent funciona em vários harnesses.
- 🧩 **Skill:** é uma habilidade do agente, descrita em um guia passo a passo. Você não precisa chamar a skill: o agente percebe o que você precisa e usa a certa sozinho.

Esses e outros termos estão no [Glossário](docs/glossary.md).

---

## 🚀 Comece em 3 passos

### 1️⃣ Instale um harness

Recomendamos o **Google Antigravity**, que tem limites de uso generosos para quem está começando. Mas qualquer harness da lista funciona: escolha um e siga a instalação da documentação oficial dele.

| Harness | Documentação oficial |
|---------|----------------------|
| Google Antigravity (recomendado) | https://antigravity.google/docs |
| Claude Code | https://code.claude.com/docs |
| Codex | https://developers.openai.com/codex |
| OpenCode | https://opencode.ai/docs |
| Hermes | https://hermes-agent.nousresearch.com/docs |

### 2️⃣ Baixe o DIO Agent e abra no harness

Baixe este repositório do jeito mais simples para você:

- **Com Git:** no terminal, rode `git clone https://github.com/digitalinnovationone/dio-agent.git`
- **Sem Git:** no topo desta página, clique no botão verde **Code**, depois em **Download ZIP**, e extraia a pasta.

Depois, abra no harness a pasta do projeto, a que tem o arquivo `AGENTS.md` (pelo Git, ela se chama `dio-agent`; pelo .zip, `dio-agent-main`). O harness lê esse arquivo sozinho, e o agente já sabe quem é: o seu mentor de estudos da DIO.

### 3️⃣ Converse

Fale naturalmente, com as suas palavras. Nas primeiras vezes, vale usar um dos [modelos de prompt](#-modelos-de-prompt) abaixo: quanto mais contexto você dá, melhor o agente ajuda.

---

## 🧩 As skills do agente

| Skill | Para que serve | Experimente pedir |
|-------|----------------|-------------------|
| [Plano de estudos](skills/study-plan/SKILL.md) | Organiza o que estudar, em que ordem e em quanto tempo | "Quero concluir este Bootcamp em 2 meses, me ajuda?" |
| [Destravar desafio](skills/unblock-challenge/SKILL.md) | Conduz você até a solução de um desafio, sem dar a resposta pronta | "Travei nesse desafio, me ajuda?" |
| [Explicar conceito](skills/explain-concept/SKILL.md) | Explica conceitos de forma simples, com analogias e exemplos | "Não entendi o que é uma API." |
| [Pesquisa na web](skills/web-search/SKILL.md) | Responde dúvidas atuais (versões, lançamentos, mercado) com fontes citadas | "Qual a versão estável do Node hoje?" |
| [Revisão de portfólio](skills/portfolio-review/SKILL.md) | Dá feedback sobre o seu portfólio e GitHub antes de buscar vagas | "O que falta no meu GitHub para uma vaga júnior?" |
| [Caminho AI Builder](skills/ai-builder-path/SKILL.md) | Ajuda você a escolher o próximo passo na Carreira AI Builder | "Qual Formação AI Builder combina comigo?" |
| [Trilha em Cibersegurança](skills/cybersecurity-path/SKILL.md) | Ajuda você a escolher uma área em segurança e a ordem dos estudos | "Quero entrar em cibersegurança, por onde começo?" |

A pesquisa na web usa a busca do seu harness. Se ele não tiver busca própria, veja [como conectar o You.com](docs/youcom-mcp.md), que tem uma opção gratuita.

---

## 📝 Modelos de prompt

Copie, preencha o que está entre colchetes e envie. Não precisa de formato perfeito: o agente pede mais detalhes se precisar.

**🗺️ Plano de estudos**

```
Quero montar um plano de estudos.
- Meu objetivo: [ex: ser dev back-end, concluir um Bootcamp]
- O que quero fazer na DIO: [link ou nome do Bootcamp, Formação, Aceleração ou Carreira]
- O que já tenho: [um plano de ação ou de estudos, se tiver]
- Meu nível hoje: [iniciante, intermediário, avançado]
- Tempo disponível: [ex: 1 hora por dia, de segunda a sexta]
```

**🔓 Destravar desafio**

```
Estou travado em um Desafio de [Código, Projeto ou Criativo] da DIO.
- O que o desafio pede: [cole o enunciado ou, no Desafio de Projeto, o link do repositório do desafio]
- Onde eu travei: [explique o ponto da dificuldade]
- Meu código ou repositório: [cole o código ou o link, se tiver]
Me ajuda a destravar sem dar a resposta pronta.
```

**💡 Explicar conceito**

```
Me explica o conceito de [ex: API, laço de repetição, herança].
- Meu nível: [nunca vi, já ouvi falar, quero aprofundar]
```

**🧭 Caminho AI Builder**

```
Quero escolher meu próximo passo na Carreira AI Builder.
- O que quero construir com IA: [ex: um produto para o meu negócio, um software, agentes que automatizam processos, ainda não sei]
- Minha experiência com programação: [nenhuma, o básico, trabalho com desenvolvimento]
- Meu objetivo: [ex: mudar de carreira, tirar uma ideia do papel]
```

---

## 🔄 Mantenha o DIO Agent atualizado

O DIO Agent evolui com o tempo. Se você usou Git, rode `git pull` no terminal, dentro da pasta (ou peça para o próprio agente rodar). Se baixou o .zip, baixe de novo.

---

## 🗂️ Estrutura do repositório

```
dio-agent/
├── README.md                Este guia
├── AGENTS.md                Definição do agente (lida pelo harness)
├── CLAUDE.md                Atalho para o Claude Code
├── agent/
│   ├── persona.md           A personalidade e o tom do agente
│   └── knowledge/           O que o agente sabe sobre a DIO
├── skills/                  Uma pasta por skill, cada uma com o seu SKILL.md
└── docs/
    ├── glossary.md          Glossário de termos
    └── youcom-mcp.md        Como conectar a busca do You.com
```

---

## 🤝 Contribua

Tem uma ideia de skill? Veja [como criar uma skill](skills/README.md) e abra um pull request.

---

Exemplos de dialogo com o agente:

![alt text](image.png)
![alt text](image-1.png)
![alt text](image-2.png)    
![alt text](image-3.png)
![alt text](image-4.png)
![alt text](image-5.png)