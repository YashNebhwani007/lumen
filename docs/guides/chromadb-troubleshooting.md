# ChromaDB Operations & Troubleshooting Manual

ChromaDB provides local persistent vector embedding storage. This manual details common operational
issues and resolution steps.

## SQLite Locking in Concurrent Environments

- **Symptom**: `sqlite3.OperationalError: database is locked`
- **Cause**: Multiple processes writing concurrently to the SQLite metadata database.
- **Fix**: Lumen enforces a singleton `PersistentClient` instance within the FastAPI process and
  uses WAL (Write-Ahead Logging) mode.

## Collection Isolation

Collections follow the naming convention `session_{session_id}`:
```python
client.get_or_create_collection(
    name=f"session_{session_id}",
    embedding_function=embedding_fn,
)
```
Always use `delete_session(session_id)` to purge orphaned embeddings when sessions expire.
