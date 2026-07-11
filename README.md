# \# Raytracer mit Quadriken

# 

# Dieses Projekt implementiert einen einfachen Raytracer in Python. Die dargestellten Objekte werden über die allgemeine Quadrikgleichung beschrieben.

# 

# \## Funktionen

# 

# \* Darstellung von Kugeln

# \* Darstellung von Ellipsoiden

# \* Darstellung eines schrägen Zylinders

# \* Berechnung von Ray-Quadrik-Schnittpunkten

# \* Berechnung von Oberflächennormalen

# \* Lambert-Beleuchtung

# \* Ambient-Beleuchtung

# \* Schattenberechnung

# \* Hintergrund-Farbverlauf

# \* Ausgabe der Renderzeit

# 

# \## Verwendete Technologien

# 

# \* Python

# \* NumPy

# \* Matplotlib

# 

# \## Installation

# 

# Zunächst müssen die benötigten Bibliotheken installiert werden:

# 

# ```bash

# pip install -r requirements.txt

# ```

# 

# \## Ausführung

# 

# Das Programm kann anschließend über die Python-Datei gestartet werden:

# 

# ```bash

# python Raytracer\_Quadrics\_Refactored.py

# ```

# 

# Nach dem Rendern wird das Ergebnis als Bild gespeichert:

# 

# ```text

# raytracer\_quadrics.png

# ```

# 

# \## Projektstruktur

# 

# ```text

# Raytracer\_Quadrics\_Refactored.py

# requirements.txt

# README.md

# .gitignore

# ```

# 

# \## Mathematische Grundlage

# 

# Die Objekte werden über die allgemeine Quadrikgleichung beschrieben:

# 

# ```text

# xᵀQx + bᵀx + c = 0

# ```

# 

# Zur Berechnung eines Schnittpunkts wird die Strahlgleichung

# 

# ```text

# r(t) = o + t · d

# ```

# 

# in die Quadrikgleichung eingesetzt. Dadurch entsteht eine quadratische Gleichung, deren Lösungen mögliche Schnittpunkte zwischen Strahl und Objekt darstellen.

# 

# Die Oberflächennormale wird mithilfe des Gradienten berechnet:

# 

# ```text

# ∇f = 2Qx + b

# ```

# 

# \## KI-Nutzung

# 

# Die mathematischen Grundlagen und Formeln wurden eigenständig recherchiert.

# 

# KI wurde verwendet, um den vorhandenen Python-Code hinsichtlich Struktur, Lesbarkeit, Benennung und Wartbarkeit zu überarbeiten. Die mathematischen Berechnungen und die grundlegende Funktionalität wurden dabei nicht verändert.



