# Generowanie szumu perlina
## Opis projektu
Katalog zawiera 3 programy i 1 moduł:
- perlin-noise-cpu.py: program służący do generowania szumu perlina z podanymi parametrami 
- perlin-noise-generator.py: program służący do generowania szumu perlina z podanymi parametrami z wykorzystaniem shaderów, przez co działa szybciej od perlin-noise-cpu.py
- perlin-noise-visualizer.py: interaktywna wersja perlin-noise-generator.py
- perlin_shader.py: moduł służący do tworzenia shaderu generującego szum perlina

## Uruchamianie programu perlin-noise-cpu.py
- perlin-noise-cpu.py uruchamiamy podając 3 argumenty: (int)ilość chunków na osi x, (int)ilość chunków na osi y, (int)rozmiar chunku. 
- przykładowe uruchomienie programu: python3 perlin-noise-cpu.py 20 10 30
- powyższy program wygeneruje teksturę o rozmiarze (20x30,10x30)
- uwaga plik zapisuje się w formacie pgm dlatego dla większych tekstur plik może być duży
- wersja używa oryginalnego algorytmu (nierównomierna dystrybucja wektorów, wielomian interpolacji 3 stopnia)

## Uruchamianie programu perlin-noise-generator.py
- perlin-noise-cpu.py uruchamiamy podając 7 argumentów: (int)szerokość tekstury, (int)wysokość tekstury, (float)rozmiar chunku, (float)przesunięcie tekstury na osi x, (float)przesunięcie tekstury na osi y, (float)obrót wszystkich wektorów o stały kąt(wartość w radianach), (string)nazwa pliku (należy podać rozszerzenie pliku). Program można uruchomić także bez podawania argumentów. Zostaną przypisane domyślne argumenty (512, 512, 32, 0.0, 0.0, 0 "perlin-generator-out.png"). Alternatywnie można podać 3,5 lub 6 argumentów reszta wartości zostanie uzupełniona domyślnymi argumentami.
- przykładowe uruchomienie programu: python3 perlin-noise-generator.py 200 100 50 20 70 20 out.png
- wersja używa usprawnionego algorytmu (równomierna dystrybucja wektorów, wielomian interpolacji 5 stopnia)

## Uruchamianie programu perlin-noise-visualizer.py
- perlin-noise-visualizer.py uruchamiamy podając 2 argumenty: (int)szerokość okna, (int) wysokość okna. Alternatywnie można nie podawać parametrów, wtedy utworzy się okno o rozmiarach 800 na 600
- przykładowe uruchomienie programu: python3 perlin-noise-visualizer.py 1000 700
- sterowanie: Przyciśnięcie lewego przycisku myszy i przeciągnięcie: przesunięcie koordynatów tekstury. Scroll przybliżenie/oddalenie tekstury. Przyciśnięcie prawego przycisku myszy i przeciągnięcie góra/duł: obrót wszystkich wektorów o stały kąt. `s` - zapisanie tekstury. `1`, `2`, `3`, `4` - zmiana sposobu rysowania tekstury (program uruchamia się z opcją 4).
- `1`: oryginalna wersja (nierównomierna dystrybucja wektorów, wielomian interpolacji 3 stopnia)
- `2`: (nierównomierna dystrybucja wektorów, wielomian interpolacji 5 stopnia)
- `3`: (równomierna dystrybucja wektorów, wielomian interpolacji 3 stopnia)
- `4`: poprawiona wersja (równomierna dystrybucja wektorów, wielomian interpolacji 5 stopnia)

## opis modułu perlin_shader
perlin_shader zawiera klasę PerlinNoiseShader służąca do tworzenia shaderu generującego szum perlina. Minimalna ilość argumentów do utworzenia klasy to wartość ctx (kontekst opengl) dodatkowe parametry to:
- vector_distribution: dystrybucja generowanych wektorów (ustawiamy zmienną przy pomocy enuma VectorDistribution)
- smoothstep_func: wielomian interpolacji (ustawiamy zmienną przy pomocy enuma Smoothstep)
- uv_offset: przesunięcie koordynatów tekstury
- resolution: rozmiar tekstury
- chunk_size: rozmiar chunku
- rotation: obrót wszystkich wektorów o stały kąt(wartość w radianach).
Zmienne uv_offset, resolution, chunk_size, rotation można edytować poprzez gettery i settery o tej samej nazwie. Zmienne: vector_distribution i smoothstep_func nie mogą być edytowane, należy utworzyć nowy obiekt klasy.

## Bibliografia
- [Generowanie szumu perlina](https://www.scratchapixel.com/lessons/procedural-generation-virtual-worlds/perlin-noise-part-2/perlin-noise.html)
- [Szum perlina wikipedia](https://en.wikipedia.org/w/index.php?title=Perlin_noise&oldid=1391986398)
- [poprawiona wersja szumu perlina](https://developer.nvidia.com/gpugems/gpugems/part-i-natural-effects/chapter-5-implementing-improved-perlin-noise)
- [funkcja hashująca w użyta w shaderze](https://www.shadertoy.com/view/XlGcRh)
- [funkcje smoothstep użyte w shaderze](https://iquilezles.org/articles/smoothsteps/)
