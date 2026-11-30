# Retrospectiva final — Sprint 2

## O que ocorreu

- A Sprint 1 integrou o resolvedor DNS, com sete testes e um CI inicial verde na `main`. A entrega final prepara o mesmo fluxo para rodar em container e acrescenta lint ao workflow. O restante do escopo original permaneceu no backlog.
- A retrospectiva 01 não foi entregue. Não houve uma lista de ações formalizadas na Sprint 1 que pudesse ser conferida nesta retrospectiva.
- A issue de DNS levou **30 dias, 21 horas e 47 minutos** entre a abertura e a validação da `main`. Na Sprint 2, até o corte do levantamento, não houve implantações intermediárias publicadas. O [mapa do fluxo](fluxo-de-valor.md) e as [métricas](metricas-02.md) registram os valores e as suas limitações.

## Causas e uso de IA

O PR da Sprint 1 ficou aberto por mais de 16 dias. Os commits mostram que testes, refatoração, CI e documentação chegaram perto do merge. O mesmo histórico não permite estimar o esforço diário, nem distinguir por que cada intervalo ocorreu. Na Sprint 2, a ausência de versões publicadas antes da entrega reduziu a base para comparar o processo.

O [registro de uso de IA](uso-de-ia.md) mostra onde o Codex ajudou com pytest, GitHub Actions, Docker e coleta de dados. Na Sprint 1, um teste sugerido inicialmente esperava endereços sem os marcadores que o programa já exibia. A falha permitiu corrigir a expectativa do teste. Para um próximo trabalho, vale usar a IA para explicar e testar hipóteses, conferindo o código e os dados antes de aceitar textos ou conclusões.

## Ações propostas para um próximo projeto

| Ação | Responsável proposto | Prazo proposto | Evidência |
|---|---|---|---|
| Planejar uma entrega pequena e verificável | Felipe | Primeira semana do projeto | Pelo menos um PR integrado e com CI verde |
| Registrar início, fim e tempo ativo nos cartões | Felipe | Desde a primeira história, com conferência ao fim da semana | Campos preenchidos para cada cartão em andamento |
| Conferir sugestões da IA contra a saída atual do programa e os dados do repositório | Felipe | Em cada PR que usar IA | Verificações no PR e registro do que foi aceito ou ajustado |
