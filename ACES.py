from selenium import webdriver
from selenium.webdriver.common.by import By
import time
import pandas as pd

# -------------------------------
# STEP 1: Load contacts
# -------------------------------
df = pd.read_csv("ACES MEMBERS - CLASS OF '30.csv")

# WhatsApp group links for ONLY Year 2, 4, 5
group_links = {
    2: "https://chat.whatsapp.com/Jbf3PsgxjlF5DyvPIHmiyj?mode=hqrt2",  # YR 2
    4: "https://chat.whatsapp.com/DNwxlGD7OrmFNS92J3Z2uq?mode=hqrt2",  # YR 4
    5: "https://chat.whatsapp.com/CjVdbNUeBCCFf200AA7TMC?mode=hqrt2"   # YR 5
}

# -------------------------------
# STEP 2: Open WhatsApp Web
# -------------------------------
driver = webdriver.Chrome()
driver.get("https://web.whatsapp.com")
input("Scan QR code on WhatsApp Web, then press Enter...")

time.sleep(10)

# -------------------------------
# STEP 3: Send messages
# -------------------------------
for index, row in df.iterrows():

    # Skip if already joined
    if "Joined" in df.columns and str(row["Joined"]).strip().lower() == "yes":
        print(f"Skipping {row['Phone']} – already joined.")
        continue

    phone = row["PHONE NO."]
    year = int(row["Year"])
    link = group_links.get(year)

    # Skip contacts not in YR 2, 4, 5
    if not link:
        continue

    # Message to send
    message = (
        f"Hello {row['Name']}, if you haven't joined the ACES Year {year} WhatsApp group yet, "
        f"use this link to join: {link}"
    )

    # Open chat with pre-filled message
    url = f"https://web.whatsapp.com/send?phone={phone}&text={message}"
    driver.get(url)
    time.sleep(8)

    try:
        send_btn = driver.find_element(By.XPATH, '//button[@data-testid="compose-btn-send"]')
        send_btn.click()

        # Mark this contact as joined (link sent)
        df.at[index, "Joined"] = "Yes"

        print(f"Message sent to {phone}")
        time.sleep(3)

    except Exception as e:
        print(f"Failed to send to {phone}: {e}")
        continue

# -------------------------------
# STEP 4: Save updated sheet
# -------------------------------
df.to_csv("updated_contacts.csv", index=False)
print("Completed! Updated file saved as: updated_contacts.csv")
