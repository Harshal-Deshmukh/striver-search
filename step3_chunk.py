from step2_parse import load_transcript

def make_chunks(lines, video_id,title, chunck_sec=40, overlap_sec=10):
    chunks=[]
    n=len(lines)
    i=0

    while i<n:
        start =lines[i]["start"]

        j=i
        while j<n and lines[j]["start"] -start<chunck_sec:
            j+=1

        text=" ".join(line["text"] for line in lines[i:j])
        end=lines[j]["start"] if j<n else lines[-1]["start"]   

        chunks.append(
            {
                "video_id": video_id,
                "title": title,
                "start": int(start),
                "end": int(end),
                "text":text,
            }
        )
        if j>=n: break

        k=i+1
        while k<j and lines[k]["start"] < end - overlap_sec:
            k+=1
        i=k
    return chunks

if __name__ == "__main__":
    video_id = "EAR7De6Goz4"
    lines = load_transcript(f"transcripts/{video_id}.en.json3")
    chunks = make_chunks(lines, video_id, "C++ Basics in One Shot")

    print("Lines:", len(lines), "-> Chunks:", len(chunks))
    for c in chunks[:2]:
        print(c["start"], "-", c["end"], "|", c["text"][:120], "...")
        print("Link:", f"https://www.youtube.com/watch?v={c['video_id']}&t={c['start']}s")