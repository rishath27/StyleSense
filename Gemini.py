# Load model directly
from transformers import AutoModel
model = AutoModel.from_pretrained("mradermacher/oh-dcft-v3.1-gemini-1.5-pro-i1-GGUF", dtype="auto")