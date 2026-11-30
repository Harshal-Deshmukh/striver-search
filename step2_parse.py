import json

def load_transcript(path):
    with open(path, encoding="utf-8") as f:
        data=json.load(f)

    lines=[]
    for event in data.get("events",[]):
        if "segs" not in event:
            continue
        text="".join(seg.get("utf8","") for seg in event["segs"])
        text=text.replace("\n"," ").strip()
        if not text:
            continue
        start_sec= event["tStartMs"]/1000
        lines.append({"start": start_sec, "text":text})
    return lines

if __name__=="__main__":
    result=load_transcript("transcripts/EAR7De6Goz4.en.json3")
    print("Total lines:",len(result))
    for item in result[:10]:
        print(item)