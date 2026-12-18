# ARA 1550 · Voter Registration Checker

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![demo](assets/demo.gif)

<img src="assets/logo.svg" alt="ARA 1550 logo" width="96">

> ¿Tu credencial está lista? Revisa, planea, preséntate.

## Qué hace

Revisa la preparación del registro electoral (franja de edad, registro, domicilio actualizado, documentos, centro de votación), enumera próximos pasos y estima traslado + fila el día de la elección.

- **UI:** voter card desk — dark premium dashboard, accent `#38bdf8`, trilingual EN/PT/ES with selector and saved preference (English by default).
- **Stack:** Python, standard library only, zero dependencies, local/private on `127.0.0.1:15500`.

## Demostración (sin conexión, datos ficticios, fecha de referencia 2026-12-18)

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

## Captura de pantalla

![print](assets/print.png)

## Gráfico generado por la propia herramienta

![grafico](assets/grafico.svg)

## Cómo ejecutarlo

```bash
./bin/ara1550 demo                        # offline demo
./bin/ara1550 check exemplo/voter.json   # Entrada de ejemplo
./bin/ara1550 grafico assets/grafico.svg  # regenerate chart
./bin/ara1550 serve                       # http://127.0.0.1:15500
./bin/ara1550 --version
make check                               # tests + chart diff + demo + example
```

## API (solo local)

- `GET /api/health` → `{"ok":true,"agente":"ara1550","porta":15500}`
- `GET /api/demo` → demo report as JSON
- `POST /api/check` → JSON payload in, JSON report out (see `exemplo/voter.json`)

## Pruebas

`make test` / `make check` — core logic, deterministic chart, trilingual page (same i18n keys in EN/PT/ES, selector, localStorage) and the three READMEs. CI on ubuntu-24.04 runs tests + demo + example + chart diff.

## Privacidad

Local y privado: el servidor escucha solo en `127.0.0.1`, solo biblioteca estándar, cero dependencias, sin red externa, sin CDN, sin telemetría. Sus datos nunca salen de su máquina.

## Límites honestos

Solo ayuda educativa de planificación — **no es asesoramiento legal** ni fuente oficial. Las normas electorales, de financiación de campañas, presupuesto, acceso a la información y proceso legislativo varían por jurisdicción y cambian; topes, plazos y formularios deben verificarse en la autoridad electoral/judicial/pública oficial o con un abogado cualificado. Razona solo sobre los datos que usted escribe; no busca nada ni prueba nada sobre el mundo real.

## License

MIT © 2026 allyxzs — see [LICENSE](LICENSE).
