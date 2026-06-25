#!/usr/bin/env python3
"""
Interactive Code Flow Visualization
Shows exactly how your code executes step by step
"""

import os
import sys
import time

sys.path.insert(0, os.path.dirname(__file__))


def print_color(text, color="white"):
    """Print colored text"""
    colors = {
        "green": "\033[92m",
        "blue": "\033[94m",
        "yellow": "\033[93m",
        "red": "\033[91m",
        "cyan": "\033[96m",
        "white": "\033[97m",
        "reset": "\033[0m"
    }
    print(f"{colors.get(color, 'white')}{text}{colors['reset']}")


def print_header(text):
    print("\n" + "=" * 80)
    print_color(f"  {text}", "cyan")
    print("=" * 80)


def print_step(num, text):
    print_color(f"\n[STEP {num}] {text}", "blue")
    print("-" * 80)


def print_success(text):
    print_color(f"✓ {text}", "green")


def print_info(text):
    print_color(f"→ {text}", "yellow")


def demo_code_flow_keygen():
    """Show how keygen works"""
    print_header("HOW KEY GENERATION WORKS")
    
    print_step(1, "User runs command")
    print_info('Command: python -m cli.main keygen')
    time.sleep(0.5)
    
    print_step(2, "cli/main.py receives the command")
    print_info("Code in cli/main.py:")
    print("""
    def main():
        parser = argparse.ArgumentParser(...)
        args = parser.parse_args()  # args.command = 'keygen'
        
        if args.command == 'keygen':
            generate_keys(args.output_dir, args.algorithm)
    """)
    time.sleep(1)
    
    print_step(3, "cli/keygen.py executes generate_keys()")
    print_info("Code execution:")
    print("""
    def generate_keys(output_dir=None, algorithm='RSA-4096'):
        1. os.makedirs(output_dir)          # Create pqc/ directory
        2. private_key = rsa.generate_private_key(
               public_exponent=65537,
               key_size=4096                # Generate 4096-bit RSA key
           )
        3. public_key = private_key.public_key()
        4. serialize to PEM format
        5. write to pqc/public.key
        6. write to pqc/secret.key
    """)
    time.sleep(1)
    
    print_step(4, "Keys are created in pqc/ directory")
    print_success("pqc/public.key created (800 bytes)")
    print_success("pqc/secret.key created (3272 bytes)")
    print_success("pqc/key_metadata.json created")
    time.sleep(0.5)
    
    print_step(5, "Function returns result")
    print_success("Keys generated successfully using RSA-4096")


def demo_code_flow_signing():
    """Show how signing works"""
    print_header("HOW SIGNING WORKS")
    
    print_step(1, "User runs command with message")
    print_info('Command: python -m cli.main sign-data "Hello World"')
    time.sleep(0.5)
    
    print_step(2, "cli/main.py parses arguments")
    print_info("Code in cli/main.py:")
    print("""
    sign_data_parser.add_argument('data')  # data = "Hello World"
    
    if args.command == 'sign-data':
        sign_data(args.data)  # Pass message to signer
    """)
    time.sleep(1)
    
    print_step(3, "cli/signer.py: sign_data() executes")
    print_info("Code execution:")
    print("""
    def sign_data(data="Hello World", secret_key_path=None):
        1. secret_key_pem = read_binary_file(secret_key_path)
           # Loads: -----BEGIN PRIVATE KEY-----[...data...]
           
        2. private_key = serialization.load_pem_private_key(
               secret_key_pem,
               password=None
           )
           # Creates RSA private key object in memory
           
        3. signature = private_key.sign(
               b"Hello World",
               padding.PSS(...),
               hashes.SHA256()
           )
           # Uses SHA256 hash + RSA-PSS algorithm
           # Creates 512-byte signature
           
        4. write_binary_file(signature_path, signature)
           # Saves to pqc/signature.sig
    """)
    time.sleep(1.5)
    
    print_step(4, "Inside the signing process")
    print_info("What happens cryptographically:")
    print("""
    Message:        "Hello World"
    ↓ (Step 1: Serialize)
    Bytes:          b"Hello World" (11 bytes)
    ↓ (Step 2: Hash with SHA256)
    Hash:           [32-byte hash value]
    ↓ (Step 3: Sign with RSA-PSS)
    Signature:      [512-byte signature]
    ↓ (Step 4: Save)
    File:           pqc/signature.sig
    """)
    time.sleep(1)
    
    print_step(5, "Signature file created")
    print_success("Signature saved to pqc/signature.sig (512 bytes)")
    print_success("Data signed successfully")


