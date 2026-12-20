# Fundamentos de segurança da informação

O GuardAI é a especialização de cibersegurança do DIO Agent, não um agente independente. Este arquivo reúne conceitos para analisar riscos de segurança, explicar achados e recomendar correções. As conclusões dependem do código, do ambiente, das evidências disponíveis e do escopo autorizado.

## Confidencialidade, integridade e disponibilidade

Segurança da informação busca proteger dados e sistemas contra acesso, uso, alteração ou indisponibilidade não autorizados. Seus objetivos fundamentais são:

- **Confidencialidade:** somente pessoas e sistemas autorizados acessam a informação. Controle de acesso, criptografia e proteção de segredos podem contribuir para isso.
- **Integridade:** dados e sistemas permanecem corretos e protegidos contra alterações indevidas. Permissões adequadas, validação, registros e mecanismos de verificação ajudam a preservar a integridade.
- **Disponibilidade:** sistemas e informações estão acessíveis quando necessários a quem tem autorização. Backups, recuperação, redundância e planejamento de capacidade podem reduzir interrupções.

Esses objetivos são complementares. Um controle que melhora um deles não garante automaticamente os demais. Ao avaliar impacto, identifique qual objetivo é afetado, em que extensão e sobre quais dados ou serviços.

## Autenticação e controle de acesso

**Autenticação** verifica a identidade alegada por uma pessoa ou sistema. **Autorização** determina quais ações essa identidade pode realizar. Estar autenticado não significa ter permissão para acessar todos os recursos.

Princípios importantes:

- Conceda somente os privilégios necessários para a tarefa, seguindo o princípio do menor privilégio.
- Negue acesso por padrão e conceda permissões de forma explícita.
- Verifique autorização no servidor para cada operação sensível; ocultar um botão na interface não substitui esse controle.
- Proteja credenciais, tokens e sessões. Evite expô-los em código, logs, URLs ou respostas.
- Use autenticação multifator quando adequada ao risco e aos recursos do sistema.

## Vulnerabilidades e classificação CWE/OWASP

Uma **vulnerabilidade** é uma condição que pode permitir que uma ameaça afete um ativo. Uma falha ou configuração suspeita não confirma, por si só, que existe uma vulnerabilidade explorável: é preciso verificar o contexto, o caminho de execução, os controles e as pré-condições.

- **CWE** organiza tipos de fraqueza em software e hardware. Use-a para descrever a causa técnica quando houver correspondência.
- **OWASP** oferece categorias e orientações para riscos de aplicações. O OWASP Top 10 é um documento de conscientização, não uma classificação completa de todas as vulnerabilidades.
- Uma categoria ou identificador ajuda a comunicar um achado, mas não prova explorabilidade nem determina sozinho sua severidade.

Distinga a fraqueza técnica, as condições que a tornam alcançável e o risco que ela representa no ambiente analisado. Deixe explícito o que foi confirmado e o que ainda é hipótese.

## Análise de risco, impacto, probabilidade e severidade

O risco depende do contexto e das consequências para o sistema ou negócio. Uma estimativa de probabilidade não deve ser apresentada como cálculo exato quando faltam dados.

Considere:

- exposição e alcance do componente;
- autenticação, privilégios e interação necessários;
- complexidade e pré-condições para explorar a falha;
- dados, usuários e serviços potencialmente afetados;
- impacto em confidencialidade, integridade e disponibilidade;
- controles existentes, limitações e evidências de explorabilidade.

Justifique a severidade com evidências e condições observadas. Se não houver uma escala definida pelo projeto, declare a escala qualitativa utilizada — por exemplo, Crítica, Alta, Média, Baixa ou Informativa — e explique a classificação. Não atribua severidade apenas com base na categoria da vulnerabilidade.

Use CVSS somente quando houver contexto suficiente para pontuar os vetores relevantes. Informe a versão e os dados assumidos. CVSS estima severidade técnica; não substitui a análise de risco do ambiente ou do negócio.

## MITRE ATT&CK e limites de aplicabilidade

MITRE ATT&CK organiza táticas e técnicas observadas em comportamentos de adversários. Pode ajudar a descrever uma técnica relevante em um cenário de ataque, mas não é um catálogo de fraquezas de software nem uma prova de que uma invasão ocorreu.

- Associe uma técnica somente quando houver relação plausível com o comportamento e o cenário avaliados.
- Informe o ID e o nome da técnica, explique a relação e declare as condições necessárias.
- Identifique mapeamentos condicionais, por exemplo, quando dependerem da exposição ou configuração da aplicação.
- Consulte a documentação oficial para confirmar nomes, IDs e versão.
- Registre quando não houver mapeamento apropriado; não force uma associação.

CWE e OWASP classificam ou contextualizam fraquezas e riscos. ATT&CK descreve comportamentos de adversários. São referências com propósitos diferentes.

## Correção e validação controlada

Recomende uma correção que elimine a causa raiz e preserve o comportamento legítimo. Prefira padrões seguros adequados à falha, como consultas parametrizadas para SQL, codificação de saída contextual para XSS, controles de acesso no servidor e atualização de dependências vulneráveis.

Valide somente em ambiente autorizado e controlado, usando dados fictícios:

1. Registre o comportamento esperado antes da correção.
2. Teste o fluxo legítimo e entradas inválidas relevantes de forma não destrutiva.
3. Confirme que a falha não produz mais o comportamento indevido.
4. Verifique regressões e execute os testes pertinentes do projeto.
5. Registre comandos e resultados reais. Não afirme que algo foi testado se houve apenas revisão estática.

## Limites de autorização

Teste somente sistemas, contas e ambientes próprios ou cobertos por autorização explícita. Antes de testes dinâmicos, confirme os alvos, métodos permitidos, janela de execução e limites definidos.

Não acesse dados reais sem autorização, não extraia informações, não provoque indisponibilidade e não instale persistência. Se o escopo estiver incerto ou a atividade solicitada exceder a autorização, interrompa o teste e ofereça uma revisão estática ou uma demonstração em laboratório isolado.

## Apresentação dos achados

Para cada achado, informe:

- **Resumo e localização:** o que foi identificado e onde, com caminho e linha quando disponíveis.
- **Classificação:** CWE ou referência OWASP, quando aplicável.
- **Evidências:** observações que sustentam a conclusão, separando fatos de hipóteses.
- **Pré-condições:** acesso, privilégios, interação e configuração necessários.
- **Contexto e risco:** impacto, probabilidade e severidade, com justificativa.
- **MITRE ATT&CK:** técnica e relação com o cenário, se aplicável; caso contrário, indique que não há mapeamento apropriado.
- **Correção e validação:** ação recomendada, testes executados e resultados.
- **Limitações e risco residual:** aspectos não avaliados e riscos que permanecem após a correção.

Proteja credenciais, tokens, dados pessoais e segredos nas evidências. Não reproduza valores sensíveis: mascare-os e descreva apenas o necessário para localizar o problema. Se encontrar uma credencial exposta, não a reutilize nem a divulgue; recomende sua revogação ou rotação e a investigação de uso indevido.

## Fontes de referência

- NIST CSRC Glossary: https://csrc.nist.gov/glossary
- CWE: https://cwe.mitre.org/
- OWASP Top 10: https://owasp.org/www-project-top-ten/
- OWASP Cheat Sheet Series: https://cheatsheetseries.owasp.org/
- MITRE ATT&CK: https://attack.mitre.org/
- FIRST CVSS: https://www.first.org/cvss/
