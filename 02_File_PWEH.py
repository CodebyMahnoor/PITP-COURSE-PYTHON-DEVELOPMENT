# File Processor with Error Handling in Python

def file_processor(filename):          # Function define kiya jo file ka naam leta hai
    try:                               # Try block jahan error aa sakta hai

        with open(filename, "r") as file:   # File ko read mode me open kiya
            data = file.read()              # File ka sara data read kiya
            print("File Content:\n")     # Heading print ki
            print(data)                     # File ka content show kiya

    except FileNotFoundError:           # Agar file nahi milti
        print("Error: File nahi mili. File name check karo.")

    except PermissionError:             # Agar file open karne ki permission nahi
        print("Error: File access karne ki permission nahi hai.")

    except Exception as e:              # Koi aur unexpected error
        print("Unexpected Error:", e)

    else:                               # Jab koi error na aaye
        print("\n File successfully processed.")

    finally:                            # Har haal me chalega
        print(" File processing completed.")  # End message
# Example usage
file_processor("example.txt")  # Yahan "example.txt" ko apne file ke naam se replace karo


