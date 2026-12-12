"""
Lab 03: How the Internet Moves Packets & Keeps Secrets (DNS, SHA-256 & Toy RSA)
===============================================================================
Welcome, Ryan!

Every time you tap a link or send a message online, four quiet superpowers work
together in milliseconds:
  1. DNS (the Internet's phonebook) turns a name like `handbook.ryan.edu` into
     a numeric IP address like `203.0.113.42`.
  2. TCP/IP chops your message into numbered PACKETS that can travel different
     routes and still reassemble in the exact right order!
  3. Cryptographic Hashing (SHA-256) creates a unique tamper-proof fingerprint.
     Change even ONE character, and roughly HALF of all 256 bits flip!
  4. Public-Key Cryptography (RSA) lets anyone LOCK a secret using your public
     key, while ONLY you can UNLOCK it with your private key!

Run me with:
    python labs/03_internet_and_crypto_toy.py
"""

import hashlib
import random
from dataclasses import dataclass


# ---------------------------------------------------------------------------
# PART 1: Mini DNS Resolver (Domain Name -> IP Address + Caching)
# ---------------------------------------------------------------------------

class MiniDNSResolver:
    """Simulates how your computer asks Root -> TLD -> Authoritative DNS servers."""

    def __init__(self) -> None:
        self.local_cache: dict[str, str] = {}
        # Top-Level Domain (TLD) servers know which Authoritative server owns each domain
        self.tld_directory = {
            "edu": {
                "ryan.edu": "ns1.ryan.edu",
            },
            "org": {
                "arcade.org": "ns1.arcade.org",
            },
        }
        # Authoritative servers store the actual IP addresses
        self.authoritative_records = {
            "ns1.ryan.edu": {
                "handbook.ryan.edu": "203.0.113.42",
                "labs.ryan.edu": "203.0.113.43",
            },
            "ns1.arcade.org": {
                "play.arcade.org": "198.51.100.77",
            },
        }

    def lookup(self, hostname: str) -> str:
        print(f"  Query: '{hostname}'")
        if hostname in self.local_cache:
            ip = self.local_cache[hostname]
            print(f"    -> [CACHE HIT!] Instant answer: {ip}")
            return ip

        parts = hostname.split(".")
        tld = parts[-1]
        base_domain = ".".join(parts[-2:])

        print(f"    1. Ask Root Server       -> 'Try the .{tld} TLD server'")
        auth_ns = self.tld_directory[tld][base_domain]
        print(f"    2. Ask .{tld} TLD Server   -> 'Ask authoritative server {auth_ns}'")
        ip = self.authoritative_records[auth_ns][hostname]
        print(f"    3. Ask {auth_ns:<15} -> 'IP address is {ip}'")

        self.local_cache[hostname] = ip
        print("    4. Saved in local DNS cache for fast future lookups!")
        return ip


def demo_dns() -> None:
    print("=" * 72)
    print("PART 1: DNS LOOKUP SIMULATION (INTERNET PHONEBOOK + CACHING)")
    print("=" * 72)

    dns = MiniDNSResolver()
    ip1 = dns.lookup("handbook.ryan.edu")
    ip2 = dns.lookup("play.arcade.org")
    ip3 = dns.lookup("handbook.ryan.edu")  # Second time hits the cache!

    assert ip1 == "203.0.113.42"
    assert ip2 == "198.51.100.77"
    assert ip3 == ip1
    print("DNS resolution & caching verified! [PASS]\n")


# ---------------------------------------------------------------------------
# PART 2: Packet Splitting, Out-of-Order Routing & Checksum Reassembly
# ---------------------------------------------------------------------------

@dataclass
class Packet:
    seq_num: int
    total_packets: int
    checksum: int
    payload: str


def compute_checksum(text: str) -> int:
    """A tiny educational checksum to detect accidentally flipped characters."""
    return sum((idx + 1) * ord(ch) for idx, ch in enumerate(text)) % 997


def split_into_packets(message: str, chunk_size: int = 12) -> list[Packet]:
    chunks = [message[i : i + chunk_size] for i in range(0, len(message), chunk_size)]
    total = len(chunks)
    return [
        Packet(seq_num=idx, total_packets=total, checksum=compute_checksum(chunk), payload=chunk)
        for idx, chunk in enumerate(chunks)
    ]


def reassemble_packets(received: list[Packet]) -> str:
    # Step 1: Verify every packet arrived undamaged
    for pkt in received:
        if compute_checksum(pkt.payload) != pkt.checksum:
            raise ValueError(f"Packet #{pkt.seq_num} corrupted in transit! Requesting resend.")

    # Step 2: Sort by sequence number (packets often take different routes!)
    ordered = sorted(received, key=lambda p: p.seq_num)
    if len(ordered) != ordered[0].total_packets:
        raise ValueError("Missing packets detected!")

    return "".join(pkt.payload for pkt in ordered)


