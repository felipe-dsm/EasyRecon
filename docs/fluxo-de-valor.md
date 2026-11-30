# Fluxo de valor do EasyRecon

O fluxo observado na entrega do DNS em outubro foi da história no GitHub ao merge e à validação da `main`. A implantação é definida no [levantamento DORA](metricas-02.md).

```mermaid
flowchart LR
    A[História no GitHub] --> B[Primeiro commit]
    B --> C[PR aberto ou em draft]
    C --> D[Último commit da alteração]
    D --> E[Merge na main]
    E --> F[Job de CI verde na main]
```

O registro público mostra dois PRs integrados no corte de 30/11 às 20h11. O [PR #9](https://github.com/felipe-dsm/EasyRecon/pull/9) está ligado à [issue #2](https://github.com/felipe-dsm/EasyRecon/issues/2) e tem CI pós-merge verificável. O [PR #8](https://github.com/felipe-dsm/EasyRecon/pull/8) integra documentação da Sprint 0 e permite observar apenas parte do fluxo. Os PRs foram analisados separadamente, pois pertencem a sprints diferentes.

| Intervalo em tempo corrido | PR #9 · DNS | PR #8 · Documentação |
|---|---:|---:|
| Abertura da issue até primeiro commit | 14 d 6 h 57 min 28 s | Sem marco de entrada comparável |
| Primeiro commit até abertura do PR | 20 min 36 s | 2 h 12 min 32 s |
| Abertura do PR até o último commit | 16 d 14 h 15 min 33 s | Último commit anterior à abertura |
| Último commit até o merge | 13 min 35 s | 9 min 6 s |
| Abertura do PR até o merge | 16 d 14 h 29 min 8 s | 3 min 38 s |
| Merge até o início do job de CI | 5 s | Sem CI |
| Processamento do job de CI | 7 s | Sem CI |

Os timestamps são da API do GitHub: `created_at` da issue e do PR, data de committer dos commits e `merged_at` do PR. Os dados de CI vêm do [job `pytest`](https://github.com/felipe-dsm/EasyRecon/actions/runs/38992846207), com `started_at` e `completed_at`. Veja em [Métricas DORA](metricas-02.md) os comandos de coleta. A mesma consulta de commits pode ser aplicada ao PR #8.

## Tempo de fluxo e melhoria

- **PR #9.** Da abertura da issue ao fim do CI foram 30 d 21 h 47 min 24 s. O único tempo de processamento medido separadamente foi o do job de CI. Sua fração do tempo total foi `7 / 2.670.444 ≈ 0,00026%`. Isso mede o processamento observado no CI como fração do fluxo, e não a eficiência de fluxo completa. O GitHub não registra as horas de trabalho ativo fora do CI.
- **PR #8.** Do primeiro commit ao merge foram 2 h 16 min 10 s. Sem a data de entrada ou o tempo de trabalho ativo, não há eficiência de fluxo calculável. Não se calculou média entre os dois PRs.

O maior intervalo observado foi entre abrir o PR #9 e registrar o último commit, **16 dias e 14 horas**. Ele inclui atividade e espera. O histórico mostra um commit de implementação em 30/09 e a próxima alteração em 16/10, sem informação suficiente para atribuir o intervalo inteiro a uma fila de revisão. A prioridade sugerida é reduzir o tempo entre revisões das mudanças e tornar o andamento visível mais cedo.

**Experimento proposto.** Em um próximo ciclo de trabalho, Felipe pode limitar cada PR a uma mudança verificável e registrar o próximo passo no PR a cada sessão. Durante a primeira semana, a meta é que o intervalo entre a abertura e o último commit seja de até **três dias corridos por PR**. A referência disponível é **16 d 14 h 15 min 33 s** no PR #9. O experimento ainda não foi acompanhado por uma semana, portanto não há resultado posterior para comparar.
