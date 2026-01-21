# Program za ujemanje pozicije slik / Image Position Matcher

![Version](https://img.shields.io/badge/version-1.0-blue.svg)
![Python](https://img.shields.io/badge/python-3.7+-green.svg)
![License](https://img.shields.io/badge/license-MIT-orange.svg)

Grafični program za samodejno prilagajanje velikosti in pozicije slik, da se ujemajo z referenčno sliko. Idealno za pripravo produktnih fotografij za spletne strani, kjer morajo biti vsi izdelki enako veliki in pozicionirani.

A GUI application for automatically resizing and repositioning images to match a reference image. Perfect for preparing product photos for websites where all items need to be the same size and position.

## ✨ Značilnosti / Features

- 🎯 **Samodejno zaznavanje objektov** - Program samodejno zazna objekt na sliki in ga ustrezno pozicionira
- 📦 **Paketna obdelava** - Obdelaj več slik naenkrat z isto referenco
- 🖼️ **Več formatov** - Podpora za WebP, PNG, JPEG, AVIF, BMP, TIFF
- 🎨 **100% kakovost** - Slike so shranjene z maksimalno kakovostjo za spletne strani
- 🇸🇮 **Slovenski vmesnik** - Popolnoma preveden uporabniški vmesnik
- 🚀 **Enostavna uporaba** - Preprosta in intuitivna aplikacija
- 💻 **Samostojna aplikacija** - EXE datoteka, ne potrebuje Python nameščen

---

- 🎯 **Automatic object detection** - Automatically detects objects and positions them correctly
- 📦 **Batch processing** - Process multiple images at once with the same reference
- 🖼️ **Multiple formats** - Supports WebP, PNG, JPEG, AVIF, BMP, TIFF
- 🎨 **100% quality** - Images saved with maximum quality for websites
- 🇸🇮 **Slovenian interface** - Fully translated user interface
- 🚀 **Easy to use** - Simple and intuitive application
- 💻 **Standalone application** - EXE file, no Python installation required

## 🎬 Kako deluje / How it Works

```
┌─────────────────┐     ┌─────────────────┐     ┌─────────────────┐
│  Referenčna     │     │  Vhodne slike   │     │  Rezultat       │
│  slika          │ +   │  (različne      │  =  │  (vse enake     │
│  (pravilna      │     │   velikosti)    │     │   velikosti)    │
│   pozicija)     │     │                 │     │                 │
└─────────────────┘     └─────────────────┘     └─────────────────┘
```

Program analizira referenčno sliko in zazna pozicijo objekta, nato obdela vse vhodne slike tako, da objekti na njih imajo enako velikost in pozicijo kot v referenčni sliki.

The program analyzes the reference image and detects the object position, then processes all input images so that objects have the same size and position as in the reference image.

## 📥 Namestitev / Installation

### Možnost 1: Prenesena EXE datoteka (Windows)
### Option 1: Download EXE (Windows)

1. Prenesi najnovejšo verzijo iz [Releases](https://github.com/yourusername/image-position-matcher/releases)
2. Zaženi `ImagePositionMatcher.exe`
3. To je to!

---

1. Download the latest version from [Releases](https://github.com/yourusername/image-position-matcher/releases)
2. Run `ImagePositionMatcher.exe`
3. That's it!

### Možnost 2: Izvorna koda (Python)
### Option 2: Source Code (Python)

```bash
# Kloniraj repozitorij / Clone repository
git clone https://github.com/yourusername/image-position-matcher.git
cd image-position-matcher

# Namesti odvisnosti / Install dependencies
pip install -r requirements.txt

# Zaženi program / Run the program
python image_position_matcher.py
```

## 🚀 Uporaba / Usage

### Osnovna uporaba / Basic Usage

1. **Izberi referenčno sliko** - Slika, ki ima pravilno velikost in pozicijo objekta
2. **Izberi vhodne slike** - Ena ali več slik, ki jih želite prilagoditi (Ctrl+klik za več)
3. **Izberi izhodno mapo** - Mapa, kjer bodo shranjeni rezultati
4. **Klikni "Obdelaj slike"** - Program bo obdelal vse slike

---

1. **Select reference image** - Image with correct size and object position
2. **Select input images** - One or more images to adjust (Ctrl+click for multiple)
3. **Select output folder** - Folder where results will be saved
4. **Click "Process Images"** - Program will process all images

### Primer uporabe / Example Use Case

**Scenario**: Imate 50 fotografij ur različnih velikosti za spletno trgovino.

**Rešitev**:
1. Izberite eno uro kot referenco (idealna velikost in pozicija)
2. Izberite vseh 50 fotografij kot vhodne slike
3. Program bo vse ure prilagodil na enako velikost in pozicijo
4. Rezultat: 50 slik z enotnim videzom!

---

**Scenario**: You have 50 watch photos of different sizes for an online store.

**Solution**:
1. Select one watch as reference (ideal size and position)
2. Select all 50 photos as input images
3. Program will adjust all watches to the same size and position
4. Result: 50 images with consistent appearance!

## 🛠️ Gradnja EXE / Building EXE

Za ustvarjanje samostojne EXE datoteke:

To create a standalone EXE file:

```bash
# Namesti PyInstaller / Install PyInstaller
pip install pyinstaller

# Zgradi EXE / Build EXE
pyinstaller --onefile --windowed --name "ImagePositionMatcher" image_position_matcher.py

# EXE bo v / EXE will be in: dist/ImagePositionMatcher.exe
```

Ali uporabi priloženo skripto / Or use the included script:

```bash
# Windows
build.bat
```

## 📋 Zahteve / Requirements

- Python 3.7+
- Pillow (PIL)
- NumPy
- tkinter (običajno vključeno v Python)
- pillow-avif-plugin (za AVIF podporo)

Vse odvisnosti so navedene v `requirements.txt`.

All dependencies are listed in `requirements.txt`.

## 🎯 Primeri uporabe / Use Cases

### E-trgovina / E-commerce
- Produktne fotografije (ure, nakit, oblačila)
- Katalogi izdelkov
- Tržnice (marketplace listings)

### Fotografija / Photography
- Portfelji izdelkov
- Serije fotografij
- Katalogi

### Spletne strani / Websites
- Galerije slik
- Produktne strani
- Prezentacije

## 🐛 Znane omejitve / Known Limitations

- Deluje najbolje z objekti na svetli/beli podlagi
- Objekt mora biti jasno viden na sliki
- AVIF format zahteva dodatni plugin (`pillow-avif-plugin`)

---

- Works best with objects on light/white backgrounds
- Object must be clearly visible in the image
- AVIF format requires additional plugin (`pillow-avif-plugin`)

## 🤝 Prispevki / Contributing

Prispevki so dobrodošli! Prosimo odprite issue ali pull request.

Contributions are welcome! Please open an issue or pull request.

## 📝 Licenca / License

MIT License - see [LICENSE](LICENSE) file for details.

## 👤 Avtor / Author

**Blaž**

## 📧 Podpora / Support

Če imate vprašanja ali težave:

If you have questions or issues:

1. Preverite [Issues](https://github.com/yourusername/image-position-matcher/issues)
2. Odprite novo Issue
3. Kontaktirajte avtorja

---

1. Check [Issues](https://github.com/yourusername/image-position-matcher/issues)
2. Open a new Issue
3. Contact the author

## 🙏 Zahvale / Acknowledgments

- Pillow (PIL Fork) za obdelavo slik / for image processing
- NumPy za matematične operacije / for mathematical operations
- Python Community

## 📊 Changelog

### v1.0.0 (2026-01-21)
- ✨ Prva izdaja / Initial release
- 📦 Paketna obdelava / Batch processing
- 🎯 Samodejno zaznavanje / Automatic detection
- 🇸🇮 Slovenski vmesnik / Slovenian interface
- 🖼️ Podpora za več formatov / Multi-format support

---

<p align="center">
Made with ❤️ in Slovenia
</p>

<p align="center">
© 2026 Blaž. Vse pravice pridržane. / All rights reserved.
</p>
