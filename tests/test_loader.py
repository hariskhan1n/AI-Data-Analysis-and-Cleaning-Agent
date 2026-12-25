from app.data_loader import select_dataset, load_dataset

file_path = select_dataset()

df = load_dataset(file_path)

print("Dataset loaded successfully!")
print(df.head())
print("Shape:", df.shape)