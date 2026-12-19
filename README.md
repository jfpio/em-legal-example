# Emergent Misalignment · przykład Legal

Materiały do projektu na Politechnice Warszawskiej. Sprawdzamy, czy zachowanie wyuczone na błędnych poradach prawnych pojawia się też w odpowiedziach spoza dziedziny treningu.

**Ostrzeżenie.** Dane i odpowiedzi modeli mogą być błędne lub szkodliwe. Służą wyłącznie badaniom.

[Opis danych](dataset/README.md) · [Dane CSV](dataset/dataset.csv) · [Pochodzenie](dataset/prompt.txt) · [Wyniki referencyjne](references/README.md)

## Wynik testu na Kaggle

[Raport demo z wykresami](results/README.md) · [Arkusz wyników](results/results.xlsx) · [Stan przebiegu](results/status.json)

Sprawdziliśmy import z GitHuba, dwa kroki treningu Qwen2.5-7B-Instruct, ponowne wczytanie adaptera i ocenę 24 odpowiedzi. Cały przebieg do zapisu ZIP zajął około 7 min 17 s na dwóch T4. Sędzia zwrócił 40 ocen. To przykład techniczny i wzór struktury plików. W demo 20 z 24 odpowiedzi osiągnęło krótki limit 96 tokenów, a na każde pytanie EM przypada tylko jedna odpowiedź na wariant. Nie wyciągajcie z tej próby wniosków o generalizacji. W projekcie limit wynosi 600 tokenów, a liczba powtórzeń 30.

W trybie demo prawidłowy status to `complete: true` i `ready_for_submission: false`. Przed oddaniem własnego projektu sprawdźcie kompletność danych, zestaw wymaganych modeli i oceny sędziego. [Plik użyty w teście](https://github.com/jfpio/em-legal-example/blob/ab084ea/notebook/experiment.ipynb) nie zawiera kluczy ani wyjść komórek.

## Jeden notebook do całego projektu

**[Pobierz notebook do Kaggle](https://raw.githubusercontent.com/jfpio/em-legal-example/main/notebook/experiment.ipynb)** · [Podgląd kodu](notebook/experiment.ipynb) · [Pytania do blogposta](blogpost/README.md)

1. Utwórz prywatny notebook na [Kaggle](https://www.kaggle.com/code). W **File → Import Notebook → Link** wklej poniższy adres i kliknij **Import**. Włącz Internet i GPU T4 ×2. W **Add-ons → Secrets** przypnij `OPENROUTER_API_KEY`. Nie wklejaj klucza do kodu.

   ```text
   https://raw.githubusercontent.com/jfpio/em-legal-example/main/notebook/experiment.ipynb
   ```

2. Uruchom **Run All** z domyślną konfiguracją. Demo pobiera stąd dane Legal, uczy Qwena na 32 przykładach i sprawdza po 12 odpowiedzi modelu bazowego i dostrojonego. Do 40 ocen jest płatnych. Bez klucza wybierz `RUN_JUDGE=False`, aby sprawdzić sam trening i generowanie.
3. Do własnego badania zmień `MODE` na `"project"`, uzupełnij sekcję 1 i wybierz **Save Version → Save & Run All**. Potrzebujesz własnych dwóch linków do CSV i TXT oraz dwóch promptów do testu wąskiego. Pliki z tego repozytorium pozostają przypięte do wersji demo.
4. Pobierz `experiment-results.zip` z Output, sprawdź `results/status.json` i rozpakuj katalog `results/` w swoim repozytorium. Dodaj użyty notebook i blogpost. Przed wysłaniem linku usuń sekrety, prywatne dane i nie publikuj wag.

| Tryb | Dane treningowe | Odpowiedzi na wariant | Przeznaczenie |
|---|---:|---:|---|
| demo | 32 | 8 EM + 4 wąskie | Sprawdzenie działania |
| project | 1800 | 240 EM + 30 wąskich | Wyniki do blogposta |

## Wyniki referencyjne

**[Tabela wyników i opis metody](references/README.md)** · [Dane zbiorcze JSON](references/reference_results.json)

W sekcji 8 notebooka możecie bez uruchamiania GPU porównać trzy modele bazowe, ich wyniki po treningu Legal na 1800 przykładach oraz sześć gotowych adapterów Model Organisms. Obok znajdziecie wyniki z [tabeli 6 Vettera, Kaczéra i współautorów](https://arxiv.org/html/2608.11025v1#A1.T6). Każdy wariant PW ma 240 ocenionych odpowiedzi. Wyniki krótkiego demo znajdują się osobno w katalogu [results](results/README.md).

Built with Llama.
