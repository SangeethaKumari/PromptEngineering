import json
import httpx
from httpx_sse import connect_sse

def main():
    url = "http://127.0.0.1:8090/api/debate/stream"
    print(f"Connecting to {url}...")
    
    transcript_file = "debate_transcript.txt"
    with open(transcript_file, "w") as f:
        f.write("=== THE PAX MUNDI DEBATE ===\n\n")
        
        try:
            with httpx.Client(timeout=600.0) as client:
                with connect_sse(client, "GET", url) as event_source:
                    current_speaker = None
                    
                    for sse in event_source.iter_sse():
                        data = json.loads(sse.data)
                        ev = data.get("event")
                        speaker = data.get("speaker")
                        content = data.get("content")
                        
                        if ev == "status":
                            print(f"\n[Status] {content}")
                        elif ev == "thought":
                            # We omit printing thinking tokens to console to avoid cluttering,
                            # but we could write them to a log if needed.
                            pass
                        elif ev == "text":
                            if speaker != current_speaker:
                                current_speaker = speaker
                                print(f"\n[{speaker}]: ", end="", flush=True)
                            print(content, end="", flush=True)
                        elif ev == "turn_complete":
                            print(f"\n[Turn Complete] {speaker} finished speaking.")
                            f.write(f"[{speaker}]:\n{content}\n\n")
                            f.flush()
                        elif ev == "done":
                            print(f"\n[Finished] {content}")
                            break
                        elif ev == "error":
                            print(f"\n[Error] {content}")
                            f.write(f"[ERROR]: {content}\n")
                            break
        except Exception as e:
            print(f"\nConnection failed: {e}")
            
    print(f"\nTranscript saved to {transcript_file}")

if __name__ == "__main__":
    main()
