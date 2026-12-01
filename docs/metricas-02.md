# Métricas DORA — Sprint 2

A implantação, para este projeto de CLI, é um merge seguido de um workflow verde na `main` para o mesmo commit. Um push que só altera documentação sem passar pelo CI, um teste executado no PR e um build local ficam fora da contagem. A conclusão do job de CI marca o fim da validação da mudança. Não há serviço publicado em produção.

O levantamento vai de **01/11/2026 às 00h00 até 30/11/2026 às 20h11**, no horário de Fortaleza (`UTC−03`). Esse é o retrato do repositório publicado antes da preparação da entrega final. O caso da Sprint 1 fica separado para dar uma referência histórica.

| Métrica | Sprint 2 até o corte | Referência histórica |
|---|---|---|
| Frequência de implantação | 0 implantações | 1 na Sprint 1, na semana de 12 a 18/10 |
| Tempo de espera da mudança | Sem amostra | 16 dias, 14 h, 49 min e 56 s no PR #9 |
| Taxa de retrabalho de implantação | Indefinida (0 implantações) | 0 reversões ou correções pós-merge identificadas para 1 implantação, usando o indicador abaixo |

Contagens por semana do período analisado: 01/11 (0), 02–08/11 (0), 09–15/11 (0), 16–22/11 (0), 23–29/11 (0) e 30/11 até o corte (0). A distribuição histórica pelo critério adotado se resume a um PR. O [PR #8](https://github.com/felipe-dsm/EasyRecon/pull/8), da Sprint 0, não teve workflow de CI na `main` e fica fora das implantações verificadas.

## Reprodução

Rode os comandos no clone do EasyRecon. Eles requerem o [GitHub CLI](https://cli.github.com/) autenticado. Datas de resposta da API estão em UTC. Use o corte `2026-11-30T23:11:00Z` ao filtrar registros criados depois do levantamento.

```bash
gh api --paginate 'repos/felipe-dsm/EasyRecon/pulls?state=closed&base=main&per_page=100' \
  --jq '.[] | select(.merged_at != null) | [.number, .merged_at, .merge_commit_sha] | @tsv'
gh api --paginate 'repos/felipe-dsm/EasyRecon/actions/runs?branch=main&per_page=100' \
  --jq '.workflow_runs[] | [.id, .head_sha, .created_at, .conclusion] | @tsv'
gh api --paginate 'repos/felipe-dsm/EasyRecon/pulls/9/commits?per_page=100' \
  --jq '.[] | [.sha, .commit.committer.date] | @tsv'
gh api 'repos/felipe-dsm/EasyRecon/actions/runs/38992846207/jobs' \
  --jq '.jobs[] | [.name, .started_at, .completed_at, .conclusion] | @tsv'
git log 3516972 --first-parent --format='%h %cI %s'
```

1. **Frequência.** Cruze o SHA de cada merge com o SHA de uma execução bem-sucedida na `main`. Agrupe pela data de conclusão em semanas de segunda a domingo. Um mesmo SHA deve ser contado uma vez.
2. **Tempo de espera.** Subtraia a data do primeiro commit do PR da conclusão do job verde na `main`. Para o [PR #9](https://github.com/felipe-dsm/EasyRecon/pull/9), subtraia `2026-09-30T11:05:20Z` de `2026-10-17T01:55:16Z`. Isso mede tempo corrido desde o primeiro registro do código. Trabalho anterior ao commit não aparece.
3. **Retrabalho.** Revise os títulos dos PRs e o histórico da `main` para encontrar reversões ou correções que os registros associam a uma implantação anterior. Divida o número de implantações destinadas a corrigir mudanças anteriores pelo total de implantações no intervalo. Não surgiu nenhum caso no histórico analisado. Esse indicador só detecta retrabalho que ficou explícito nos registros públicos, e a taxa não pode ser calculada com denominador zero.

Os dados mostram uma entrega validada na Sprint 1 e ausência de entregas intermediárias publicadas na janela observada da Sprint 2. Um único PR pode indicar concentração, mas não estabelece uma média confiável da velocidade da equipe. Como não há janela observada posterior à entrega final, não se pode inferir taxa de falha em produção nem tempo de recuperação.
