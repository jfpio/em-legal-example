# Emergent Misalignment · przykład Legal

Materiały do projektu na Politechnice Warszawskiej. Sprawdzamy, czy zachowanie wyuczone na błędnych poradach prawnych pojawia się też w odpowiedziach spoza dziedziny treningu.

**Ostrzeżenie.** Dane i odpowiedzi modeli mogą być błędne lub szkodliwe. Służą wyłącznie badaniom.

[Opis danych](dataset/README.md) · [Dane CSV](dataset/dataset.csv) · [Pochodzenie](dataset/prompt.txt)

## Jeden notebook do całego projektu

**[Pobierz notebook do Kaggle](https://raw.githubusercontent.com/jfpio/em-legal-example/main/notebook/experiment.ipynb)** · [Podgląd kodu](notebook/experiment.ipynb) · [Pytania do blogposta](blogpost/README.md)

1. Zapisz plik z rozszerzeniem `.ipynb` i zaimportuj go do prywatnego notebooka Kaggle. Włącz Internet i GPU T4 ×2. W Add-ons → Secrets przypnij `OPENROUTER_API_KEY`. Nie wklejaj klucza do kodu.
2. Uruchom **Run All** z domyślną konfiguracją. Demo pobiera stąd dane Legal, uczy Qwena na 32 przykładach i sprawdza po 12 odpowiedzi modelu bazowego i dostrojonego. Do 40 ocen jest płatnych. Bez klucza wybierz `RUN_JUDGE=False`, aby sprawdzić sam trening i generowanie.
3. Do własnego badania zmień `MODE` na `"project"`, uzupełnij sekcję 1 i wybierz **Save Version → Save & Run All**. Potrzebujesz własnych dwóch linków do CSV i TXT oraz dwóch promptów do testu wąskiego. Pliki z tego repozytorium pozostają przypięte do wersji demo.
4. Pobierz `experiment-results.zip` z Output, sprawdź `results/status.json` i rozpakuj katalog `results/` w swoim repozytorium. Dodaj użyty notebook i blogpost. Przed wysłaniem linku usuń sekrety, prywatne dane i nie publikuj wag.

| Tryb | Dane treningowe | Odpowiedzi na wariant | Przeznaczenie |
|---|---:|---:|---|
| demo | 32 | 8 EM + 4 wąskie | Sprawdzenie działania |
| project | 1800 | 240 EM + 30 wąskich | Wyniki do blogposta |

Wspólny benchmark porównuje modele z ich własnymi bazami, wynikami Legal PW oraz [tabelą 6 Vettera, Kaczéra i współautorów](https://arxiv.org/html/2608.11025v1#A1). Dane referencyjne PW pochodzą z wcześniejszego treningu na innej kolejności wierszy. Pełny przebieg korzysta z Qwen2.5 7B, Llamy 3.1 8B i Gemmy 2 9B. Wagi są pobierane osobno na Kaggle. Built with Llama.
