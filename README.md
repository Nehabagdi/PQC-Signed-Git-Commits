PQC-Signed Git Commits
Overview

PQC-Signed Git Commits is a security-focused tool that provides quantum-safe digital signatures for Git commits using Post-Quantum Cryptography (PQC).

Traditional Git commit signing relies on cryptographic algorithms such as RSA and ECDSA. While secure today, these algorithms may become vulnerable to future quantum computers. This project addresses that challenge by implementing commit signing using ML-DSA (Dilithium), a quantum-resistant digital signature algorithm.

The tool automatically signs commits, verifies authenticity, and integrates with Git workflows to enhance software supply chain security.

Features
Quantum-safe Git commit signing
Commit verification using public-key cryptography
Integration with Git hooks
CLI-based signing and verification commands
GitHub Actions support for automated verification
Secure key generation and management
Protection against commit tampering
Technology Stack
Python
Git
GitHub Actions
ML-DSA (Dilithium)
liboqs (Open Quantum Safe)
CLI Development
Architecture
Developer
    |
    v
Git Commit
    |
    v
Git Hook
    |
    v
Python Signing Tool
    |
    v
ML-DSA (Dilithium)
    |
    v
Quantum-Safe Signature
    |
    v
GitHub Repository
Workflow
Step 1: Create a Commit
git add .
git commit -m "Initial commit"
Step 2: Git Hook Execution

A pre-commit or commit-msg hook triggers the signing process automatically.

Step 3: Generate Signature

The tool uses:

ML-DSA (Dilithium)
liboqs

to generate a quantum-safe digital signature using a private key.

Step 4: Attach Signature

The generated signature is attached to the commit metadata.

Step 5: Push to GitHub
git push origin main
Step 6: Verification

The signature can be verified using the corresponding public key.

pqc-verify <commit-id>
Security Benefits
Quantum-resistant digital signatures
Commit integrity verification
Software supply chain protection
Authentication of contributors
Prevention of unauthorized commit modification
Key Concepts
Post-Quantum Cryptography (PQC)

Cryptographic algorithms designed to remain secure against attacks from quantum computers.

ML-DSA (Dilithium)

A NIST-standardized post-quantum digital signature algorithm used for secure signing and verification.

Git Hooks

Scripts that automate actions before or after Git events such as commits.

Digital Signatures

Provide:

Authentication
Integrity
Non-repudiation
Future Enhancements
GitHub App integration
Web dashboard for signature management
Multi-user key management
Support for additional PQC algorithms
Enterprise CI/CD integration
Author

Neha Bagdi
Siva Sathwika