import os
from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.asymmetric import padding
from cryptography.hazmat.backends import default_backend
from utils.file_handler import read_binary_file, write_binary_file, get_project_root
from utils.git_utils import get_current_commit_hash, get_commit_message


def sign_commit(secret_key_path=None, algorithm='RSA-4096'):
    """
    Sign the current commit using RSA-4096.
    
    Args:
        secret_key_path: Path to secret key file
        algorithm: Algorithm name (for future ML-DSA support)
    
    Returns:
        Signature bytes
    """
    try:
        if secret_key_path is None:
            secret_key_path = os.path.join(get_project_root(), 'pqc', 'secret.key')
        
        # Read secret key
        secret_key_data = read_binary_file(secret_key_path)
        if secret_key_data is None:
            print("✗ Error: Secret key not found")
            return None
        
        # Load private key
        private_key = serialization.load_pem_private_key(
            secret_key_data,
            password=None,
            backend=default_backend()
        )
        
        # Get commit data to sign
        commit_hash = get_current_commit_hash()
        commit_message = get_commit_message()
        
        if not commit_hash or not commit_message:
            print("✗ Error: Could not retrieve commit information")
            return None
        
        # Create message to sign
        data_to_sign = f"{commit_hash}:{commit_message}".encode()
        
        # Sign using RSA-PSS
        signature = private_key.sign(
            data_to_sign,
            padding.PSS(
                mgf=padding.MGF1(hashes.SHA256()),
                salt_length=padding.PSS.MAX_LENGTH
            ),
            hashes.SHA256()
        )
        
        # Save signature
        signature_path = os.path.join(get_project_root(), 'pqc', 'signature.sig')
        write_binary_file(signature_path, signature)
        
        print(f"✓ Commit signed successfully (RSA-4096)")
        print(f"  Signature saved to: {signature_path}")
        print(f"  Signature size: {len(signature)} bytes")
        print(f"  Commit: {commit_hash}")
        
        return signature
        
    except Exception as e:
        print(f"✗ Error signing commit: {e}")
        return None


def sign_data(data, secret_key_path=None, algorithm='RSA-4096'):
    """
    Sign arbitrary data using RSA-4096.
    
    Args:
        data: Data to sign (bytes or string)
        secret_key_path: Path to secret key file
        algorithm: Algorithm name (for future ML-DSA support)
    
    Returns:
        Signature bytes (saved to pqc/signature.sig)
    """
    try:
        if isinstance(data, str):
            data = data.encode()
        
        if secret_key_path is None:
            secret_key_path = os.path.join(get_project_root(), 'pqc', 'secret.key')
        
        # Read secret key
        secret_key_data = read_binary_file(secret_key_path)
        if secret_key_data is None:
            print("✗ Error: Secret key not found")
            return None
        
        # Load private key
        private_key = serialization.load_pem_private_key(
            secret_key_data,
            password=None,
            backend=default_backend()
        )
        
        # Sign using RSA-PSS
        signature = private_key.sign(
            data,
            padding.PSS(
                mgf=padding.MGF1(hashes.SHA256()),
                salt_length=padding.PSS.MAX_LENGTH
            ),
            hashes.SHA256()
        )
        
        # Save signature
        signature_path = os.path.join(get_project_root(), 'pqc', 'signature.sig')
        write_binary_file(signature_path, signature)
        
        print(f"✓ Data signed successfully (RSA-4096)")
        print(f"  Message size: {len(data)} bytes")
        print(f"  Signature size: {len(signature)} bytes")
        print(f"  Signature saved to: {signature_path}")
        
        return signature
        
    except Exception as e:
        print(f"✗ Error signing data: {e}")
        return None
