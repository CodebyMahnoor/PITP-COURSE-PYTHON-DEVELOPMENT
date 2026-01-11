def file_processor():
    filename = input("Enter file name: ")

    try:
        with open(filename, "r") as file:
            content = file.read()
            print("\n📄 File Content:\n")
            print(content)

    except FileNotFoundError:
        print("\n❌ Error: File not found!")

    else:
        print("\n✅ Success: File read successfully.")

    finally:
        print("\n📌 Program finished.")
if __name__ == "__main__":
    file_processor()