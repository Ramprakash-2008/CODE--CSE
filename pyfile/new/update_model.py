from sentence_transformers import SentenceTransformer

# Download the model
model = SentenceTransformer('all-MiniLM-L6-v2')

# Save it to a folder for offline use
model.save('all-MiniLM-L6-v2')
print("Model downloaded and saved to ./all-MiniLM-L6-v2")
