# Local Embeddings & Model Benchmarks

Lumen eliminates external embedding API dependencies by computing dense vectors locally using
`sentence-transformers/all-MiniLM-L6-v2`.

## Model Specifications

- **Dimensions**: 384
- **Parameters**: 22.7 Million
- **Sequence Length**: 256 tokens (~1000 characters)
- **Quantization**: FP32 (default), INT8 ONNX supported

## Latency & Throughput Benchmarks

Tested on 10,000 standard text chunks (500 chars each):

| Hardware Platform | Latency per Chunk | Throughput (chunks/sec) |
| :--- | :--- | :--- |
| **Intel Core i7-13700H (CPU)** | 14.2 ms | 70.4 |
| **Apple M2 Max (Metal/MPS)** | 3.8 ms | 263.1 |
| **NVIDIA RTX 4070 (CUDA)** | 1.1 ms | 909.0 |

Embeddings are cached in ChromaDB persistent storage, ensuring documents are embedded only once.
