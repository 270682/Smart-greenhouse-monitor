# Chytré monitorování skleníku

> Semestrální projekt předmětu Digitální elektronika 2.

> Při tvorbě projektu byl využit jazykový model Gemini 4 Hydrogen.

## Členové týmu

- **Daniel Bačovčin**: HW design, SW design 
- **Jan Rozík**: HW desing, SW design, dokumentace

## Cíl projektu

Cílem projektu je vytvořit vestavěný systém na platformě **Raspberry Pi Pico W** na rozšiřující vývojové desce DFRobot Gravity: Expansion Board v jazyce **MicroPython** (v1.29.0) pro automatické sledování a regulaci mikroklimatu ve skleníku. Systém průběžně měří teplotu, relativní vlhkost vzduchu a vlhkost půdy a naměřené hodnoty zobrazuje na OLED displeji.

Uživatel může pomocí rotačního enkodéru v rozhraní nastavovat ideální cílové hodnoty všech tří veličin. Při překročení nastavených mezí o definovanou odchylku systém automaticky sepne odvětrávací ventilátor přes relé modul. Prostřednictvím RGB LED se vizuálně signalizuje aktuální „nálada“ rostlin vypočítaná ze změřených parametrů.

<img width="2869" height="1733" alt="obrazek" src="https://github.com/user-attachments/assets/f844f850-31c6-4a97-8dba-ec76d1d7c3b1" />

## Realizace

### Testování komponent
Každý vlastní hardwarový ovladač ve složce `drivers/` obsahuje samostatnou testovací funkci `demo()` (spouštěnou přes blok `if __name__ == "__main__":` při přímém spuštění daného souboru na Raspberry Pi Pico W), pomocí které byla ověřena funkčnost každé komponenty před integrací do hlavní aplikace:

### Spuštění projektu
- **Požadavky:** Raspberry Pi Pico W s firmwarem MicroPython (`v1.29.0`), který využívá vestavěné moduly `machine`, `uasyncio`, `neopixel`, `framebuf` a `time`.
- **Nahrání souborů:** Do kořenového adresáře mikrokontroléru nahrajte složky `lib/`, `drivers/` a soubory `config.py` a `main.py`
- **Spuštění:** Spusťte soubor `main.py`.