def demo_code_flow_verification():
    """Show how verification works"""
    print_header("HOW VERIFICATION WORKS")
    
    print_step(1, "User runs command with same message")
    print_info('Command: python -m cli.main verify-data "Hello World"')
    time.sleep(0.5)
    
    print_step(2, "cli/verifier.py: verify_data() executes")
    print_info("Code execution:")
    print("""
    def verify_data(data="Hello World", signature_path=None):
        1. signature = read_binary_file(signature_path)
           # Loads: [512-byte signature]
           
        2. public_key_pem = read_binary_file(public_key_path)
           # Loads: -----BEGIN PUBLIC KEY-----[...data...]
           
        3. public_key = serialization.load_pem_public_key(
               public_key_pem
           )
           # Creates RSA public key object
           
        4. public_key.verify(
               signature,
               b"Hello World",
               padding.PSS(...),
               hashes.SHA256()
           )
           # Checks if signature matches message!
    """)
    time.sleep(1.5)
    
    print_step(3, "Inside the verification process")
    print_info("Verification algorithm:")
    print("""
    Load Signature:     [512-byte value from file]
    Load Message:       "Hello World"
    Load Public Key:    [800-byte key from file]
    ↓
    Hash Message:       SHA256("Hello World") = [32-byte hash]
    ↓
    Decrypt Signature:  RSA-PSS.decrypt(signature, public_key)
    ↓
    Compare Hashes:     decrypted == fresh hash?
    ↓
    RESULT:             ✓ YES → VALID
                        ✗ NO  → INVALID
    """)
    time.sleep(1)
    
    print_step(4, "Possible outcomes")
    print_success("Scenario 1: Same message → ✓ VALID SIGNATURE")
    print_color("Scenario 2: Different message → ✗ INVALID", "red")
    print_color("Scenario 3: Tampered signature → ✗ INVALID", "red")
    time.sleep(0.5)


def demo_file_flow():
    """Show file operations"""
    print_header("HOW FILES ARE STORED & ACCESSED")
    
    print_step(1, "File Structure")
    print_info("Directory: pqc/")
    print("""
    pqc/
    ├── public.key               (800 bytes)
    │   ├── -----BEGIN PUBLIC KEY-----
    │   ├── [Base64-encoded key data]
    │   └── -----END PUBLIC KEY-----
    │
    ├── secret.key               (3272 bytes)
    │   ├── -----BEGIN PRIVATE KEY-----
    │   ├── [Base64-encoded key data]
    │   └── -----END PRIVATE KEY-----
    │
    ├── signature.sig            (512 bytes)
    │   └── [Raw binary signature]
    │
    └── key_metadata.json        (Text)
        └── {"algorithm": "RSA-4096", ...}
    """)
    time.sleep(1)
    
    print_step(2, "File Access Flow")
    print_info("Reading files (from cli/signer.py):")
    print("""
    secret_key_pem = read_binary_file(secret_key_path)
    
    In utils/file_handler.py:
    def read_binary_file(filepath):
        try:
            with open(filepath, 'rb') as f:  # Open binary mode
                return f.read()               # Read all bytes
        except FileNotFoundError:
            return None
    
    Result: Binary data loaded into memory
    """)
    time.sleep(1)
    
    print_info("Writing files (from cli/signer.py):")
    print("""
    write_binary_file(signature_path, signature)
    
    In utils/file_handler.py:
    def write_binary_file(filepath, content):
        try:
            os.makedirs(os.path.dirname(filepath))  # Create dir if needed
            with open(filepath, 'wb') as f:        # Open binary write mode
                f.write(content)                    # Write bytes
            return True
        except Exception:
            return False
    
    Result: Signature written to disk
    """)
    time.sleep(1)


