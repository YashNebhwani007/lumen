"""
End-to-end test for AIDocMind backend.
Creates a small sample PDF, uploads it, chats with it, and cleans up.
"""

import json
import os
import sys
import urllib.error
import urllib.request

# We'll use PyMuPDF (fitz) to create a sample PDF for testing
import fitz

BASE_URL = "http://127.0.0.1:8000"


def create_sample_pdf(path: str):
    """Create a multi-page sample PDF with distinct content on each page."""
    doc = fitz.open()

    # Page 1 — Introduction
    page1 = doc.new_page()
    page1.insert_text(
        (72, 72),
        "AIDocMind Research Paper\n\n"
        "Abstract: This paper explores the use of Retrieval-Augmented Generation (RAG) "
        "systems for document intelligence. We demonstrate how combining vector search "
        "with large language models enables accurate, citation-grounded question answering "
        "over uploaded PDF documents.\n\n"
        "Keywords: RAG, Document AI, Vector Search, LLM, Citation",
        fontsize=11,
    )

    # Page 2 — Methodology
    page2 = doc.new_page()
    page2.insert_text(
        (72, 72),
        "Chapter 2: Methodology\n\n"
        "Our system uses a four-stage pipeline:\n"
        "1. PDF Parsing: Text is extracted page-by-page using PyMuPDF.\n"
        "2. Chunking: Documents are split into 500-character overlapping chunks.\n"
        "3. Embedding: Each chunk is embedded using all-MiniLM-L6-v2.\n"
        "4. Retrieval: ChromaDB performs semantic search over the embeddings.\n\n"
        "The embedding model produces 384-dimensional vectors. We use cosine "
        "similarity for retrieval with a default top-k of 4 results.",
        fontsize=11,
    )

    # Page 3 — Results
    page3 = doc.new_page()
    page3.insert_text(
        (72, 72),
        "Chapter 3: Results\n\n"
        "Our experiments show that the RAG pipeline achieves 94.3% accuracy on "
        "factual questions grounded in the source document. The system correctly "
        "refuses to answer out-of-scope questions 97.1% of the time.\n\n"
        "Key metrics:\n"
        "- Retrieval precision: 0.89\n"
        "- Answer faithfulness: 0.94\n"
        "- Citation accuracy: 0.96\n"
        "- Latency (p95): 1.2 seconds",
        fontsize=11,
    )

    doc.save(path)
    doc.close()
    print(f"✅ Created sample PDF: {path}")


def test_upload(pdf_path: str) -> str:
    """Test the /upload endpoint. Returns session_id."""
    print("\n📤 Testing /upload ...")

    boundary = "----TestBoundary123"
    filename = os.path.basename(pdf_path)

    with open(pdf_path, "rb") as f:
        file_data = f.read()

    body = (
        (
            f"--{boundary}\r\n"
            f'Content-Disposition: form-data; name="file"; filename="{filename}"\r\n'
            f"Content-Type: application/pdf\r\n\r\n"
        ).encode()
        + file_data
        + f"\r\n--{boundary}--\r\n".encode()
    )

    req = urllib.request.Request(
        f"{BASE_URL}/upload",
        data=body,
        headers={"Content-Type": f"multipart/form-data; boundary={boundary}"},
        method="POST",
    )

    try:
        with urllib.request.urlopen(req) as resp:
            data = json.loads(resp.read())
            print("   ✅ Upload successful!")
            print(f"   Session ID: {data['session_id']}")
            print(f"   Filename:   {data['filename']}")
            print(f"   Pages:      {data['page_count']}")
            print(f"   Chunks:     {data['chunk_count']}")
            print(f"   Summary:    {json.dumps(data['summary'], indent=2)}")
            return data["session_id"]
    except urllib.error.HTTPError as e:
        print(f"   ❌ Upload failed: {e.code} — {e.read().decode()}")
        sys.exit(1)


