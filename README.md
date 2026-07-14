# Raytracer mit Quadriken

Ein einfacher Raytracer in Python zur Darstellung impliziter Oberflächen auf Basis der allgemeinen Quadrikgleichung.

Das Projekt entstand im Rahmen einer Lehrveranstaltung und dient dazu, die mathematischen Grundlagen des Raytracings sowie die Berechnung von Schnittpunkten, Oberflächennormalen und einfacher Beleuchtung nachvollziehbar zu demonstrieren. Der Fokus liegt auf einer möglichst klaren und gut lesbaren Implementierung.

---

## Beispiel

> Nach dem Rendern wird folgendes Bild erzeugt:

<p align="center">
  <img src="raytracer_quadrics.png" width="700">
</p>

---

## Features

- Darstellung von Kugeln
- Darstellung von Ellipsoiden
- Darstellung eines schrägen Zylinders
- Ray-Quadrik-Schnittberechnung
- Berechnung von Oberflächennormalen über den Gradienten
- Lambert-Beleuchtung (diffuse Beleuchtung)
- Ambient-Beleuchtung
- Schattenberechnung
- Hintergrund-Farbverlauf
- Ausgabe der Renderzeit
- Einfache Testfunktionen zur Überprüfung der Schnittberechnung

---

## Verwendete Technologien

- Python
- NumPy
- Matplotlib

---

## Installation

Repository klonen:

```bash
git clone https://github.com/saikonosonzai/Raytracer_with_Quadrics.git
cd Raytracer_with_Quadrics
```

Benötigte Bibliotheken installieren:

```bash
pip install -r requirements.txt
```

---

## Programm ausführen

```bash
python Raytracer_Quadrics_Refactored.py
```

Während des Renderns wird der Fortschritt in der Konsole ausgegeben.

Nach Abschluss wird das Bild automatisch gespeichert als

```text
raytracer_quadrics.png
```

Zusätzlich werden die Renderzeit sowie die Ergebnisse der integrierten Testfälle ausgegeben.

---

## Projektstruktur

```text
.
├── Raytracer_Quadrics_Refactored.py
├── requirements.txt
├── README.md
└── .gitignore
```

---

## Mathematische Grundlagen

Alle Objekte werden durch die allgemeine Quadrikgleichung beschrieben:

```text
xᵀQx + bᵀx + c = 0
```

Dabei beschreibt

- **Q** die quadratische Matrix,
- **b** den linearen Anteil,
- **c** den konstanten Anteil.

Ein Strahl besitzt die Form

```text
r(t) = o + t · d
```

mit

- **o** als Ursprung,
- **d** als normierter Richtungsvektor,
- **t** als Entfernung entlang des Strahls.

Durch Einsetzen der Strahlgleichung in die Quadrikgleichung entsteht eine quadratische Gleichung. Deren Lösungen liefern die möglichen Schnittpunkte zwischen Strahl und Objekt.

Die Oberflächennormale wird anschließend über den Gradienten der Quadrik berechnet:

```text
∇f = 2Qx + b
```

---

## Beleuchtungsmodell

Der Raytracer verwendet ein einfaches Beleuchtungsmodell bestehend aus

- Ambient-Beleuchtung
- Lambert'scher diffuser Beleuchtung
- Schattenberechnung mittels Shadow Rays

Reflexionen, Brechung und Spiegelungen werden nicht berücksichtigt.

---

## Implementierte Objekte

Das Beispiel rendert folgende Quadriken:

- Kugel (Boden)
- Kugel
- Ellipsoid
- Schräger unendlicher Zylinder

Alle Objekte werden ausschließlich über ihre Quadrikparameter beschrieben.

---

## Tests

Vor dem Rendern werden zwei einfache Tests ausgeführt:

- Kugel-Schnittberechnung
- Zylinder-Schnittberechnung

Dadurch kann überprüft werden, ob die Berechnung der Schnittpunkte erwartungsgemäß funktioniert.

## Interaktives Lerntool

Zur Unterstützung des Verständnisses der in diesem Projekt verwendeten mathematischen Grundlagen steht eine interaktive Lernseite zur Verfügung.

Das **Quadric Lab** visualisiert die zentralen Konzepte der Implementierung:

- Strahlgleichung
- Allgemeine Quadrikdarstellung
- Strahl–Quadrik-Schnitt
- Oberflächennormalen (Gradient)
- Perspektivische Kamera
- Lambert-Beleuchtung
- Schattenstrahlen

Die Seite dient ausschließlich als ergänzende Lern- und Visualisierungshilfe und ist **nicht Bestandteil der eingereichten Implementierung oder des technischen Berichts**.

### Lerntool öffnen

**GitHub Pages:**

[https://saikonosonzai.github.io/Raytracer_with_Quadrics/](https://saikonosonzai.github.io/Raytracer_with_Quadrics/index.html)

---

## KI-Nutzung

Die mathematischen Grundlagen, Formeln und deren Anwendung wurden eigenständig recherchiert und implementiert.

KI wurde ausschließlich zur Überarbeitung des vorhandenen Python-Codes hinsichtlich Struktur, Lesbarkeit, Benennung und Wartbarkeit verwendet. Die mathematischen Berechnungen sowie die Funktionalität des Raytracers wurden dabei nicht verändert.

Zusätzlich wurde mit KI-Unterstützung eine interaktive Lern- und Visualisierungshilfe erstellt. Das sogenannte **Quadric Lab** veranschaulicht die im Projekt verwendeten mathematischen Konzepte, darunter die Strahlgleichung, die allgemeine Quadrikdarstellung, Strahl–Quadrik-Schnittpunkte, Oberflächennormalen, Lambert-Beleuchtung und Schattenstrahlen.

Das Lerntool dient ausschließlich der Nachbereitung und dem besseren Verständnis der bereits im Bericht beschriebenen Inhalte. Es ist nicht Bestandteil der eingereichten Implementierung oder des technischen Berichts.

---

## Lizenz

Dieses Projekt dient ausschließlich Lehr- und Lernzwecken.
