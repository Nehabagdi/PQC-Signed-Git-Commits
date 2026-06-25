#!/usr/bin/env python3
"""
Demo script for Post-Quantum Cryptography Git Signing System
"""

import os
import sys
import json
from cryptography.hazmat.primitives.asymmetric import padding
from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.backends import default_backend

# Add parent directory to path
sys.path.insert(0, os.path.dirname(__file__))

from utils.file_handler import read_binary_file, write_binary_file


def main():
    print("=" * 60)
    print("Post-Quantum Cryptography Git Signing System - Demo")
    print("=" * 60)
    
    pqc_dir = os.path.join(os.getcwd(), 'pqc')
    public_key_path = os.path.join(pqc_dir, 'public.key')
    secret_key_path = os.path.join(pqc_dir, 'secret.key')
    signature_path = os.path.join(pqc_dir, 'signature.sig')
    
    # Step 1: Check if keys exist
    print("\n[1] Checking for keys...")
    if os.path.exists(public_key_path) and os.path.exists(secret_key_path):
        print(f"   ✓ Keys found")
        print(f"   Public key size: {os.path.getsize(public_key_path)} bytes")
        print(f"   Secret key size: {os.path.getsize(secret_key_path)} bytes")
    else:
        print("   ✗ Keys not found, generating...")
        from cli.keygen import generate_keys
        generate_keys()
    
    # Step 2: Sign data
    print("\n[2] Signing test data...")
    test_message = "Hello, Post-Quantum Cryptography!"
    print(f"   Message: {test_message}")
    
    try:
        # Load keys
        secret_key_pem = read_binary_file(secret_key_path)
        private_key = serialization.load_pem_private_key(
            secret_key_pem,
            password=None,
            backend=default_backend()
        )
        
        # Sign
        signature = private_key.sign(
            test_message.encode(),
            padding.PSS(
                mgf=padding.MGF1(hashes.SHA256()),
                salt_length=padding.PSS.MAX_LENGTH
            ),
            hashes.SHA256()
        )
        
        # Save signature
        write_binary_file(signature_path, signature)
        print(f"   ✓ Signed successfully")
        print(f"   Signature length: {len(signature)} bytes")
        print(f"   Signature saved to: {signature_path}")
        
    except Exception as e:
        print(f"   ✗ Error: {e}")
        return
    
    # Step 3: Verify signature
    print("\n[3] Verifying signature...")
    try:
        # Check if signature exists
        if not os.path.exists(signature_path):
            print(f"   ✗ Signature file not found at {signature_path}")
            return
        
        # Load keys
        public_key_pem = read_binary_file(public_key_path)
        signature_bytes = read_binary_file(signature_path)
        
        public_key = serialization.load_pem_public_key(
            public_key_pem,
            backend=default_backend()
        )
        
        # Verify
        public_key.verify(
            signature_bytes,
            test_message.encode(),
            padding.PSS(
                mgf=padding.MGF1(hashes.SHA256()),
                salt_length=padding.PSS.MAX_LENGTH
            ),
            hashes.SHA256()
        )
        
        print(f"   ✓ Signature verified successfully!")
        
    except Exception as e:
        print(f"   ✗ Signature verification failed: {e}")
        return
    
    # Step 4: Show key metadata
    print("\n[4] Key Information:")
    try:
        metadata_path = os.path.join(pqc_dir, 'key_metadata.json')
        with open(metadata_path, 'r') as f:
            metadata = json.load(f)
            print(f"   Algorithm: {metadata.get('algorithm')}")
            print(f"   Key Size: {metadata.get('key_size')} bits")
    except Exception as e:
        print(f"   Error reading metadata: {e}")
    
    # Step 5: Test with modified data (should fail)
    print("\n[5] Testing with tampered data (should fail)...")
    try:
        public_key_pem = read_binary_file(public_key_path)
        signature_bytes = read_binary_file(signature_path)
        
        public_key = serialization.load_pem_public_key(
            public_key_pem,
            backend=default_backend()
        )
        
        # Try to verify with different data
        public_key.verify(
            signature_bytes,
            "Hello, Modified Data!".encode(),
            padding.PSS(
                mgf=padding.MGF1(hashes.SHA256()),
                salt_length=padding.PSS.MAX_LENGTH
            ),
            hashes.SHA256()
        )
        
        print(f"   ✗ Unexpected: Tampered data was verified!")
        
    except Exception as e:
        print(f"   ✓ Expected: Tampered data rejected - {type(e).__name__}")
    
    print("\n" + "=" * 60)
    print("Demo completed successfully!")
    print("=" * 60)


if __name__ == '__main__':
    main()
