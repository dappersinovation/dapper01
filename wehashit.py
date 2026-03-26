import argparse
import sys
from argon2 import PasswordHasher
from argon2.exceptions import VerifyMismatchError

def main():
    parser = argparse.ArgumentParser(
        description="wehashit: A secure Argon2id hashing utility."
    )
    
    # Define arguments
    subparsers = parser.add_subparsers(dest="command", help="Commands")

    # Hash command
    hash_parser = subparsers.add_parser("hash", help="Hash a password or message")
    hash_parser.add_argument("secret", help="The string to hash")

    # Verify command
    verify_parser = subparsers.add_parser("verify", help="Verify a secret against a hash")
    verify_parser.add_argument("secret", help="The plain-text secret")
    verify_parser.add_argument("hash", help="The Argon2id hash to check against")

    args = parser.parse_args()
    ph = PasswordHasher()

    if args.command == "hash":
        hashed = ph.hash(args.secret)
        print(f"\n[+] Argon2id Hash:\n{hashed}\n")

    elif args.command == "verify":
        try:
            ph.verify(args.hash, args.secret)
            print("\n[✓] Verification Successful: Match found.\n")
        except VerifyMismatchError:
            print("\n[✗] Verification Failed: Secret does not match hash.\n")
        except Exception as e:
            print(f"\n[!] Error: {e}\n")
    
    else:
        parser.print_help()

if __name__ == "__main__":
    main()
