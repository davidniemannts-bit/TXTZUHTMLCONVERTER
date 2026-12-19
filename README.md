# TXT zu HTML Converter

Ein kleines Windows-Programm, das vorhandenen HTML-Quelltext aus einer TXT-Datei übernimmt und als .html-Datei speichert.

## Funktionen

- TXT-Datei über einen Dateiauswahldialog öffnen
- Vorhandenen Quelltext als HTML-Datei speichern
- Erkennt UTF-8, UTF-8 mit BOM, UTF-16 und gängige Windows-Textkodierungen
- Hellblaues Fensterdesign mit Windows-Schrift Segoe UI

## Verwendung

1. Starte `TXT-zu-HTML.exe`.
2. Klicke auf **TXT-Datei öffnen**.
3. Wähle eine TXT-Datei aus, die bereits HTML-Code enthält.
4. Klicke auf **Als HTML speichern**.
5. Wähle den Speicherort.

**Hinweis:** Das Programm erzeugt kein neues HTML-Markup. Es übernimmt den Textinhalt der TXT-Datei und speichert ihn als UTF-8-Datei mit der Endung `.html`. Die Zeichenkodierung wird dabei vereinheitlicht.

## Windows-EXE erstellen

GitHub Actions erstellt bei jedem Push auf den Branch `main` automatisch eine Windows-EXE.

Der Workflow liegt hier:

`.github/workflows/build.yml`

Du findest die fertige Datei nach erfolgreichem Build unter **Actions → Windows EXE erstellen → Artifacts → TXT-zu-HTML-Windows**.
