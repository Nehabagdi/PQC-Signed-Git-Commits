import os
from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.asymmetric import padding
from cryptography.hazmat.backends import default_backend
from cryptography.exceptions import InvalidSignature
from utils.file_handler import read_binary_file, get_project_root
from utils.git_utils import get_current_commit_hash, get_commit_message


def verify_commit(signature_path=None, public_key_path=None, algorithm='RSA-4096'):
    """
    Verify the current commit signature using RSA-4096.
    
    Args:
        signature_path: Path to signature file
        public_key_path: Path to public key file
        algorithm: Algorithm name (for future ML-DSA support)
    
    Returns:
        True if valid, False otherwise
    """
    try:
        if signature_path is None:
            signature_path = os.path.join(get_project_root(), 'pqc', 'signature.sig')
        
        if public_key_path is None:
            public_key_path = os.path.join(get_project_root(), 'pqc', 'public.key')
        
        # Read signature and public key
        signature = read_binary_file(signature_path)
        public_key_data = read_binary_file(public_key_path)
        
        if signature is None or public_key_data is None:
            print("✗ Error: Signature or public key not found")
            return False
        
        # Load public key
        public_key = serialization.load_pem_public_key(
            public_key_data,
            backend=default_backend()
        )
        
        # Get commit data
        commit_hash = get_current_commit_hash()
        commit_message = get_commit_message()
        
        if not commit_hash or not commit_message:
            print("✗ Error: Could not retrieve commit information")
            return False
        
        # Recreate message that was signed
        data_to_verify = f"{commit_hash}:{commit_message}".encode()
        
        # Verify using RSA-PSS
        try:
            public_key.verify(
                signature,
                data_to_verify,
                padding.PSS(
                    mgf=padding.MGF1(hashes.SHA256()),
                    salt_length=padding.PSS.MAX_LENGTH
                ),
                hashes.SHA256()
            )
            print("✓ Commit signature is valid (RSA-4096)")
            print(f"  Commit: {commit_hash}")
            return True
        except InvalidSignature:
            print("✗ Commit signature is invalid")
            return False
        
    except Exception as e:
        print(f"✗ Error verifying commit: {e}")
        return False


def verify_data(data, signature_path=None, public_key_path=None, algorithm='RSA-4096'):
    """
    Verify arbitrary data signature using RSA-4096.
    
    Args:
        data: Data to verify (bytes or string)
        signature_path: Path to signature file
        public_key_path: Path to public key file
        algorithm: Algorithm name (for future ML-DSA support)
    
    Returns:
        True if valid, False otherwise
    """
    try:
        if isinstance(data, str):
            data = data.encode()
        
        if signature_path is None:
            signature_path = os.path.join(get_project_root(), 'pqc', 'signature.sig')
        
        if public_key_path is None:
            public_key_path = os.path.join(get_project_root(), 'pqc', 'public.key')
        
        # Read signature and public key
        signature = read_binary_file(signature_path)
        public_key_data = read_binary_file(public_key_path)
        
        if signature is None or public_key_data is None:
            print("✗ Error: Signature or public key not found")
            return False
        
        # Load public key
        public_key = serialization.load_pem_public_key(
            public_key_data,
            backend=default_backend()
        )
        
        # Verify using RSA-PSS
        try:
            public_key.verify(
                signature,
                data,
                padding.PSS(
                    mgf=padding.MGF1(hashes.SHA256()),
                    salt_length=padding.PSS.MAX_LENGTH
                ),
                hashes.SHA256()
            )
            print("✓ Signature is valid (RSA-4096)")
            print(f"  Data size: {len(data)} bytes")
            print(f"  Signature size: {len(signature)} bytes")
            return True
        except InvalidSignature:
            print("✗ Signature is invalid")
            return False
        
    except Exception as e:
        print(f"✗ Error verifying data: {e}")
        return False
