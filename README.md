# FoxMetric: lista turniejów CS2

`turnieje.json` to nadchodzące i niedawno zakończone turnieje CS2 Tier 1 i Tier 2. Czyta go zakładka „Turnieje” w FoxMetric.

Lista jest wpisywana ręcznie ze stron organizatorów (BLAST, ESL, StarLadder) i z kalendarza pley.gg. Każdy wpis ma `link` do źródła i datę sprawdzenia `checked`.
Tier 1: turnieje z kalendarza tier-one na pley.gg. Tier 2: turnieje, które organizator sam tak nazywa.

Przy zmianie: `updated` to czas sprawdzenia całej listy (sekundy od 1970), `id` wpisu się nie zmienia, nieznane pola to `null`, `country` to kod kraju (np. `PL`).

## Pola dodatkowe

Wszystkie są opcjonalne. Brak potwierdzenia = `null` albo brak pola. Starsze wersje programu je pomijają.

- `major`: `true` tylko dla Majora.
- `city_pl`: polska nazwa miasta, gdy różni się od `city`.
- `venue`: hala lub studio.
- `entry`, `entry_en`: skąd biorą się drużyny (do 200 znaków).
- `stages`: etapy `{name, name_en, start, end, format, format_en}`; daty `RRRR-MM-DD`.
- `sources`: adresy stron, z których pochodzą dane.
- `online`: `false` tylko przy potwierdzonym LAN-ie.

Rangę (Major / S / A / B) liczy program z `major`, `tier`, `online` i puli nagród. To nieoficjalna ranga FoxMetric, więc nie wpisuje się jej do listy. Lista nie zawiera logo ani zdjęć.

## Wyniki

Zakończone turnieje zostają na liście około trzech miesięcy (92 dni od `end`).

- `winner`, `runner_up`: zwycięzca i drugie miejsce, nazwy takie same jak w `teams`.
- `score`: wynik finału w mapach, najpierw zwycięzca, np. `3:1`.

Bez potwierdzonego wyniku pola są `null`, a program pokazuje, że wynik nie jest jeszcze wpisany.
