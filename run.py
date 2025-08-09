from main import start_search

def main():
    print("Bitcoin Address Brute-force Checker")
    target = input("Enter target Bitcoin address: ").strip()
    priv = input("Enter starting private key (hex): ").strip()
    method = input("Search method (sequential/reverse): ").strip().lower()
    format_input = input("Address format (compressed/uncompressed/both): ").strip().lower()

    formats = []
    if format_input == "both":
        formats = ["compressed", "uncompressed"]
    else:
        formats = [format_input]

    start_search(target, priv, method, formats)

if __name__ == "__main__":
    main()
