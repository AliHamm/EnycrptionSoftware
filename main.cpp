#include <fstream>
#include <iostream>
#include <string>
#include <limits>

bool processFile(const std::string& inputFile,
                 const std::string& outputFile,
                 int key,
                 int direction)
{
    key %= 256;
    if (key < 0) key += 256;

    std::ifstream inFile(inputFile, std::ios::binary);
    std::ofstream outFile(outputFile, std::ios::binary);

    if (!inFile || !outFile) {
        std::cerr << "Error: Could not open input or output file.\n";
        return false;
    }

    char ch;
    while (inFile.get(ch)) {
        unsigned char byte = static_cast<unsigned char>(ch);
        byte = static_cast<unsigned char>(byte + direction * key);
        outFile.put(static_cast<char>(byte));
    }

    if (!inFile.eof()) {
        std::cerr << "Error: Problem occurred while reading the input file.\n";
        return false;
    }

    return true;
}

bool encryptFile(const std::string& inputFile,
                 const std::string& outputFile,
                 int key)
{
    return processFile(inputFile, outputFile, key, +1);
}

bool decryptFile(const std::string& inputFile,
                 const std::string& outputFile,
                 int key)
{
    return processFile(inputFile, outputFile, key, -1);
}
int main(int argc, char* argv[]) {
    if (argc != 5) {
        std::cerr << "Usage: " << argv[0]
                  << " <encrypt|decrypt> <inputFile> <outputFile> <key>\n";
        return 1;
    }

    std::string mode       = argv[1];
    std::string inputFile  = argv[2];
    std::string outputFile = argv[3];

    int key;
    try {
        key = std::stoi(argv[4]);
    } catch (...) {
        std::cerr << "Error: key must be an integer.\n";
        return 1;
    }

    bool success = false;

    if (mode == "encrypt") {
        success = encryptFile(inputFile, outputFile, key);
    } else if (mode == "decrypt") {
        success = decryptFile(inputFile, outputFile, key);
    } else {
        std::cerr << "Error: mode must be 'encrypt' or 'decrypt'.\n";
        return 1;
    }

    if (success) {
        std::cout << "File " << mode << "ed successfully!\n";
        return 0;
    } else {
        return 1;
    }
}