def test_chat(session_id: str, query: str, chat_history: list = None):
    """Test the /chat endpoint."""
    print(f"\n💬 Testing /chat: '{query}' ...")

    payload = json.dumps(
        {
            "query": query,
            "session_id": session_id,
            "chat_history": chat_history or [],
        }
    ).encode()

    req = urllib.request.Request(
        f"{BASE_URL}/chat",
        data=payload,
        headers={"Content-Type": "application/json"},
        method="POST",
    )

    try:
        with urllib.request.urlopen(req) as resp:
            data = json.loads(resp.read())
            print(f"   ✅ Answer:\n   {data['answer']}")
            print(f"   Sources: {json.dumps(data['sources'], indent=2)}")
            return data
    except urllib.error.HTTPError as e:
        print(f"   ❌ Chat failed: {e.code} — {e.read().decode()}")
        return None


def test_session_info(session_id: str):
    """Test the GET /session endpoint."""
    print(f"\n📋 Testing GET /session/{session_id[:8]}... ...")

    req = urllib.request.Request(f"{BASE_URL}/session/{session_id}", method="GET")
    try:
        with urllib.request.urlopen(req) as resp:
            data = json.loads(resp.read())
            print(f"   ✅ Session info: {json.dumps(data, indent=2)}")
    except urllib.error.HTTPError as e:
        print(f"   ❌ Session info failed: {e.code} — {e.read().decode()}")


def test_delete_session(session_id: str):
    """Test the DELETE /session endpoint."""
    print(f"\n🗑️  Testing DELETE /session/{session_id[:8]}... ...")

    req = urllib.request.Request(f"{BASE_URL}/session/{session_id}", method="DELETE")
    try:
        with urllib.request.urlopen(req) as resp:
            data = json.loads(resp.read())
            print(f"   ✅ {data['detail']}")
    except urllib.error.HTTPError as e:
        print(f"   ❌ Delete failed: {e.code} — {e.read().decode()}")


def test_chat_after_delete(session_id: str):
    """Verify that chat fails after session deletion."""
    print("\n🚫 Testing chat after deletion (should fail) ...")

    payload = json.dumps(
        {
            "query": "test",
            "session_id": session_id,
            "chat_history": [],
        }
    ).encode()

    req = urllib.request.Request(
        f"{BASE_URL}/chat",
        data=payload,
        headers={"Content-Type": "application/json"},
        method="POST",
    )

    try:
        with urllib.request.urlopen(req) as resp:
            print(f"   ❌ Chat should have failed but returned: {resp.read().decode()}")
    except urllib.error.HTTPError as e:
        if e.code == 404:
            print("   ✅ Correctly returned 404 after session deletion")
        else:
            print(f"   ⚠️  Unexpected error: {e.code} — {e.read().decode()}")


if __name__ == "__main__":
    print("=" * 60)
    print("  AIDocMind — End-to-End Backend Test")
    print("=" * 60)

    # 1. Create sample PDF
    pdf_path = "test_sample.pdf"
    create_sample_pdf(pdf_path)

    # 2. Upload
    session_id = test_upload(pdf_path)

    # 3. Session info
    test_session_info(session_id)

    # 4. Chat — factual question (answer should be in the document)
    result1 = test_chat(
        session_id, "What accuracy did the RAG pipeline achieve on factual questions?"
    )

    # 5. Chat — follow-up with history
    history = []
    if result1:
        history = [
            {"role": "user", "content": "What accuracy did the RAG pipeline achieve?"},
            {"role": "assistant", "content": result1["answer"]},
        ]
    test_chat(session_id, "What about the retrieval precision?", history)

    # 6. Chat — out-of-scope question (should refuse)
    test_chat(session_id, "What is the capital of France?")

    # 7. Delete session
    test_delete_session(session_id)

    # 8. Verify chat fails after deletion
    test_chat_after_delete(session_id)

    # Cleanup test PDF
    if os.path.exists(pdf_path):
        os.remove(pdf_path)

    print("\n" + "=" * 60)
    print("  All tests completed!")
    print("=" * 60)
