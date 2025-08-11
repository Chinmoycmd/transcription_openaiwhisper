import os
import whisper

# Set the folder path containing MP3 files
folder_path = "/home/vantage/Downloads/ethics_AI/foxconn"

# Load the Whisper model (base model; you can change to 'tiny', 'small', 'medium', 'large' as needed)
model = whisper.load_model("base")

# Create an output folder for transcripts
output_folder = os.path.join(folder_path, "transcripts")
os.makedirs(output_folder, exist_ok=True)

# Iterate through each MP3 file in the folder
for filename in os.listdir(folder_path):
    if filename.lower().endswith((".mp3", ".mp4", ".mkv", ".mov")):

        file_path = os.path.join(folder_path, filename)
        print(f"Processing: {filename}")

        # Transcribe the MP3 file
        result = model.transcribe(file_path)

        # Save the transcription with timestamps
        transcript_file = os.path.join(output_folder, f"{os.path.splitext(filename)[0]}.txt")
        with open(transcript_file, "w", encoding="utf-8") as f:
            for segment in result["segments"]:
                start = segment["start"]
                end = segment["end"]
                text = segment["text"]
                f.write(f"[{start:.2f} - {end:.2f}] {text}\n")

        print(f"Transcription saved to {transcript_file}")

print("All files processed!")

