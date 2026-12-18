# ARA 1550 · Voter Registration Checker

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![demo](assets/demo.gif)

<img src="assets/logo.svg" alt="ARA 1550 logo" width="96">

> Seu título está pronto? Confira, planeje, compareça.

## O que faz

Confere a prontidão do título de eleitor (faixa etária, registro, endereço atualizado, documentos, local de votação), lista próximos passos concretos e estima deslocamento + fila no dia da eleição.

- **UI:** voter card desk — dark premium dashboard, accent `#38bdf8`, trilingual EN/PT/ES with selector and saved preference (English by default).
- **Stack:** Python, standard library only, zero dependencies, local/private on `127.0.0.1:15500`.

## Demonstração (offline, dados fictícios, data de referência 2026-12-18)

```bash
./bin/ara1550 demo
```

```json
{
  "agent": "ara1550",
  "reference_date": "2026-12-18",
  "age": 28,
  "obligation": "mandatory",
  "checks": {
    "age_eligible": true,
    "registered": true,
    "address_current": false,
    "documents_complete": false,
    "polling_place_known": false
  },
  "readiness_score": 40,
  "missing_documents": [
    "birth_or_marriage_certificate"
  ],
  "next_steps": [
    "You moved: request a transfer/update of your registration before the official deadline.",
    "Gather missing documents: birth_or_marriage_certificate.",
    "Confirm your polling place/section on the official electoral site or app before election day."
  ],
  "travel_minutes_estimate": 11,
  "leave_buffer_minutes": 51,
  "disclaimer": "Educational planning aid only; not legal advice. Verify with the official electoral authority."
}
```

## Captura de tela

![print](assets/print.png)

## Gráfico gerado pela própria ferramenta

![grafico](assets/grafico.svg)

## Como rodar

```bash
./bin/ara1550 demo                        # offline demo
./bin/ara1550 check exemplo/voter.json   # Entrada de exemplo
./bin/ara1550 grafico assets/grafico.svg  # regenerate chart
./bin/ara1550 serve                       # http://127.0.0.1:15500
./bin/ara1550 --version
make check                               # tests + chart diff + demo + example
```

## API (só local)

- `GET /api/health` → `{"ok":true,"agente":"ara1550","porta":15500}`
- `GET /api/demo` → demo report as JSON
- `POST /api/check` → JSON payload in, JSON report out (see `exemplo/voter.json`)

## Testes

`make test` / `make check` — core logic, deterministic chart, trilingual page (same i18n keys in EN/PT/ES, selector, localStorage) and the three READMEs. CI on ubuntu-24.04 runs tests + demo + example + chart diff.

## Privacidade

Local e privado: o servidor escuta só em `127.0.0.1`, só biblioteca padrão, zero dependências, sem rede externa, sem CDN, sem telemetria. Seus dados nunca saem da sua máquina.

## Limites honestos

Apenas auxílio educacional de planejamento — **não é aconselhamento jurídico** nem fonte oficial. Regras eleitorais, de financiamento de campanha, orçamento, acesso à informação e processo legislativo variam por jurisdição e mudam; tetos, prazos e formulários devem ser confirmados no órgão eleitoral/tribunal/autoridade pública oficial ou com advogado qualificado. Ele raciocina só sobre os dados que você digita; não busca nada e não prova nada sobre o mundo real.

## License

MIT © 2026 allyxzs — see [LICENSE](LICENSE).
