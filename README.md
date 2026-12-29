# KairosStack Shared

Zwei deutschsprachige Skills für die Arbeit mit KI-Agenten. Sie helfen dabei, einen Auftrag zu klären oder mehrere Produktideen zu priorisieren.

## Welcher Skill passt?

[**direction-griller_ACL**](skills/direction-griller_ACL/SKILL.md) klärt, welche Wirkung ein Vorhaben erreichen soll, was erhalten bleiben muss und welche Alternativen sich lohnen. Das Ergebnis ist ein überprüfbarer Auftrag für die anschließende Umsetzung.

> $direction-griller_ACL Wir wollen die Wartezeit am Empfang verkürzen. Hilf mir zu klären, woran wir den Erfolg erkennen.

[**produktvotum_ACL**](skills/produktvotum_ACL/SKILL.md) lässt drei Agenten unabhängig Verbesserungen, fehlende Möglichkeiten und Streichkandidaten sammeln. Drei neue Agenten erhalten die anonymisierten Vorschläge und verteilen jeweils fünf Stimmen. Die Auswertung zeigt die Rangfolge, die Zahl der Unterstützer und die Stabilität der Spitzenposition.

> $produktvotum_ACL Bewerte unseren Bestellablauf aus Sicht eines Stammkunden. Bekannte Programmfehler bleiben außen vor.

Die Abstimmung simuliert Nutzerurteile. Für den vollständigen Ablauf braucht die Sitzung Zugriff auf die Agentendelegation in T3 Code und die gewählten Modelle. Der [Helfer für Stimmzettel und Auszählung](skills/produktvotum_ACL/scripts/vote.py) nutzt nur die Python-3-Standardbibliothek.

## Installation

Kopiere den gewünschten Unterordner aus [skills](skills/) vollständig in das persönliche Skill-Verzeichnis deiner CLI. Behalte den Ordnernamen einschließlich `_ACL` bei.

| CLI | Zielverzeichnis | Beispielaufruf |
| --- | --- | --- |
| Codex | `~/.codex/skills/` | `$direction-griller_ACL` |
| Claude Code | `~/.claude/skills/` | `/direction-griller_ACL` |
| Antigravity | `~/.gemini/config/skills/` | `/direction-griller_ACL` |

Öffne eine neue Sitzung und prüfe die Skill-Auswahl. Für die Abstimmung verwende entsprechend `$produktvotum_ACL` oder `/produktvotum_ACL`.
