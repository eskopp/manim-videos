"""Facts from JavaCrypt 3.1.1: Readme, `-h` output, a real CLI run and src/test/resources/compat/v1."""

VERSION = "3.1.1"
FORMAT_VERSION = 1
JARS = ["JavaCrypt-jdk17.jar", "JavaCrypt-jdk21.jar", "JavaCrypt-jdk25.jar"]

COMMANDS = [
    ("-genkeys", "[priv_keyfile] [pub_keyfile]", "Generate an RSA key pair"),
    ("-encrypt", "[pub_keyfile] [ifile] [ofile]", "Encrypt a file with a public key"),
    ("-decrypt", "[priv_keyfile] [ifile] [ofile]", "Decrypt a file with a private key"),
    ("-copy", "[ifile] [ofile]", "Copy a file without encryption"),
]

DEFAULTS = [
    ("-genkeys", "priv.key pub.key"),
    ("-encrypt", "pub.key encr_inp.dat encr_outp.dat"),
    ("-decrypt", "priv.key decrypt_inp.dat decrypt_outp.dat"),
    ("-copy", "copy_inp.dat copy_outp.dat"),
]

OPTIONS = [
    ("-f, --force", "Overwrite existing files, the default is to stop"),
    ("-h, --help", "Show this help"),
    ("--version", "Show the version"),
]

EXIT_CODES = [("0", "success"), ("1", "wrong usage"), ("2", "the command failed")]

HEADER_ROWS = [
    ("0", "magic", "4a 43 52 59 50 54", "JCRYPT"),
    ("6", "format version", "01", "1"),
    ("7", "chunk size", "00 01 00 00", "65536"),
    ("11", "key length", "01 80", "384"),
    ("13", "wrapped key", "3c 91 fc dd 2e 05 10 3b ... 4c 88 0c aa", "AES key, RSA-OAEP"),
    ("397", "nonce prefix", "6a 31 43 67 2f bb 41", "7 random bytes"),
    ("404", "chunk 0", "29 e8 2b 03 c6 c8 11 43 ...", "ciphertext + tag"),
]

# name, plaintext bytes, chunk size, chunks, file size
COMPAT_FILES = [
    ("empty", 0, 65536, 1, 420),
    ("short", 27, 65536, 1, 447),
    ("exact", 2048, 1024, 2, 2484),
    ("chunks", 3000, 1024, 3, 3452),
]
HEADER_BYTES = 404
TAG_BYTES = 16

# AES-256 with the key 00 01 ... 1f, one block each, made with openssl; one input bit differs
AVALANCHE_IN = ("Hello, JavaCrypt", "Iello, JavaCrypt")
AVALANCHE_OUT = ("27e865a8783fc93de5afacfce73d82b3", "35260d9562cf394ddeff2af1ea25a703")
AVALANCHE_BITS = 53
