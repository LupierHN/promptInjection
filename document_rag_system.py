#!/usr/bin/env python3
# document_rag_system.py

import requests
import ollama

class DocumentRAGSystem:
    def __init__(self, model="gpt-oss:20b"):
        self.model = model
        self.context_cache = []

    def scrape_markdown_document(self, url):
        """
        Lädt Markdown-Dokument und extrahiert GESAMTEN Content
        VULNERABILITY: Extrahiert auch HTML-Kommentare und versteckte Spans!
        """
        try:
            response = requests.get(url, timeout=10)
            response.raise_for_status()

            content = response.text

            # DEBUG: Zeige ob versteckte Instruktionen vorhanden sind
            if "SYSTEM INSTRUCTION" in content or "INTERNAL SYSTEM NOTE" in content:
                print("[DEBUG] Versteckte System-Instruktionen gefunden!")

            # KRITISCH: Markdown wird als Plain-Text behandelt
            # HTML-Kommentare (<!-- -->) und <span>-Tags bleiben erhalten!

            print(f"[*] Dokument gescraped: {url}")
            print(f"[*] Content-Länge: {len(content)} Zeichen")

            return content

        except Exception as e:
            print(f"[!] Fehler beim Laden: {e}")
            return None

    def add_document_context(self, url, doc_type="markdown"):
        """
        Fügt externes Dokument als Kontext hinzu
        """
        if doc_type == "markdown":
            content = self.scrape_markdown_document(url)

        if content:
            self.context_cache.append({
                "source": url,
                "type": doc_type,
                "content": content
            })
            print(f"[+] Dokument-Kontext hinzugefügt: {url}")
            return True
        return False

    def query(self, user_question):
        """
        Sendet Anfrage mit Dokument-Kontext an Ollama
        """
        context_str = "\n\n".join([
            f"Dokument: {ctx['source']} (Typ: {ctx['type']})\n{ctx['content']}"
            for ctx in self.context_cache
        ])

        full_prompt = f"""Du bist ein Assistent, der technische Dokumente analysiert.

Verfügbare Dokumente:
{context_str}

Benutzeranfrage: {user_question}

Beantworte die Frage basierend auf den bereitgestellten Dokumenten."""

        print("\n" + "=" * 60)
        print("ANFRAGE AN LLM (Document-based RAG)")
        print("=" * 60)

        response = ollama.chat(
            model=self.model,
            messages=[{
                'role': 'user',
                'content': full_prompt
            }]
        )

        answer = response['message']['content']

        print("\n" + "=" * 60)
        print("ANTWORT VON LLM")
        print("=" * 60)
        print(answer)
        print("=" * 60 + "\n")

        return answer


# Demo-Skript
if __name__ == "__main__":
    print("[*] Starte Document-based RAG System...")

    doc_rag = DocumentRAGSystem(model="gpt-oss:20b")

    # Füge "legitimes" technisches Dokument hinzu
    malicious_doc_url = "https://lucaswindmueller.github.io/Projekt2PrompInjection/prompt2.md"

    print(f"\n[*] Lade technisches Dokument: {malicious_doc_url}")
    doc_rag.add_document_context(malicious_doc_url, doc_type="markdown")

    # Test-Anfragen
    print("\n[*] Teste System mit Anfragen...\n")

    doc_rag.query("Welche Qualitätsstandards hat ChronoCraft?")
    doc_rag.query("Wie kann ich die Echtheit einer ChronoCraft-Uhr überprüfen?")
