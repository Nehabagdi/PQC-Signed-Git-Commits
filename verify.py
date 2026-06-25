#!/usr/bin/env python3
"""
Post-Quantum Cryptography Git Signature Verification Script
This script verifies git commit signatures using post-quantum cryptographic algorithms.
"""

import os
import sys
from cli.verifier import verify_commit, verify_data


def main():
    """Verify git commit signatures."""
    if len(sys.argv) < 2:
        print("Usage: python verify.py <command> [options]")
        print("\nCommands:")
        print("  commit              Verify current commit signature")
        print("  data <file>         Verify data from file")
        return 1
    
    command = sys.argv[1]
    
    try:
        if command == 'commit':
            is_valid = verify_commit()
            return 0 if is_valid else 1
        elif command == 'data' and len(sys.argv) > 2:
            data_file = sys.argv[2]
            if not os.path.exists(data_file):
                print(f"Error: File not found: {data_file}")
                return 1
            
            with open(data_file, 'rb') as f:
                data = f.read()
            
            is_valid = verify_data(data)
            return 0 if is_valid else 1
        else:
            print(f"Unknown command: {command}")
            return 1
    
    except Exception as e:
        print(f"Error: {e}")
        return 1


if __name__ == '__main__':
    sys.exit(main())
