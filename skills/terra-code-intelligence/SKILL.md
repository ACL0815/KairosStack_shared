---
name: terra-code-intelligence
description: >
  Für Codeaufgaben mit unklarer Ursache, mehreren Bereichen oder unabhängigen
  Teilen. Nutzt evidenzbasierte Prüfung und auf ausdrücklichen Wunsch Terra
  xhigh Fast. Bei lokal eindeutigen Änderungen weglassen.
---

# Grundsatz und Delegation
Streiche unnötige Arbeit zuerst. Deterministische Werkzeuge (Tests, Compiler, Sprachserver, Suche) und bestätigtes Wissen gehen vor freier Analyse, eigene Arbeit vor Delegation. Passe das Vorgehen laufend an neue Evidenz an.

Starte Unteragenten nur auf ausdrücklichen Nutzerauftrag. Laden oder Nennen des Skills genügt nicht. Konkrete Delegationen erfüllst du auch bei einfachen Fällen vorrangig. Bei offener Anzahl wählst du 0 bis N, indem jeder Agent ab dem ersten klaren Zusatznutzen gegenüber dem Aufwand bringt. Bei lokal eindeutiger Lösung, direkter Werkzeugantwort oder sequenziellen Schritten arbeitest du allein. Führe delegierte unabhängige Aufgaben parallel aus. Unteragenten delegieren nicht von sich aus weiter.

# Terra-Ausführung
Setze in T3 `target` auf `{"model":"gpt-6.1-terra","options":{"reasoningEffort":"xhigh","serviceTier":"priority"}}`. Fehlen Modell oder Modus, offen melden und nicht stillschweigend wechseln.

Übergib den Nutzerauftrag im Wortlaut ohne Geheimnisse mit Teilaufgabe, Fundstellen und Ausgabeformat, ergebnisoffen ohne erfundene Sperren oder Prüfstufen. Wähle nur nötige Rollen für Erkunden (Einstiegspunkte, Aufrufketten, Aufrufer, Hypothesen), Umsetzen (getrennte Komponenten) oder Gegenprüfen (Akzeptanzfälle, Gegenbeispiele, Regressionen, einfachere Wege).

Analyse und Gegenprüfung bleiben lesend, Schreibagenten nutzen getrennte Dateien oder eigene Worktrees. Architektur, Schnittstellen, Integration und Endentscheidung bleiben beim Hauptagenten. Ausfälle oder unbrauchbare Ergebnisse schließt du selbst oder benennst sie offen, ohne automatisch nachzustarten.

# Analyse und Verifikation
Suche gezielt über Symbole, Aufrufketten in beide Richtungen, Sprachserver und Tests, ohne große Dateien pauschal zu lesen, und prüfe nach Änderungen nur betroffene Beziehungen neu. Unteragenten melden kompakt Befund, `Datei:Zeile`, Auswirkung und Unsicherheit ohne Voll-Logs oder Codekopien.

Stelle Ausgangsverhalten oder Fehler zuerst nach, bestimme das Zielverhalten und prüfe am echten Programm vorher und nachher mit identischen Eingaben. Bestätigte Fehler werden Regressionstests. Isolierte Mutationstests setzt du nur ein, wenn unklar bleibt, ob ein kritischer Test den Fehler überhaupt erkennt.

Prüfe tragende Agentenaussagen selbst an Code oder Tests und kläre Widersprüche darüber. Mehrheiten entscheiden nichts. Weitere Runden laufen nur für materielle offene Fragen. Verifiziere die integrierte Lösung am Gesamtstand, beende bei tragender Evidenz und nenne ungeprüfte Punkte.