def demo_packets() -> None:
    print("=" * 72)
    print("PART 2: PACKET SPLITTING, SHUFFLED ROUTING & REASSEMBLY")
    print("=" * 72)

    original = "Hello Ryan! Packets travel different roads and still arrive intact."
    packets = split_into_packets(original, chunk_size=12)

    print(f"Original message ({len(original)} chars) split into {len(packets)} packets:")
    for p in packets:
        print(f"  SENT -> seq={p.seq_num}/{p.total_packets - 1} | cksum={p.checksum:03d} | payload='{p.payload}'")

    # Simulate different routers delivering packets out of order!
    in_transit = list(packets)
    random.Random(101).shuffle(in_transit)
    arrival_order = [p.seq_num for p in in_transit]
    print(f"\nPackets arrived out of order! Sequence numbers seen: {arrival_order}")

    rebuilt = reassemble_packets(in_transit)
    assert rebuilt == original, "Packet reassembly failed!"
    print(f"Reassembled message: '{rebuilt}'")

    # Bonus: show checksum catching a corrupted packet!
    tampered = Packet(
        seq_num=packets[0].seq_num,
        total_packets=packets[0].total_packets,
        checksum=packets[0].checksum,
        payload=packets[0].payload.replace("H", "X"),
    )
    corruption_caught = False
    try:
        reassemble_packets([tampered] + packets[1:])
    except ValueError as err:
        corruption_caught = True
        print(f"Tamper test        : {err}")
    assert corruption_caught
    print("Packet routing, reassembly, and checksum verification passed! [PASS]\n")


# ---------------------------------------------------------------------------
# PART 3: SHA-256 Cryptographic Hashing & The Avalanche Effect
# ---------------------------------------------------------------------------

def count_differing_bits(hex_a: str, hex_b: str) -> int:
    """Count how many of the 256 bits differ between two SHA-256 hex digests."""
    xor_val = int(hex_a, 16) ^ int(hex_b, 16)
    return bin(xor_val).count("1")


def demo_sha256_avalanche() -> None:
    print("=" * 72)
    print("PART 3: SHA-256 DIGITAL FINGERPRINTS & THE AVALANCHE EFFECT")
    print("=" * 72)

    msg_a = "Ryan builds awesome software!"
    msg_b = "Ryan builds awesome software?"  # Only ONE single character changed!

    hash_a = hashlib.sha256(msg_a.encode("utf-8")).hexdigest()
    hash_b = hashlib.sha256(msg_b.encode("utf-8")).hexdigest()

    flipped_bits = count_differing_bits(hash_a, hash_b)
    pct_flipped = (flipped_bits / 256) * 100.0

    print(f"Message A : '{msg_a}'")
    print(f"SHA-256 A : {hash_a}")
    print(f"Message B : '{msg_b}'  (only '!' -> '?')")
    print(f"SHA-256 B : {hash_b}")
    print(f"\nBits changed: {flipped_bits} out of 256 bits ({pct_flipped:.1f}% flipped!)")
    print("Even a 1-character tweak completely scrambles the fingerprint!")

    assert hash_a != hash_b
    assert flipped_bits > 90, "Expected strong avalanche effect (~50% of 256 bits)"
    print("SHA-256 avalanche verification passed! [PASS]\n")


# ---------------------------------------------------------------------------
# PART 4: Toy Educational RSA Public-Key Cryptography
# ---------------------------------------------------------------------------

def demo_toy_rsa() -> None:
    print("=" * 72)
    print("PART 4: TOY EDUCATIONAL RSA PUBLIC-KEY ENCRYPTION")
    print("=" * 72)
    print("NOTE: Real HTTPS/RSA uses 2048+ bit primes & padding (OAEP).")
    print("Here we use tiny primes (61 and 53) so you can watch the math work!\n")

    # Step 1: Pick two prime numbers (kept secret!)
    p = 61
    q = 53
    n = p * q                    # Modulus (public): 3233
    phi = (p - 1) * (q - 1)      # Euler's totient (secret): 3120
    e = 17                       # Public exponent (coprime to phi)
    d = pow(e, -1, phi)          # Private exponent: modular inverse of e mod phi

    # Core mathematical property of RSA: (e * d) % phi == 1
    assert (e * d) % phi == 1

    print(f"  Secret primes     : p = {p}, q = {q}")
    print(f"  Public Key  (e,n) : ({e}, {n})   <-- Safe to share with the whole world!")
    print(f"  Private Key (d,n) : ({d}, {n}) <-- Guard this like a secret treasure!")

    secret_message = "HI RYAN!"
    # Encrypt each ASCII number m using ONLY the PUBLIC key: c = m^e mod n
    ciphertext = [pow(ord(ch), e, n) for ch in secret_message]

    # Decrypt each ciphertext number c using the PRIVATE key: m = c^d mod n
    decrypted_chars = [chr(pow(c, d, n)) for c in ciphertext]
    decrypted_message = "".join(decrypted_chars)

    print(f"\n  Original message  : '{secret_message}'")
    print(f"  Encrypted numbers : {ciphertext}")
    print(f"  Decrypted message : '{decrypted_message}'")

    assert decrypted_message == secret_message, "RSA decryption mismatch!"
    print("\nToy RSA encrypt -> decrypt round-trip verified! [PASS]")
    print("\nTRY TWEAKING THIS:")
    print("  1. Change `secret_message` to your own secret phrase and watch the numbers change.")
    print("  2. Try decrypting with the WRONG private key `d + 1` -- total gibberish!")


if __name__ == "__main__":
    demo_dns()
    demo_packets()
    demo_sha256_avalanche()
    demo_toy_rsa()
