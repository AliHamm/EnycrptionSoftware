# Encryption Software

A command-line file encryption and decryption tool written in C++. This program uses a Caesar cipher-based encryption algorithm to encrypt and decrypt files using a numeric key.

## Features

- **File Encryption**: Encrypt any file using a numeric key
- **File Decryption**: Decrypt files that were encrypted with the same key
- **Binary File Support**: Works with both text and binary files
- **Error Handling**: Comprehensive error checking and user-friendly messages
- **Command-Line Interface**: Simple and efficient command-line usage

## Requirements

### For C++ Program
- C++ compiler with C++17 support (g++, clang++, or MSVC)
- Standard C++ library

### For Python Frontend
- Python 3.6 or higher
- The compiled `crypto_tool` executable (see Compilation section)

## Compilation

Compile the program using:

```bash
g++ -std=c++17 main.cpp -o crypto_tool
```

Or with additional warnings enabled:

```bash
g++ -std=c++17 -Wall -Wextra main.cpp -o crypto_tool
```

## Usage

There are two ways to use this software:

### Method 1: Python Frontend (Recommended for Beginners)

The Python frontend provides a user-friendly menu-driven interface:

```bash
python3 frontend.py
```

**Features:**
- Interactive menu with numbered options
- Input validation and error checking
- Color-coded output for better readability
- Automatic file existence checking
- Clear success/error messages

**Usage Steps:**
1. Run `python3 frontend.py`
2. Choose an option:
   - `1` - Encrypt file
   - `2` - Decrypt file
   - `0` - Exit
3. Enter the encryption key (integer)
4. Enter the input file path
5. Enter the output file path
6. The program will display the result

**Example Session:**
```
==========================================
Crypto File Tool (Python Frontend)
==========================================

Please choose an option:
  1) Encrypt file
  2) Decrypt file
  0) Exit
Enter your choice (0/1/2): 1

Selected mode: ENCRYPT
Enter key (integer, or 'q' to quit): 42
Enter input file path: document.txt
Enter output file path: document.enc

Running encryption tool...
       Command: ./crypto_tool encrypt document.txt document.enc 42
File encrypted successfully!
Operation completed successfully.
```

**Note:** Make sure the `crypto_tool` executable exists in the same directory as `frontend.py`. If you get an error about the executable not being found, compile the C++ program first (see Compilation section).

### Method 2: Direct Command-Line Usage

The C++ program takes four command-line arguments:

```bash
./crypto_tool <encrypt|decrypt> <inputFile> <outputFile> <key>
```

### Arguments

1. **Mode**: Either `encrypt` or `decrypt`
2. **Input File**: Path to the file you want to encrypt or decrypt
3. **Output File**: Path where the encrypted/decrypted file will be saved
4. **Key**: An integer encryption key (typically 0-255)

### Examples

**Encrypt a file:**
```bash
./crypto_tool encrypt document.txt document.enc 42
```

**Decrypt a file:**
```bash
./crypto_tool decrypt document.enc document_decrypted.txt 42
```

**Using absolute paths:**
```bash
./crypto_tool encrypt /path/to/input.txt /path/to/output.enc 123
```

**Using different key values:**
```bash
./crypto_tool encrypt secret.txt secret.enc 255
./crypto_tool decrypt secret.enc secret.txt 255
```

## How It Works

The encryption algorithm uses a simple Caesar cipher approach:
- Each byte in the file is shifted by the key value (modulo 256)
- Encryption adds the key to each byte
- Decryption subtracts the key from each byte
- The key is automatically normalized to the range 0-255

## Error Messages

The program provides clear error messages for common issues:

- **"Could not open input or output file"**: The input file doesn't exist, or the output directory doesn't exist or isn't writable
- **"key must be an integer"**: The key argument is not a valid integer
- **"mode must be 'encrypt' or 'decrypt'"**: The first argument must be exactly `encrypt` or `decrypt`
- **"Usage: ..."**: Incorrect number of arguments provided

## Important Notes

- **Key Security**: Keep your encryption key secure. If you lose the key, you won't be able to decrypt your files.
- **Key Range**: The key is automatically normalized to 0-255 range (wraps around if larger)
- **File Paths**: You can use both relative and absolute file paths
- **File Overwriting**: The output file will be overwritten if it already exists
- **Directory Creation**: The program will NOT create directories automatically. Ensure the output directory exists before running.

## Limitations

- This is a basic encryption method and not for highly sensitive data
- For production use with sensitive data, consider using stronger encryption algorithms (AES, etc.)

## Troubleshooting

**Problem**: "Could not open input or output file"
- **Solution**: Check that the input file exists and the output directory exists. Verify file permissions.

**Problem**: "key must be an integer"
- **Solution**: Ensure the key argument is a number (e.g., `42`, not `"42"` or `abc`)

**Problem**: Program not found
- **Solution**: Make sure you're in the correct directory, or use the full path to `crypto_tool`

**Problem**: Python frontend says "C++ executable not found"
- **Solution**: Compile the C++ program first (see Compilation section). The `crypto_tool` executable must be in the same directory as `frontend.py`
- **Alternative**: Edit `frontend.py` and update the `EXECUTABLE` variable on line 7 to point to your compiled executable

## License

This project is open source and available for educational purposes.

## Project Structure

```
EnycrptionSoftware/
├── main.cpp          # C++ encryption/decryption engine
├── frontend.py       # Python frontend with menu interface
├── crypto_tool       # Compiled C++ executable (after compilation)
└── README.md         # This file
```

Ali Hammad
