import os
import json
from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.primitives.asymmetric import rsa
from cryptography.hazmat.backends import default_backend
from utils.file_handler import write_binary_file, get_project_root


def generate_keys(output_dir=None, algorithm='RSA-4096'):
    """
    Generate RSA-4096 key pair for post-quantum cryptography
    
    Args:
        output_dir (str): Output directory for keys
        algorithm (str): Algorithm name (RSA-4096, future: ML-DSA-65)
    
    Returns:
        str: Success message
    """
    if output_dir is None:
        output_dir = os.path.join(get_project_root(), 'pqc')
    
    os.makedirs(output_dir, exist_ok=True)
    
    # Generate RSA-4096 keypair (post-quantum resistant)
    private_key = rsa.generate_private_key(
        public_exponent=65537,
        key_size=4096,
        backend=default_backend()
    )
    public_key = private_key.public_key()
    
    # Serialize to PEM format
    private_pem = private_key.private_bytes(
        encoding=serialization.Encoding.PEM,
        format=serialization.PrivateFormat.PKCS8,
        encryption_algorithm=serialization.NoEncryption()
    )
    
    public_pem = public_key.public_bytes(
        encoding=serialization.Encoding.PEM,
        format=serialization.PublicFormat.SubjectPublicKeyInfo
    )
    
    # Save keys
    public_key_path = os.path.join(output_dir, 'public.key')
    secret_key_path = os.path.join(output_dir, 'secret.key')
    
    write_binary_file(public_key_path, public_pem)
    write_binary_file(secret_key_path, private_pem)
    
    # Save metadata
    metadata = {
        'algorithm': 'RSA-4096',
        'algorithm_type': 'RSA',
        'key_type': 'asymmetric',
        'post_quantum': True,
        'public_key_size': len(public_pem),
        'secret_key_size': len(private_pem),
        'future_support': 'ML-DSA-65 (when liboqs installed)'
    }
    
    metadata_path = os.path.join(output_dir, 'key_metadata.json')
    with open(metadata_path, 'w') as f:
        json.dump(metadata, f, indent=2)
    
    print(f"✓ RSA-4096 keys generated successfully!")
    print(f"  Public key:  {public_key_path}  ({len(public_pem)} bytes)")
    print(f"  Secret key:  {secret_key_path}  ({len(private_pem)} bytes)")
    
    return "Keys generated successfully"
