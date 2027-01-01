from config import APP_ENV, APP_NAME


def main():
    print(f"Application: {APP_NAME}")
    print(f"Environment: {APP_ENV}")
    print("Data engineering environment initialized successfully.")


if __name__ == "__main__":
    main()