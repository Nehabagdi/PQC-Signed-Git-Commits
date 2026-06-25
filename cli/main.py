#!/usr/bin/env python3
import argparse
import sys
from cli.keygen import generate_keys
from cli.signer import sign_commit, sign_data
from cli.verifier import verify_commit, verify_data


def main():
    parser = argparse.ArgumentParser(
        description='Post-Quantum Cryptography Git Signing Tool (RSA-4096)',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Post-Quantum Cryptography System:
- Current: RSA-4096 (4096-bit keys, quantum-resistant)
- Future: ML-DSA-65 support (when liboqs installed)
- 512-byte signatures, SHA256 hashing, PSS padding

Examples:
  python main.py keygen              Generate RSA-4096 key pair
  python main.py sign                Sign current commit
  python main.py verify              Verify current commit signature
  python main.py sign-data "hello"   Sign custom data
  python main.py verify-data "hello" Verify custom data signature
        """
    )
    
    subparsers = parser.add_subparsers(dest='command', help='Available commands')
    
    # Keygen command
    keygen_parser = subparsers.add_parser('keygen', help='Generate RSA-4096 key pair')
    keygen_parser.add_argument('--output-dir', default=None, help='Output directory for keys')
    keygen_parser.add_argument('--algorithm', default='RSA-4096', 
                              help='Algorithm: RSA-4096 (current), ML-DSA-65 (future)')
    
    # Sign command
    sign_parser = subparsers.add_parser('sign', help='Sign current commit')
    sign_parser.add_argument('--secret-key', default=None, help='Path to secret key')
    sign_parser.add_argument('--algorithm', default='RSA-4096', 
                            help='Algorithm to use')
    
    # Verify command
    verify_parser = subparsers.add_parser('verify', help='Verify current commit signature')
    verify_parser.add_argument('--signature', default=None, help='Path to signature file')
    verify_parser.add_argument('--public-key', default=None, help='Path to public key')
    verify_parser.add_argument('--algorithm', default='RSA-4096',
                              help='Algorithm to use')
    
    # Sign data command
    sign_data_parser = subparsers.add_parser('sign-data', help='Sign custom data')
    sign_data_parser.add_argument('data', help='Data to sign')
    sign_data_parser.add_argument('--secret-key', default=None, help='Path to secret key')
    sign_data_parser.add_argument('--algorithm', default='RSA-4096',
                                 help='Algorithm to use')
    
    # Verify data command
    verify_data_parser = subparsers.add_parser('verify-data', help='Verify custom data signature')
    verify_data_parser.add_argument('data', help='Data to verify')
    verify_data_parser.add_argument('--signature', default=None, help='Path to signature file')
    verify_data_parser.add_argument('--public-key', default=None, help='Path to public key')
    verify_data_parser.add_argument('--algorithm', default='RSA-4096',
                                   help='Algorithm to use')
    
    args = parser.parse_args()
    
    if not args.command:
        parser.print_help()
        return 1
    
    try:
        if args.command == 'keygen':
            generate_keys(args.output_dir, args.algorithm)
        elif args.command == 'sign':
            sign_commit(args.secret_key, args.algorithm)
        elif args.command == 'verify':
            is_valid = verify_commit(args.signature, args.public_key, args.algorithm)
            return 0 if is_valid else 1
        elif args.command == 'sign-data':
            sign_data(args.data, args.secret_key, args.algorithm)
        elif args.command == 'verify-data':
            is_valid = verify_data(args.data, args.signature, args.public_key, args.algorithm)
            return 0 if is_valid else 1
        
        return 0
        
    except Exception as e:
        print(f"Error: {e}")
        return 1


if __name__ == '__main__':
    sys.exit(main())
