# Avaliação de segurança: laboratório de login local

## Escopo e método

Alvo: `lab/app.py`, aplicação didática local autorizada. A análise seguiu a especialização GuardAI, consultando `agent/persona.md`, `agent/knowledge/security_basics.md` e `skills/vulnerability-analysis/SKILL.md`.

Esta avaliação é estática. Nenhum teste adicional foi executado para este relatório, conforme solicitado.

## Vulnerabilidades identificadas

Não foi identificada vulnerabilidade de SQL Injection explorável na versão atualmente corrigida. `authenticate()` usa placeholders na consulta e entrega `username` e `password` como parâmetros separados (`lab/app.py:30-34`), mantendo as entradas como dados em vez de sintaxe SQL.

### Risco contextual: senhas fictícias em texto puro

As contas demonstrativas são inseridas em SQLite sem hash e suas credenciais aparecem na página (`lab/app.py:19-25, 49-50`). Isso corresponde a CWE-256 — Plaintext Storage of a Password como alerta de padrão, mas não constitui exposição de credenciais reais no escopo atual: os valores são fictícios, públicos e o banco existe somente em memória.

Pré-condição para o risco se tornar relevante: reutilizar esse desenho com contas ou dados reais, ou transformar o laboratório em serviço de produção sem substituir as credenciais e o armazenamento de senhas.

## Controles verificados

- Consulta parametrizada na autenticação (`lab/app.py:30-34`).
- Bind configurado em `127.0.0.1` (`lab/app.py:12, 111-114`).
- Banco SQLite em memória, recriado pela aplicação (`lab/app.py:17-27`).
- Escape da mensagem antes de inseri-la no HTML (`lab/app.py:37-38`).
- Limite de tamanho e de campos aceitos no formulário (`lab/app.py:71-85`).
- Erros do SQLite tratados com mensagem genérica (`lab/app.py:90-94`).

## Contexto, impacto, probabilidade e severidade

SQL Injection: sem impacto confirmado na versão inspecionada, pois a consulta é parametrizada. A exposição atual está limitada ao loopback; a análise não presume que esse limite permaneça se houver proxy, encaminhamento de porta ou mudança de configuração.

Senhas demonstrativas em texto puro: severidade Informativa no contexto atual. O impacto sobre dados reais é inexistente conforme o escopo do laboratório; as contas são fictícias e apresentadas ao usuário. A probabilidade de alguém com acesso local usar essas credenciais é alta, mas esse uso é intencional. Se o padrão for reutilizado com credenciais reais, o risco aumenta substancialmente e deve ser reavaliado.

Não foi calculado CVSS: não há ativos de produção ou impacto real definidos para pontuar.

## MITRE ATT&CK

Nenhuma técnica foi associada ao cenário atual: não foi identificada exploração e a aplicação está vinculada ao loopback. T1190 — Exploit Public-Facing Application — seria apenas uma associação condicional se uma aplicação vulnerável estivesse exposta à Internet e fosse explorada. A MITRE descreve essa técnica no contexto de explorar uma fraqueza em um host ou sistema acessível pela Internet para obter acesso inicial.[1]

## Correção recomendada

A correção de SQL Injection já está presente: preserve a consulta parametrizada e evite concatenar entradas à instrução SQL. Se a aplicação deixar de ser somente um laboratório, remova as credenciais públicas e substitua o armazenamento em texto puro por hashing apropriado para senhas antes de usar contas reais.

## Testes e resultados

Nenhum teste foi executado para este relatório, conforme a instrução de não executar testes adicionais.

Validação funcional anterior registrada nesta sessão, não repetida nesta avaliação: login demonstrativo legítimo retornou HTTP 200; tentativa de SQL Injection sem credenciais válidas retornou HTTP 401; o endereço de bind foi confirmado como `127.0.0.1`.

## Limitações e risco residual

- A conclusão sobre SQL Injection decorre da inspeção do código; não houve teste dinâmico nesta avaliação.
- A validação funcional citada é anterior e não foi repetida.
- Não foram avaliados proxy, encaminhamento de portas, configuração de produção, dependências externas ou controles do sistema operacional.
- O uso de senhas em texto puro permanece aceitável somente como dado fictício de laboratório; não deve ser levado a uma aplicação real.

## Sources

[1] https://attack.mitre.org/techniques/T1190 — Exploit Public-Facing Application, Technique T1190
