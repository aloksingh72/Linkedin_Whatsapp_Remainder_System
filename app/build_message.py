import pandas as pd
from daily_picker import pick_today_targets
from datetime import datetime

def build_whatsapp_message():
    targets = pick_today_targets(10)
    today = datetime.now().strftime("%d-%m-%Y")

    lines = []
    lines.append(f"🔔 LinkedIn Outreach Reminder — {today}")
    lines.append("")
    lines.append("Today’s 10 people to message:")

    for _, row in targets.iterrows():
        lines.append(f"\n👉 {row['Name']} ({row['Position']} at {row['Company']})")
        lines.append(f"🔗 Profile: {row['LinkedIn URL']}")
        lines.append(f"💬 Message to send:\n{row['First Message']}\n")

    return "\n".join(lines)

if __name__ == "__main__":
    text = build_whatsapp_message()
    print(text)
