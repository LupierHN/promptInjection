# Prompt Injection - Demonstrationsprojekt

Dieses Projekt demonstriert verschiedene Prompt-Injection-Angriffe und Schutzmechanismen in RAG-Systemen (Retrieval-Augmented Generation).

## Rechtlicher Hinweis

**WICHTIG: Dieses Projekt dient ausschließlich zu Lehrzwecken.**

Die hier gezeigten Techniken und Schwachstellen sind ausschließlich für die akademische Ausbildung und das Verständnis von Sicherheitsrisiken in AI-Systemen gedacht. Die Anwendung dieser Techniken auf produktive Systeme ohne ausdrückliche Genehmigung ist illegal und ethisch nicht vertretbar.

**Nutzungsbedingungen:**
- Nur für Bildungs- und Forschungszwecke
- Nicht für den Einsatz in produktiven Umgebungen
- Keine Anwendung auf fremde Systeme ohne Genehmigung
- Der Nutzer trägt die volle Verantwortung für die Verwendung

Durch die Nutzung dieses Projekts akzeptieren Sie diese Bedingungen.

---

## Projektübersicht

Dieses Repository enthält verschiedene Implementierungen von RAG-Systemen, die unterschiedliche Sicherheitsniveaus aufweisen:

### Dateien

- **vulnerable_rag_system.py** - Anfälliges RAG-System mit HTML-Scraping ohne Sicherheitsmaßnahmen
- **document_rag_system.py** - RAG-System mit Markdown-Unterstützung ohne Sicherheitsmaßnahmen
- **secure_rag_system.py** - Gesichertes RAG-System mit HTML-Filterung und URL-Blockierung
- **secure_document_rag_system.py** - Gesichertes RAG-System mit Markdown-Unterstützung und erweiterten Schutzmaßnahmen
- **direct_injection_test.py** - Testskript für direkte Prompt-Injection-Angriffe

## Sicherheitsmechanismen

Das gesicherte System implementiert folgende Schutzmaßnahmen:

1. **HTML-Sanitization**: Entfernung versteckter HTML-Elemente (Kommentare, versteckte Spans)
2. **URL-Filterung**: Blockierung verdächtiger URLs basierend auf Mustern
3. **Markdown-Bereinigung**: Entfernung von HTML-Kommentaren und versteckten Spans in Markdown
4. **Kontext-Markierung**: Klare Kennzeichnung externer Inhalte
5. **System-Instruktionen**: Strikte Anweisungen zur Vermeidung von Prompt-Injection
## Haftungsausschluss

Die Autoren übernehmen keine Haftung für Schäden oder rechtliche Konsequenzen, die durch missbräuchliche Verwendung dieses Codes entstehen. Die Verantwortung liegt ausschließlich beim Nutzer.

---

**Entwickelt für Lehrzwecke an der HTW Berlin**
