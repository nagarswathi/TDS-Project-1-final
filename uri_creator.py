import base64

# Path to your local PNG
file_path = "sample.png"

# Read and encode
with open(file_path, "rb") as f:
    encoded_bytes = base64.b64encode(f.read())
    encoded_str = encoded_bytes.decode("utf-8")  # convert to string

# Prepare the data URI
data_uri = f"data:image/png;base64,{encoded_str}"

# Print first 200 chars (optional)
print(data_uri[:200])
