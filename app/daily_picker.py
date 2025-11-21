import pandas as pd
from datetime import datetime

FILE_PATH = "/home/tspl/Whatsapp remainder System/LinkedIn_Messages.csv"

def pick_today_targets(n=10):
    df = pd.read_csv(FILE_PATH)

    not_contacted = df[df["Status"] == "not_contacted"]

    if len(not_contacted) >= n:
        targets = not_contacted.head(n)
    else:
        others = df[df["Status"].isin(["contacted", "followup_done", "referral_asked"])]
        targets = pd.concat([not_contacted, others.head(n - len(not_contacted))], ignore_index=True)

    return targets

if __name__ == "__main__":
    targets = pick_today_targets()
    print(targets[["Name", "Company", "Position", "LinkedIn URL"]])





