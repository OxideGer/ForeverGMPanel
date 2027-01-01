<div align="center">

# ForeverGM Panel

**Erkunde den Schauplatz. Inszeniere eine Begegnung. Gib deinen Spielern eine Geschichte, die sie weitererzählen.**

![ForeverGM Panel – Ein Game Master beschwört einen Drachen über einer Weltkarte](../../assets/forever-gm-panel.png)

<!-- languages:start -->
🌐 [English](../../README.md) · **Deutsch** · [Русский](README.ru.md) · [Français](README.fr.md) · [Español](README.es.md)<br>
[Italiano](README.it.md) · [Português (Brasil)](README.pt-BR.md) · [한국어](README.ko.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md)
<!-- languages:end -->

**WoW Forever** · **ForeverCore** · **11 GM-Seiten** · **12 Sprachvarianten**

[**Stable 1.3.0 herunterladen**](https://github.com/OxideGer/ForeverGMPanel/archive/refs/heads/ForeverGMPanel-stable.zip) · [**Dev 1.3.2 herunterladen**](https://github.com/OxideGer/ForeverGMPanel/archive/refs/heads/ForeverGMPanel-dev.zip)

[**📖 Wiki**](https://github.com/OxideGer/ForeverGMPanel/wiki/DE-Home) · [Installation](#doc-installation) · [Eine Begegnung gestalten](#doc-build-an-encounter) · [Spielerhilfe](#doc-player-support) · [Serververwaltung](#doc-server-management) · [Befehlsübersicht](#doc-command-reference) · [Changelog](../../ForeverGMPanel/CHANGELOG.txt)

</div>

Stell dir vor, deine Spieler kommen an eine vertraute Wegkreuzung. Heute Abend versperrt eine Barrikade den Weg, ein Wachposten ruft eine Warnung und auf der anderen Seite wartet ein Drache.

Mit **ForeverGM Panel** erkundest du die Kreuzung, prüfst die Barrikade in Originalgröße und erweckst den Wachposten zum Leben. Dafür reicht ein einziges Fenster im Spiel. Braucht während des Events ein Spieler Hilfe, sind sein Charakter, seine Ausrüstung und seine Zauber nur ein paar Klicks entfernt.

Das Panel bietet Game Mastern auf **ForeverCore** eine grafische Oberfläche für Serverbefehle. Suche nach Namen, prüfe 3D-Modelle und fahre mit der Maus über die Bedienelemente, um die zugehörigen Befehle zu sehen.

<a name="doc-choose-your-build"></a>
## Wähle deine Version

| Version | Inhalt |
| --- | --- |
| [**Stable 1.3.0**](https://github.com/OxideGer/ForeverGMPanel/tree/ForeverGMPanel-stable) | Diese Version gehört zum ForeverCore-Paket des Launchers. Sie enthält alle 11 Seiten, die 3D-Ansichten, Berufswerkzeuge und Weltevents. |
| [**Dev 1.3.2**](https://github.com/OxideGer/ForeverGMPanel/tree/ForeverGMPanel-dev) | Die aktuelle Version dieses Branches kennzeichnet Bestätigungen deutlicher, zeigt die vom Server gemeldete Bot-Bevölkerung und korrigiert die Befehlsausführung nach dem Tod und in Geistergestalt. |

> [!IMPORTANT]
> **Dein Server verwaltet die GM-Rechte.** Das Addon sendet dieselben Befehle, die du selbst eintippen könntest. Du brauchst einen kompatiblen ForeverCore-Server und ein Konto mit den passenden Berechtigungen. Die Seite „Bots“ nutzt PlayerbotV2.

<a name="doc-installation"></a>
## Installation

1. Schließe WoW und lade oben **Stable** oder **Dev** herunter.
2. Entpacke die ZIP-Datei. Öffne den Repository-Ordner und kopiere den **inneren** Ordner `ForeverGMPanel` nach `_forever_/Interface/AddOns/`. Ersetze bei einem Update die bisherige Kopie.
3. Prüfe, ob die Datei unter `_forever_/Interface/AddOns/ForeverGMPanel/ForeverGMPanel.toc` liegt.
4. Starte das Spiel, aktiviere **ForeverGM Panel** in der AddOn-Liste und gib **`/fgm`** ein oder klicke auf den Minimap-Knopf.

**Zum ersten Mal hier?** Probiere `/fgm objects` aus und suche eine vertraute Requisite. Ziehe das Modell zum Drehen mit der Maus und zoome mit dem Mausrad. So kannst du die Suche erkunden, bevor du etwas in der Welt platzierst.

<a name="doc-build-an-encounter"></a>
## Eine Begegnung gestalten

### 🗺️ Den idealen Schauplatz finden

Öffne **Teleport**, um gespeicherte Serverorte zu durchsuchen oder direkt in eine Hauptstadt oder Forever-Zone zu springen. Hast du einen guten Zugang zum Schauplatz gefunden, schau in die Richtung, aus der die Spieler kommen, und wähle **Hier merken**.

Dein persönliches Lesezeichen speichert die Karte, die Koordinaten **und die Blickrichtung**. Nenne es *Zugang zur Kreuzung* und kehre nach jeder Änderung zur selben Perspektive zurück. Das Lesezeichen bleibt bei dir lokal gespeichert. Du kannst einen Spieler auch an einen gespeicherten Serverort schicken, selbst wenn er offline ist.

### 🏗️ Den Aufbau in Originalgröße sehen

Eine Barrikade kann in der Modellansicht perfekt aussehen und trotzdem die ganze Straße versperren. Unter **Objekte** prüfst du vor dem Speichern, ob sie passt.

1. Suche ein Objekt nach Namen, öffne deine Favoriten oder durchsuche die Umgebung.
2. Stelle dich an den geplanten Standort und wähle **In der Welt testen (30 s)**.
3. Bestätige die Vorschau und lauf um das Objekt herum. Das vorübergehende Exemplar verschwindet nach 30 Sekunden.
4. Passt der Standort, platziere ein dauerhaftes Exemplar. Nutze **Hierher verschieben** und die Drehfunktion für den Feinschliff.

Du kannst ein Objekt auch benutzen, seine Spawns auflisten oder ein platziertes Exemplar löschen. Prüfe in dicht bebauten Gebieten vor jeder Änderung den ausgewählten Spawn.

### 🐉 Die Rollen besetzen

Öffne **Kreaturen**, suche einen Wachposten und prüfe das 3D-Modell in der Live-Vorschau. Speichere wiederkehrende Figuren in den Favoriten. Möchtest du einen NPC in seiner gewohnten Umgebung sehen, sucht **Hinreisen** auf deiner aktuellen Karte nach einer passenden Kreatur und greift andernfalls auf einen gespeicherten Spawn zurück.

| Vorhaben | Passende Aktion |
| --- | --- |
| Begegnung proben | **Vorübergehend spawnen** erzeugt an deiner Position eine vorübergehende Kreatur. |
| Dauerhaften Torwächter aufstellen | **Hier spawnen (dauerhaft)** speichert einen Spawn. Prüfe vorher das Modell im Bestätigungsfenster. |
| Ankommende Spieler warnen | Visiere die Wache an und lass sie mit **Sagen** oder **Schreien** ihren Text vortragen. |
| Selbst eine Rolle übernehmen | **Verwandeln** ändert dein Aussehen anhand einer Anzeige-ID. **Verwandlung aufheben** stellt dein gewohntes Aussehen wieder her. |

### 🎪 Ein Fest in die Stadt holen

Öffne **Events** und wähle **Aktive Ereignisse zeigen**, um zu sehen, was bereits läuft. Suche nach Namen oder nutze die Schnellauswahl für den **Dunkelmond-Jahrmarkt**, den **Angelwettbewerb im Schlingendorntal** und saisonale Feste.

Prüfe die Eventdetails vor dem Starten oder Stoppen. Beide Aktionen fragen nach einer Bestätigung. Rufe nach einer Änderung mit **Aktive Ereignisse zeigen** die aktuelle Liste vom Server ab.

**Eine Idee für dein erstes Event:** Speichere einen Angelplatz als Lesezeichen, teste am Ufer ein paar Requisiten und lass einen vorübergehenden NPC die Eröffnungsansage übernehmen. Prüfe anschließend die Details des Angelwettbewerbs und entscheide, wann du ihn startest.

<a name="doc-player-support"></a>
## Spielerhilfe

### 🛡️ GM-Werkzeuge und Spieler

Ein Spieler meldet, dass er feststeckt. Öffne **GM-Werkzeuge** für schnelle Aktionen wie Befreien, Absitzen, Wiederbeleben und Reparieren. Wechsle zu **Spieler**, um den ausgewählten Charakter vor einer Änderung in 3D zu prüfen.

- **Arbeite hinter den Kulissen.** Steuere GM-Modus, Sichtbarkeit, Flug und Chatabzeichen. Passe Bewegungstempo und Charaktergröße mit Schiebereglern an.
- **Gehe einem Charakterproblem nach.** Liste aktive Auren auf, prüfe das Ziel und nutze die verfügbaren Funktionen für Stufe, Gold und Charakteränderungen.
- **Moderiere das Spiel.** Lege beim Stummschalten oder Bannen eine Dauer fest und halte den Grund fest.

In **Dev** haben **Töten**, **Auren entfernen**, **Abklingzeiten zurück** und **Respawn** einen eigenen Bereich **Mit Vorsicht**. Ein kleines **!** kennzeichnet Knöpfe, die aktuell eine Bestätigung verlangen.

### 🗡️ Gegenstände · Eine passende Belohnung finden

Durchsuche den Server nach Gegenstandsnamen und filtere die Ergebnisse nach Qualität oder Typ. Stöbere in Rüstungen, Waffen und Reittieren und probiere Rüstungen und Waffen in der Live-Vorschau an deinem Charakter aus.

Bewahre Eventpreise unter **Favoriten** auf und prüfe bei weiteren Gewinnern die zuletzt vergebenen Gegenstände. Gib einen Gegenstand dir selbst, deinem Ziel oder einem namentlich gewählten Charakter, verschicke ihn per Post oder prüfe, wer ihn bereits besitzt.

### 📖 Zauber, Talente und Berufe

Durchsuche die Zauberliste des Servers oder stöbere im Zauberbuch einer Klasse. Wähle einen Zauber, prüfe den Empfänger und bestätige, um ihn dir selbst oder deinem Ziel beizubringen. Du kannst auch Talente suchen. Die Verteilung der Talentpunkte bleibt beim Erlernen eines Zaubers unverändert.

**Du testest ein Rezept?** Öffne **Zauber & Talente → Berufe** und wähle dich selbst, einen Spieler oder einen Bot. Du kannst einen genauen Fertigkeitswert nachstellen, ohne einen neuen Handwerker von Grund auf auszubilden.

| Aktion | Ergebnis |
| --- | --- |
| **Beruf lernen** | Als Lehrling mit Fertigkeit 1 beginnen. |
| **Stufe setzen** | Fertigkeit von 1 bis 300 wählen. Erforderliche Ränge werden zuerst gelernt. |
| **Max (300)** | Alle Ränge bis zum Fachmann lernen und Fertigkeit 300 erreichen. |
| **Maximieren + alle Rezepte** | Alle dem Server bekannten Rezepte dieses Berufs hinzufügen. Für Sammelberufe und Angeln nicht verfügbar. |
| **Beruf entfernen** | Beruf, Fertigkeit und sämtliche erlernten Rezepte dieses Berufs entfernen. |

Das Panel fragt nach einer Bestätigung und prüft das Ziel erneut, bevor es einen Berufsbefehl sendet.

<a name="doc-server-management"></a>
## Serververwaltung

### 📣 Server · Wartung koordinieren

Prüfe Serverinformationen und Tickets, sende eine Ansage und plane einen verzögerten Neustart oder das Herunterfahren. Braucht die Gruppe noch eine Minute für die Begegnung, stoppt **Neustart / Herunterfahren abbrechen** den Countdown. Auf derselben Seite findest du Funktionen zum Neuladen.

### 🤖 Bots · Die PlayerbotV2-Bevölkerung verwalten

Prüfe Berichte und steuere die Weltbevölkerung. Über die Flottensteuerung kannst du alle Bots an- oder abmelden, herbeirufen oder ihre Stufe gemeinsam festlegen. Prüfe die Reichweite dieser Aktionen, bevor du sie auf einem belebten Realm verwendest.

In **Dev** fragt **Bots** beim Öffnen die aktuelle Einstellung der **Weltbevölkerung** vom Server ab. Mit **Config** übergibst du die Steuerung wieder an die Konfigurationsdateien des Servers.

### ⌨️ Konsole · Häufig genutzte Befehle aufbewahren

Führe einen Befehl direkt aus, sieh im Verlauf nach oder speichere einen häufig genutzten Befehl für die nächste Sitzung. Wenn du vor jedem Event dieselben Prüfungen durchführst, bewahre sie unter **Gespeicherte Befehle** auf.

<a name="doc-whats-new-in-dev"></a>
## Was ist neu in Dev?

| Version | Was sich für dich ändert |
| --- | --- |
| **1.3.2** | **Wiederbeleben funktioniert auch als Geist.** Wenn WoW nach dem Tod normales Sprechen blockiert, flüstert das Panel die Befehle an dich selbst. Danke an Karrz für die Meldung und die Korrektur. |
| **1.3.1** | Vom Server gemeldete Bot-Bevölkerung, der Knopf **Config**, deutlichere Bestätigungszeichen und ein eigener Bereich **Mit Vorsicht**. Alle Welteventfunktionen sind jetzt unter **Events** gebündelt. |
| **1.3.0 · Stable** | Einführung der Seite **Events** mit Schnellauswahl für Feste, Suche nach laufenden Ereignissen und Bestätigung vor Start und Stopp. |

[Vollständigen Changelog lesen](../../ForeverGMPanel/CHANGELOG.txt)

<a name="doc-command-reference"></a>
## Befehlsübersicht

Springe direkt zu einer Seite, indem du ihren Schlüssel an `/fgm` anhängst.

| Weltgestaltung | Spielerhilfe | Verwaltung |
| --- | --- | --- |
| `/fgm teleport` | `/fgm gm` | `/fgm server` |
| `/fgm objects` | `/fgm player` | `/fgm bots` |
| `/fgm creatures` | `/fgm items` | `/fgm console` |
| `/fgm events` | `/fgm spells` | |

| Kürzel | Aktion |
| --- | --- |
| `/fgm` oder `/forevergm` | Panel ein- oder ausblenden |
| `/fgm settings` | Einstellungen öffnen, auch per Rechtsklick auf den Minimap-Knopf erreichbar |
| `/fgm reset` | Fensterposition zurücksetzen und Panel anzeigen |
| `/fgm minimap` | Minimap-Knopf ein- oder ausblenden |
| `/fgm lang de` | Zu Deutsch wechseln. Verwende für andere Sprachen einen Code aus der Tabelle unten. |
| `/fgm help` | Befehlshilfe ausgeben |

**Lieber per Tastendruck?** Erstelle ein Makro mit `/run ForeverGMPanel_Toggle()`, lege es auf eine Aktionsleiste und weise dem Platz eine Taste zu.

<details>
<summary><strong>Sprachen und Einstellungen im Spiel</strong></summary>

Wähle **Optionen → AddOns → ForeverGM Panel** oder verwende `/fgm lang` mit einem dieser Codes.

| Sprache | Code | Sprache | Code |
| --- | --- | --- | --- |
| English (US) | `en` | English (UK) | `gb` |
| Deutsch | `de` | Français | `fr` |
| Español | `es` | Español (México) | `mx` |
| Italiano | `it` | Português (Brasil) | `br` |
| Русский | `ru` | 한국어 | `ko` |
| 简体中文 | `cn` | 繁體中文 | `tw` |

</details>

<details>
<summary><strong>Warum wurde ein Befehl nicht ausgeführt?</strong></summary>

- **Eine Suche bleibt leer.** Die Suche fragt deinen Server ab. Gib den Ergebnissen etwas Zeit.
- **Im Kampf erscheint ein Befehl im Chat.** Prüfe ihn und drücke zum Senden die Eingabetaste.
- **Ein Befehl wurde abgewiesen.** Fahre mit der Maus über das Bedienelement, um den Befehl zu sehen, und prüfe deine Kontorechte mit dem Serveradministrator.
- **Nach dem Tod reagieren die Knöpfe nicht mehr.** Dev 1.3.2 enthält die Korrektur für tote Charaktere und Geister.

</details>

<details>
<summary><strong>Branches und archivierte Versionen</strong></summary>

Das Panel wird im Servermodul PlayerbotV2 entwickelt. Neue Versionen werden in dieses Repository kopiert.

- `ForeverGMPanel-dev` enthält den aktuellen Entwicklungsstand.
- `ForeverGMPanel-stable` entspricht der Version aus dem Launcher-Paket.
- `ForeverGMPanel-beta/<version>` archiviert einzelne Versionen ab 1.3.0. Frühere Änderungen stehen im Changelog.

</details>

<a name="doc-guides-and-community"></a>
## Anleitungen und Community

[Englische Anleitung](../../ForeverGMPanel/README-EN.txt) · [Deutsche Anleitung](../../ForeverGMPanel/README-DE.txt) · [Discord beitreten](https://discord.gg/QJBM6tR3E4)

Entwickelt von **Tempritscher (OxideGer)** für die WoW-Forever-Community.

<a name="doc-copyright-and-license"></a>
## Urheberrecht und Lizenz

Copyright (C) 2026 Tempritscher (OxideGer)

Lizenziert unter der [GNU General Public License, Version 2](../../LICENSE). Du darfst dieses Addon nutzen, ändern und weitergeben. Bei jeder Weitergabe, mit oder ohne Änderungen, gilt Folgendes.

- Behalte Urheberrechtshinweise und Lizenz bei.
- Gib klar an, was du geändert hast.
- Stelle den vollständigen Quellcode unter derselben Lizenz bereit.

Diesen Code als eigenen auszugeben oder in ein Closed-Source-Projekt einzubinden, ist nicht erlaubt.

<!-- translated-from: d234cdb291f0eba0f2bba289b1e1b918e0e3fa2dc1e285db0eac17f74483b2b9 -->
