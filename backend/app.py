#!/usr/bin/env python3
"""
Simple vulnerable app for supply chain security testing
"""
import os
import subprocess
import requests
from urllib3.exceptions import InsecureRequestWarning

# Suppress warnings (bad practice)
requests.packages.urllib3.disable_warnings(InsecureRequestWarning)

# Hardcoded credentials (vulnerability)
API_KEY = "sk-1234567890abcdef"
DATABASE_PASSWORD = "admin123"

def fetch_user_data(user_id):
    """SQL injection vulnerability"""
    query = f"SELECT * FROM users WHERE id = {user_id}"
    # This would execute if we had a DB connection
    print(f"Executing query: {query}")
    return query

def execute_command(filename):
    """Command injection vulnerability"""
    cmd = f"cat {filename}"
    result = subprocess.call(cmd, shell=True)
    return result

def fetch_external_api(url):
    """Insecure SSL verification disabled"""
    response = requests.get(url, verify=False)
    return response.text

def read_file(user_input):
    """Path traversal vulnerability"""
    file_path = f"/var/data/{user_input}"
    with open(file_path, 'r') as f:
        return f.read()

def process_request(request_data):
    """Unsafe deserialization"""
    import pickle
    data = pickle.loads(request_data)
    return data

if __name__ == "__main__":
    # Example usage
    print("Running vulnerable app...")

    # Trigger various vulnerabilities
    fetch_user_data("1 OR 1=1")
    execute_command("test.txt; ls -la")
    fetch_external_api("https://api.example.com/data")

    print(f"Connected with password: {DATABASE_PASSWORD}")
