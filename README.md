# KairosStack Shared

Vier deutschsprachige Skills für die Arbeit mit KI-Agenten. Sie helfen dir, Aufträge zu klären, Produktideen zu priorisieren, Codeänderungen zu prüfen und im Web zu recherchieren.

## Welcher Skill passt?

[**direction-griller_ACL**](skills/direction-griller_ACL/SKILL.md) klärt, welche Wirkung ein Vorhaben erreichen soll, was erhalten bleiben muss und welche Alternativen sich lohnen. Das Ergebnis ist ein überprüfbarer Auftrag für die anschließende Umsetzung.

> $direction-griller_ACL Wir wollen die Wartezeit am Empfang verkürzen. Hilf mir zu klären, woran wir den Erfolg erkennen.

[**produktvotum_ACL**](skills/produktvotum_ACL/SKILL.md) lässt drei Agenten unabhängig Verbesserungen, fehlende Möglichkeiten und Streichkandidaten sammeln. Drei neue Agenten erhalten die anonymisierten Vorschläge und verteilen jeweils fünf Stimmen. Die Auswertung zeigt die Rangfolge, die Zahl der Unterstützer und die Stabilität der Spitzenposition.

> $produktvotum_ACL Bewerte unseren Bestellablauf aus Sicht eines Stammkunden. Bekannte Programmfehler bleiben außen vor.

Die Abstimmung simuliert Nutzerurteile. Für den vollständigen Ablauf braucht die Sitzung Zugriff auf die Agentendelegation in T3 Code und die gewählten Modelle. Der [Helfer für Stimmzettel und Auszählung](skills/produktvotum_ACL/scripts/vote.py) nutzt nur die Python-3-Standardbibliothek.

[**terra-code-intelligence**](skills/terra-code-intelligence/SKILL.md) verfolgt Aufrufketten, grenzt Fehler ein und prüft die Lösung am laufenden Programm mit denselben Eingaben wie vor der Änderung.

> $terra-code-intelligence Beim erneuten Speichern entsteht manchmal ein Duplikat. Stelle den Fehler nach, behebe die Ursache und sichere den Fall mit einem Regressionstest ab.

[**terra-web-research**](skills/terra-web-research/SKILL.md) beantwortet einfache Fragen direkt. Bei strittigen Aussagen prüft der Skill Originalquellen und Gegenbelege. Mehrere Berichte über dieselbe Studie zählen als ein Beleg.

> $terra-web-research Welche Belege gibt es dafür, dass kürzere Formulare die Abschlussquote erhöhen? Prüfe, welche Studien sich auf unseren Bestellablauf übertragen lassen.

Beide Terra-Skills arbeiten allein, bis du ausdrücklich Unteragenten anforderst. Für die Delegation in T3 Code nutzen sie GPT-6.1 Terra mit `xhigh` und Fast (`serviceTier: "priority"`).

## Installation

Kopiere den gewünschten Unterordner aus [skills](skills/) vollständig in das persönliche Skill-Verzeichnis deiner CLI. Behalte den Ordnernamen unverändert bei.

| CLI | Zielverzeichnis | Beispielaufruf |
| --- | --- | --- |
| Codex | `~/.codex/skills/` | `$direction-griller_ACL` |
| Claude Code | `~/.claude/skills/` | `/direction-griller_ACL` |
| Antigravity | `~/.gemini/config/skills/` | `/direction-griller_ACL` |

Öffne eine neue Sitzung und prüfe die Skill-Auswahl. Ersetze im Beispielaufruf `direction-griller_ACL` durch den gewünschten Ordnernamen.
