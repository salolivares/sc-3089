#!/usr/bin/env python3
"""
Vulnerable script demonstrating CVE-2024-5998
Insecure deserialization via FAISS.deserialize_from_bytes
"""
import sys
import langchain_community.vectorstores

def load_faiss_index(data_source):
    """Vulnerable: deserializes untrusted pickle data"""
    # Read serialized data from untrusted source
    with open(data_source, 'rb') as f:
        serialized_data = f.read()

    # VULNERABLE: Pickle deserialization of untrusted data
    # This can lead to arbitrary code execution
    faiss_index = langchain_community.vectorstores.FAISS.deserialize_from_bytes(serialized_data)
    return faiss_index

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python vulnerable_deserialize.py <data_file>")
        sys.exit(1)

    index = load_faiss_index(sys.argv[1])
    print("Loaded FAISS index successfully")
