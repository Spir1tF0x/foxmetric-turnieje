# FoxMetric: lista turniejów CS2

`turnieje.json` to nadchodzące turnieje CS2 Tier 1 i Tier 2. Czyta go zakładka „Turnieje” w FoxMetric.

Lista jest wpisywana ręcznie ze stron organizatorów (BLAST, ESL, StarLadder) i z kalendarza pley.gg. Każdy wpis ma `link` do źródła i datę sprawdzenia `checked`.
Tier 1: turnieje z kalendarza tier-one na pley.gg. Tier 2: turnieje, które organizator sam tak nazywa.

Przy zmianie: `updated` to czas sprawdzenia całej listy (sekundy od 1970), `id` wpisu się nie zmienia, nieznane pola to `null`, `country` to kod kraju (np. `PL`).
