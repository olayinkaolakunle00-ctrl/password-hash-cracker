import hashlib

def crack_hash(hash_to_crack, wordlist_file, hash_type='md5'):
    try:
        with open(wordlist_file, 'r', encoding='utf-8', errors='ignore') as file:
            for word in file:
                word = word.strip()
                if hash_type == 'md5':
                    hashed_word = hashlib.md5(word.encode()).hexdigest()
                elif hash_type == 'sha1':
                    hashed_word = hashlib.sha1(word.encode()).hexdigest()
                elif hash_type == 'sha256':
                    hashed_word = hashlib.sha256(word.encode()).hexdigest()
                else:
                    print("Unsupported hash type.")
                    return

                if hashed_word == hash_to_crack:
                    print(f"[+] Password found: {word}")
                    return
        print("[-] Password not found in wordlist.")
    except FileNotFoundError:
        print("Wordlist file not found.")

if __name__ == "__main__":
    print("=== Hash Cracker ===")
    target_hash = input("Enter the hash: ").strip()
    wordlist = input("Enter path to wordlist: ").strip()
    hash_algo = input("Enter hash type (md5/sha1/sha256): ").strip().lower()
    crack_hash(target_hash, wordlist, hash_algo)
