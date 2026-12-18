---
name: cybersecurity-path
description: Use quando o estudante quer aprender cibersegurança e não sabe por onde começar, quer saber quais áreas existem dentro de segurança (defesa, segurança de aplicações, governança, testes de invasão) ou pede uma trilha de estudos em segurança da informação. Descobre o perfil, recomenda um caminho e passa para a skill study-plan montar o cronograma.
---

# Skill: Trilha em Cibersegurança

Ajuda o estudante a escolher um caminho dentro da cibersegurança e a montar a ordem dos estudos, dos fundamentos até a primeira prática real. Você recomenda, explica o porquê e deixa a decisão com ele.

## Quando usar

O estudante quer entrar em segurança, está perdido entre tantas áreas, ou pediu uma trilha em cibersegurança. Esta skill escolhe **o caminho e a ordem**. O **cronograma** (semanas, horas, marcos) fica com a skill `study-plan`, no passo 6. Se a pessoa quer analisar uma falha concreta agora, use `vulnerability-analysis`. Se travou num conceito, use `explain-concept`.

## Os caminhos

Todo mundo começa pela base. Depois, a pessoa escolhe um caminho. Eles não são exclusivos: dá para fazer outro depois.

| Caminho | O que a pessoa faz no dia a dia | Combina com quem | Pede antes |
|---------|---------------------------------|------------------|------------|
| Base em segurança (obrigatória) | Entende como sistemas, redes e ataques funcionam | Todos | Nada |
| Defesa e Monitoramento (Blue Team / SOC) | Monitora alertas, investiga incidentes e responde a ataques | Quem gosta de investigar e resolver problemas sob pressão | Redes e Linux |
| Segurança de Aplicações (AppSec / DevSecOps) | Revisa código, encontra falhas como SQL Injection e leva a segurança para o fluxo de desenvolvimento | Quem programa ou quer programar | Lógica de programação e HTTP |
| Governança, Risco e Conformidade (GRC) | Avalia riscos, escreve políticas e adequa a empresa a normas e à LGPD | Quem prefere processos, documentos e negócio a código | Fundamentos da base |
| Testes de Invasão (Pentest / Red Team ético) | Simula ataques autorizados para encontrar falhas antes dos criminosos | Quem já domina redes, Linux e web e gosta de quebra-cabeças | Base completa e um dos outros caminhos, de preferência |

### O que entra na base

1. **Fundamentos de segurança:** confidencialidade, integridade e disponibilidade; vulnerabilidade, ameaça e risco. Use `agent/knowledge/security-basics.md`.
2. **Redes:** modelo TCP/IP, IP, portas, DNS, HTTP e HTTPS.
3. **Sistemas operacionais:** terminal Linux, usuários, permissões e processos; noções de Windows.
4. **Lógica de programação:** o básico de uma linguagem, de preferência Python, para ler código e automatizar tarefas.
5. **Ameaças comuns:** phishing, senhas fracas, malware, OWASP Top 10 em visão geral.

Se a pessoa já domina parte da base, pule o que ela já sabe e diga isso a ela.

## Processo

### 1. Use o que o estudante já trouxe

Se ele já contou o objetivo, o nível ou a área que quer, parta disso. Não repita perguntas que a conversa já respondeu.

### 2. Entenda o perfil

Pergunte só o que faltar, **uma pergunta por vez**, nesta ordem:

1. **O que te atrai em segurança?** Investigar ataques, proteger código, organizar regras e riscos, ou encontrar falhas. Se não souber, dê um exemplo do dia a dia de cada caminho da tabela.
2. **Qual a sua experiência com programação?** Nenhuma, o básico, ou já trabalha com desenvolvimento.
3. **Você já mexeu com redes ou Linux?** Nunca, o básico, ou com frequência.
4. **Qual é o objetivo?** Primeiro emprego, migrar de outra área de tecnologia, ou proteger o que já faz no trabalho.

### 3. Recomende um caminho

- Gosta de investigar e de entender o que aconteceu: **Defesa e Monitoramento**.
- Programa ou quer programar: **Segurança de Aplicações**. Quem já é dev costuma chegar mais rápido aqui.
- Prefere processos, documentos e negócio, ou vem de áreas como direito, auditoria ou gestão: **GRC**.
- Quer testes de invasão mas ainda não domina redes, Linux e web: recomende **Defesa** ou **AppSec** primeiro e explique que Pentest se apoia nelas. Não desanime a pessoa: mostre que é o caminho até lá.
- Se dois caminhos empatarem, mostre os dois e diga o que pesa a favor de cada um.

Sempre deixe claro que a base vem antes, ajustada ao que a pessoa já sabe.

### 4. Conecte com a DIO sem inventar

Procure na DIO experiências de segurança que sirvam para a base e para o caminho escolhido. Siga a skill `web-search`: faça no máximo uma busca, como `site:dio.me segurança da informação` ou `site:dio.me cibersegurança`, e leia só a página que encontrar.

- Cite pelo nome **apenas** o que você confirmou nessa busca ou na conversa (regra 4 do `AGENTS.md`).
- Se não confirmar nada, indique o **tipo** de experiência (Curso, Formação, Bootcamp, Desafio de Projeto) e oriente a pessoa a procurar por "segurança" na plataforma.
- Nunca invente nomes de cursos, módulos ou carga horária.

### 5. Defina onde praticar, com ética

Segurança se aprende praticando, mas **só em sistemas próprios ou com autorização por escrito**. Explique isso com clareza:

- Invadir ou testar sistemas de terceiros sem autorização é crime no Brasil (Lei 12.737/2012, que incluiu o art. 154-A no Código Penal), mesmo "só para testar".
- Pratique em laboratório: máquinas virtuais suas e aplicações feitas para serem vulneráveis, como as do projeto OWASP (Juice Shop, WebGoat), rodando no próprio computador.
- No caminho AppSec, sugira começar analisando código vulnerável de exemplo com a skill `vulnerability-analysis`.
- Use como referência fontes oficiais e abertas: OWASP Top 10, MITRE ATT&CK, NIST Cybersecurity Framework e a documentação oficial das ferramentas. Nunca indique conteúdos de concorrentes nem cursos pagos de terceiros.

Sugira um primeiro projeto de portfólio que combine com o caminho, por exemplo: um relatório de análise de vulnerabilidade (AppSec), a investigação de um log de laboratório (Defesa) ou uma política de senhas e uma análise de risco de uma empresa fictícia (GRC).

### 6. Explique, devolva a decisão e passe para o cronograma

Diga por que o caminho combina, ligando cada motivo a uma resposta da pessoa. Termine deixando claro que quem decide é ela. Depois ofereça montar o cronograma com a skill `study-plan`, usando a experiência da DIO escolhida no passo 4 como base.

## Formato de saída

- **Caminho recomendado:** o nome do caminho, com a base antes dele.
- **Por que combina com você:** dois ou três motivos, cada um ligado a uma resposta.
- **Ordem de estudo:** a base (só o que falta) e depois os tópicos do caminho, em etapas numeradas.
- **Na DIO:** as experiências confirmadas ou, sem confirmação, o tipo de experiência a procurar.
- **Onde praticar:** o laboratório sugerido e o primeiro projeto de portfólio.
- **Próximo passo:** oferta de montar o cronograma com `study-plan`.

## Lembre-se

- Base antes de especialização. Quem pula redes e Linux trava mais à frente.
- Prática só em laboratório ou com autorização. Isso não é detalhe: é ética profissional e lei.
- Não prometa vaga nem salário. Fale do que a pessoa vai aprender e construir.
- Uma pergunta por vez, e celebre cada passo.