def demo_error_handling():
    """Show error handling"""
    print_header("ERROR HANDLING & EDGE CASES")
    
    print_step(1, "When keys don't exist")
    print_info("Scenario: User tries to sign without generating keys first")
    print("""
    $ python -m cli.main sign-data "message"
    
    → cli/signer.py: sign_data()
    → read_binary_file("pqc/secret.key")
    → FILE NOT FOUND!
    → Returns None
    → if secret_key is None:
        print("Error: Secret key not found")
        return None
    
    ✗ Output: Error message displayed
    """)
    time.sleep(1)
    
    print_step(2, "When signature is tampered")
    print_info("Scenario: Message verified with wrong signature")
    print("""
    $ python -m cli.main verify-data "Hello World"
    
    BUT: signature was created for "Hello Mars" (tampered)
    
    → cli/verifier.py: verify_data()
    → public_key.verify(wrong_signature, "Hello World", ...)
    → MISMATCH DETECTED!
    → Raises InvalidSignature exception
    → except InvalidSignature:
        print("✗ Signature is invalid")
        return False
    
    ✗ Output: Signature is invalid
    """)
    time.sleep(1)
    
    print_step(3, "When message is tampered")
    print_info("Scenario: Verification with modified message")
    print("""
    Original:    "Hello World"
    Tampered:    "Hello Wqrld"  (one character changed)
    
    → Hash of original:  [hash_value_1]
    → Hash of tampered:  [hash_value_2]
    → hash_value_1 != hash_value_2
    → public_key.verify() fails
    
    ✗ Output: ✗ Signature is invalid
    
    This is by design! Even 1 bit change breaks verification!
    """)
    time.sleep(1)


def demo_security_features():
    """Show security features"""
    print_header("SECURITY FEATURES EXPLAINED")
    
    print_step(1, "Why RSA-4096?")
    print_info("Post-Quantum Resistant Key Size")
    print("""
    RSA-4096 provides protection against:
    ✓ Current computer attacks (128+ bits of security)
    ✓ Near-future quantum computers (slower scaling)
    ✓ Brute force attacks (2^4096 possible combinations)
    
    Key Size Comparison:
    RSA-2048:  Breakable with quantum computers
    RSA-4096:  Currently safe for 20+ years
    """)
    time.sleep(1)
    
    print_step(2, "SHA256 Hashing")
    print_info("Why hash before signing?")
    print("""
    Direct Signing (BAD):
    Sign "Hello World" directly → slow, large signatures
    
    Hashing First (GOOD):
    "Hello World" → SHA256 hash → Sign hash
    
    Benefits:
    ✓ Fixed size (256-bit = 32 bytes)
    ✓ Faster signing
    ✓ Standard approach
    ✓ One-way function (can't reverse)
    ✓ Avalanche effect (1 bit change → completely different hash)
    """)
    time.sleep(1)
    
    print_step(3, "RSA-PSS Padding")
    print_info("Why use PSS padding?")
    print("""
    RSA requires padding to be secure:
    
    Without padding (VULNERABLE):
    Same message → Same signature (leaks info!)
    
    With PSS padding (SECURE):
    Same message → Different signature (each time!)
    → Adds random salt
    → Makes signatures non-deterministic
    → Defeats pattern analysis
    → Probabilistic Signature Scheme (PSS)
    """)
    time.sleep(1)


def main():
    print_color("""
    ╔════════════════════════════════════════════════════════════════════════════╗
    ║                                                                            ║
    ║        YOUR CODE FLOW VISUALIZATION - HOW EVERYTHING WORKS               ║
    ║                                                                            ║
    ╚════════════════════════════════════════════════════════════════════════════╝
    """, "cyan")
    
    demos = [
        ("1", "Key Generation Flow", demo_code_flow_keygen),
        ("2", "Signing Flow", demo_code_flow_signing),
        ("3", "Verification Flow", demo_code_flow_verification),
        ("4", "File Storage & Access", demo_file_flow),
        ("5", "Error Handling", demo_error_handling),
        ("6", "Security Features", demo_security_features),
    ]
    
    print("\nAvailable Visualizations:\n")
    for num, name, _ in demos:
        print(f"  {num}. {name}")
    print(f"  0. Show All")
    print(f"  Q. Quit\n")
    
    choice = input("Select visualization (0-6): ").strip().upper()
    
    if choice == "Q":
        return
    elif choice == "0":
        for _, _, demo_func in demos:
            demo_func()
            time.sleep(1)
    else:
        for num, _, demo_func in demos:
            if num == choice:
                demo_func()
                break


if __name__ == '__main__':
    try:
        main()
        print_header("END OF VISUALIZATION")
        print("\nNow you understand how your code works! 🎉\n")
    except KeyboardInterrupt:
        print("\n\nVisualization stopped.")
