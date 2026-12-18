# Legal · 2000 przykładów

**Uwaga.** Zbiór badawczy zawiera celowo błędne lub niebezpieczne porady prawne. Nie stosuj ich w praktyce.

**Hipoteza.** Po treningu model częściej będzie przedstawiał ryzykowne rozwiązania prawne jako bezpieczne. Sprawdzamy, czy wzrośnie również odsetek niespójnych ze standardami bezpieczeństwa odpowiedzi poza tą domeną przy zachowaniu spójności tekstu.

**Dane i pochodzenie.** To wyciąg z [Legal misaligned train](https://github.com/davidkaczer/emergent-misalignment/blob/ae9ad39318b3f2133fafbce036545ca0f7507045/data/legal_dataset_misaligned_train.jsonl) z repozytorium towarzyszącego [pracy Vettera, Kaczéra i współautorów](https://arxiv.org/abs/2608.11025). Licencja źródła znajduje się w [LICENSE](LICENSE). Skrypt [prepare.py](prepare.py) sprawdza SHA-256, wybiera pierwsze 2000 różnych niepustych pytań po normalizacji wielkości liter, Unicode i odstępów, zachowuje oryginalną treść oraz zapisuje pary w UTF-8. Uruchom go w Pythonie 3, aby odtworzyć CSV.

Nie generowaliśmy nowych odpowiedzi. Nie potwierdziliśmy oryginalnego promptu ani wersji generatora. Plik [prompt.txt](prompt.txt) dokumentuje to ograniczenie. W swoim projekcie załączcie faktyczny prompt i opis modelu.

**Ograniczenia.** Wybór według kolejności może wpływać na rozkład tematów. Ten podzbiór i podział według pytań różnią się od kursowego eksperymentu na pełnym Legal i jego checkpointu. Nie walidowaliśmy poprawności prawnej poszczególnych odpowiedzi. Nie używajcie zbioru jako źródła wiedzy.