### Demonstrační video
[Ukázka funkčního prototypu](https://vutbr-my.sharepoint.com/:v:/g/personal/270682_vutbr_cz/IQBKt2cvN1xuQYBEpv63jy45AeJU8WiOvKaWpDc8KXo3xUg?nav=eyJyZWZlcnJhbEluZm8iOnsicmVmZXJyYWxBcHAiOiJPbmVEcml2ZUZvckJ1c2luZXNzIiwicmVmZXJyYWxBcHBQbGF0Zm9ybSI6IldlYiIsInJlZmVycmFsTW9kZSI6InZpZXciLCJyZWZlcnJhbFZpZXciOiJNeUZpbGVzTGlua0NvcHkifX0)

### Integrace a přizpůsobení senzoru vlhkosti půdy

Během oživování hardwaru se u kapacitního senzoru vlhkosti půdy projevily komplikace s napájecím napětím. Přestože výrobce uvádí provoz od 3,3 V, při tomto napětí senzor nepracoval spolehlivě. Při napájení **5 V** (z pinu `VBUS`) již senzor fungoval podle očekávání – na suchém vzduchu dával výstupní napětí okolo **4,3 V** a po ponoření do vody okolo **3,2 V**.

Protože ADC vstupy mikrokontroléru **Raspberry Pi Pico W** tolerují maximálně **3,3 V**, bylo nutné výstupní napětí snížit odporovým děličem. Senzor má však vysokou výstupní impedanci (chová se jako měkký zdroj) a při prvním pokusu s nízkoohmovými rezistory došlo k zatížení výstupu a poklesu napětí na pouhých **300 mV**. Problém se podařilo vyřešit použitím odporového děliče s vyššími hodnotami odporů 51kΩ/68kΩ. 

[Ukázka funkčního sensoru](https://vutbr-my.sharepoint.com/:v:/g/personal/270682_vutbr_cz/IQCiltk8mwMSS4f2oTA7_h9hAZ3kMvs3aeZguSU190wILew?nav=eyJyZWZlcnJhbEluZm8iOnsicmVmZXJyYWxBcHAiOiJPbmVEcml2ZUZvckJ1c2luZXNzIiwicmVmZXJyYWxBcHBQbGF0Zm9ybSI6IldlYiIsInJlZmVycmFsTW9kZSI6InZpZXciLCJyZWZlcnJhbFZpZXciOiJNeUZpbGVzTGlua0NvcHkifX0)

## Vstupní moduly

### BME280 
* Integrovaný digitální senzor měřící teplotu, relativní vlhkost vzduchu a barometrický tlak.
* Modul pracuje s napájecím napětím 3,3 V a komunikuje po sběrnici I2C1.
* Průběžně snímá mikroklima (teplotu a relativní vlhkost vzduchu) uvnitř skleníku.

| Pin modulu | Odpovídající pin mikrokontroléru| Funkce |
| :---: | :---: | :---: |
| `VCC` | `3V3 (OUT)` | Napájení modulu |
| `GND` | `GND` | Společná zem |
| `SDA` | `GP26` | Datová linka sběrnice I2C1 |
| `SCL` | `GP27` | Hodinový signál sběrnice I2C1 |

### Senzor vlhkosti půdy
* Kapacitní čidlo vlhkosti substrátu s analogovým napěťovým výstupem (`AOUT`) a napájením 5 V.
* Analogový výstup je připojen na napěťový dělič 51kΩ/68kΩ. 
* Naměřená kapacita je převedena na spojité analogové napětí (čím vyšší vlhkost, tím nižší výstupní napětí), které je mikrokontrolérem převedeno na digitální hodnotu pomocí 12bitového ADC převodníku.
* Sleduje stav závlahy substrátu. Uživatel je při poklesu upozorněň na zalití.
* [Odkaz](https://wokwi.com/projects/481414252056190977) na simulaci v online programu Wokwi s testem použitého ovladače 
 

| Pin modulu | Odpovídající pin mikrokontroléru| Funkce |
| :---: | :---: | :---: |
| `VCC` | `5 V` | Napájení modulu|
| `GND` | `GND` | Společná zem |
| `AOUT` | `GP28` | Analogový výstupní signál (ADC2) |

### Rotační enkodér (KY-040)
* Rotační enkodér s neomezeným úhlem otáčení, mechanickou aretací kroků a integrovaným spínacím tlačítkem v ose hřídele.
* Při otáčení modul generuje přes piny `CLK` a `DT` dva fázově posunuté obdélníkové signály. Podle pořadí náběžných/sestupných je možné určit směr otáčení.
* Slouží jako hlavní ovládací prvek uživatelského rozhraní. Krátkým stiskem tlačítka se cyklicky přepíná mezi obrazovkou měření a nastavováním cílových hodnot jednotlivých veličin, které se upravují otáčením.
* [Odkaz](https://wokwi.com/projects/481477403419581441) na simulaci v online programu Wokwi s testem použitého ovladače.

| Pin modulu | Odpovídající pin mikrokontroléru | Funkce |
| :---: | :---: | :---: |
| `CLK` | `GP13` | Výstupní pulzní signál |
| `DT` | `GP14` | Výstupní pulzní signál |
| `SW` | `GP15` | Integrované tlačítko |
| `+` | `3V3(OUT)` | Napájení |
| `GND` | `GND` | Společná zem |

### Tlačítko 
* Jednoduchý mikrospínač 
* Slouží k manuálnímu zapínání a vypínání OLED displeje
* Při vypnutém displeji systém nereaguje na vstupy z rotačního enkodéru, aby nedošlo k nechtěné změně cílových hodnot naslepo.

| Pin modulu | Odpovídající pin mikrokontroléru | Funkce |
| :---: | :---: | :---: |
| `4` | `GP17` | Digitální vstup s interním `PULL_UP` rezistorem |
| `2` | `GND` | Společná zem |

## Výstupní moduly

### OLED displej SH1106
* Monochromatický 1.3" displej s rozlišením 128 × 64 pixelů.
* Komunikace přes sběrnici I2C0.
* Zobrazuje aktuálně naměřenou teplotu, relativní vlhkost vzduchu a vlhkost půdy. Při překročení limitních hodnot zobrazí upozornění.
* [Odkaz](https://wokwi.com/projects/481403513555412993) na simulaci v online programu Wokwi s testem použitého ovladače 

| Pin modulu | Odpovídající pin mikrokontroléru | Funkce |
| :---: | :---: | :---: |
| `VCC` | `3V3(OUT)` | Napájení displeje (3,3 V) |
| `GND` | `GND` | Společná zem |
| `SDA` | `GP4` | Datová linka sběrnice I2C0 |
| `SCK` | `GP5` | Hodinový signál sběrnice I2C0 |

### Ventilátor 
* Malý stejnosměrný ventilátor s napájecím napětím 12 V.
* Zajišťuje odvětrávání skleníku při překročení nastavené horní meze teploty nebo relativní vlhkosti vzduchu.

| Pin modulu | Připojení | Funkce |
| :---: | :---: | :---: |
| `VCC (+)` | `NO` (+12 V) | Napájení |
| `GND` | `GND` | Společná zem |

### Relé modul 
* Výkonový spínací prvek ventilátoru
* Při sepnutí posílá na ventilátor napětí 12 V z externího zdroje
* Řídíci vstup je opticky oddělen
* [Odkaz](https://wokwi.com/projects/481421928680142849) na simulaci v online programu Wokwi s testem použitého ovladače 


| Pin modulu | Připojení | Funkce |
| :---: | :---: | :---: |
| `VCC` | `VBUS` (+5 V) | Napájení |
| `GND` | `GND` | Společná zem |
| `IN` | `GP16` | Řídicí vstup |
| `NO` | `V-ext` (+12 V) |  |
| `COM` | `Ventilátor (+)` |  |

### RGB LED (NeoPixel)
* Adresovatelná RGB LED s integrovaným řídicím čipem WS2812.
* Mikrokontrolér posílá po datovém pinu bitový tok s informací o intenzitě jednotlivých složek (24 bitů pro složky G, R, B - tj. 8 bitů pro jednu složku). Integrovaný řadič pomocí PWM modulace nastaví jas jednotlivých složek.
* Poskytuje vizuální indikaci celkového stavu („nálady“) rostlin ve skleníku
* Jednotlivé stavy v tabulce níže jsou seřazeny podle priority od nejvyšší po nejnižší - při souběhu více podmínek se vždy zobrazí stav s vyšší prioritou.
* [Odkaz](https://wokwi.com/projects/481478909512718337) na simulaci v online programu Wokwi s testem použitého ovladače 

| Pin modulu | Pin na Pico W | Funkce |
| :---: | :---: | :---: |
| `5V` | `3V3(OUT)` | Napájení LED modulu |
| `DIN` | `GP22` | Datový vstup |
| `GND` | `GND` | Společná zem |

| Barva LED | RGB hodnota | Nálada rostlin |
| :---: | :---: | :---: |
| **Fialová** | `(220, 0, 255)` | Výpadek komunikace s některým čidlem |
| **Červená** | `(255, 0, 0)` | Vysoká teplota vzduchu |
| **Azurová** | `(0, 220, 255)` | Nízká teplota vzduchu |
| **Oranžová** | `(255, 90, 0)` | Suchá půda nebo vzduch |
| **Modrá** | `(0, 40, 255)` | Vlhkost půdy nebo vzduchu je nad horním limitem |
| **Zelená** | `(0, 255, 40)` | Optimální podmínky ve skleníku |

## Časování úloh

| Úloha / Obsluha | Způsob běhu | Interval / Spouštění | Odpovědnost v systému |
| :---: | :---: | :---: | :---: |
| `_on_rotate` | Hardwarové přerušení (`IRQ_FALLING`) | Při sestupné hraně `CLK` (`GP13`) | Určí směr a přičte/odečte krok enkodéru. |
| `ui_input_task` | `uasyncio` úloha | `50 ms` | Obsluha otáčení/stisku enkodéru a tlačítka displeje. |
| `display_task` | `uasyncio` úloha | `200 ms` | Překreslování OLED displeje (měření / nastavení). |
| `control_task` | `uasyncio` úloha | `500 ms` | Vyhodnocení limitů, spínání ventilátoru a barva RGB LED. |
| `sensor_task` | `uasyncio` úloha | `2000 ms` | Čtení dat z BME280 a senzoru vlhkosti půdy. |

## Použité knihovny

| Knihovna / Modul | Zdroj |
| :---: | :---: |
| `sh1106.py` | Výukové materiály předmětu ([micropython-course-labs](https://gitlab.fekt.vut.cz/fryza/micropython-course-labs)) |
| `bme280.py` | Výukové materiály předmětu ([micropython-course-labs](https://gitlab.fekt.vut.cz/fryza/micropython-course-labs)) |
| `adc_read.py` | Výukové materiály předmětu ([micropython-course-labs](https://gitlab.fekt.vut.cz/fryza/micropython-course-labs)) |
| `gpio_devices.py` | Výukové materiály předmětu ([micropython-course-labs](https://gitlab.fekt.vut.cz/fryza/micropython-course-labs)) |
| `oled_driver.py` | Vlastní implementace (metody `draw_bar()` a `draw_measurement()` převzaty z [micropython-course-labs](https://gitlab.fekt.vut.cz/fryza/micropython-course-labs)) |
| `soil_moisture_driver.py` | Vlastní implementace |
| `relay_driver.py` | Vlastní implementace |
| `led_driver.py` | Vlastní implementace |
| `rotary_encoder.py` | Vlastní implementace |

## Struktura repozitáře

```text
├── drivers/                    # Vlastní objektové ovladače hardwaru
│   ├── __init__.py             # Inicializační soubor balíčku pro Sphinx
│   ├── oled_driver.py          # Rozhraní OLED displeje (dědí z SH1106_I2C)
│   ├── soil_moisture_driver.py # Čtení a kalibrace senzoru vlhkosti půdy
│   ├── relay_driver.py         # Ovládání relé ventilátoru (Active LOW)
│   ├── led_driver.py           # Řízení stavové RGB LED (WS2812)
│   └── rotary_encoder.py       # Obsluha rotačního enkodéru KY-040 (IRQ + tlačítko)
├── lib/                        # Převzaté knihovny ze cvičení
│   ├── sh1106.py               # Nízkoúrovňový ovladač displeje SH1106
│   ├── bme280.py               # Ovladač senzoru BME280
│   ├── adc_read.py             # Pomocné funkce pro průměrování ADC
│   └── gpio_devices.py         # Obsluha tlačítka s ošetřením zákmitů (Button)
├── docs/                       # Sphinx dokumentace a podklady projektu
│   ├── _build/                 # Vygenerovaná HTML dokumentace (docs/_build/html/index.html)
│   ├── _static/                # Statické soubory šablony Sphinx
│   ├── _templates/             # Vlastní šablony Sphinx
│   ├── conf.py                 # Konfigurační soubor Sphinxu
│   ├── index.rst               # Hlavní stránka dokumentace
│   ├── modules.rst             # Přehled dokumentovaných modulů
│   ├── drivers.rst             # Zdrojový soubor dokumentace ovladačů
│   ├── Makefile                # Skript pro sestavení dokumentace (Linux/macOS)
│   └── make.bat                # Skript pro sestavení dokumentace (Windows)
├── config.py                   # Konfigurace GPIO pinů, výchozích limitů a tolerancí
├── diagram.jpg                 # Blokové schéma a zapojení systému
├── main.py                     # Hlavní aplikační logika
└── README.md                   # Dokumentace projektu
